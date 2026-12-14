"""Markdown: the wide net (Obsidian, Logseq, Joplin, Roam, Notion
exports). The claims this file pins: the constructs notes use read
into blocks and spans, they render back, and a canvas document's
text and media survive as flow blocks while vectors are declared
lost."""
import os
import shutil
import tempfile
import unittest

from reach import notes
from reach.notes import model
from reach.notes.markdown_adapter import (parse_markdown,
                                          render_markdown,
                                          parse_spans, render_spans)

NOTE = """---
course: RCI
week: 5
tags:
- mpc
- control
---

# 6 Stability

A plan that looks fine over a short horizon leaves two questions.

- [x] recursive feasibility
- [ ] stability
  - nested clause with **bold** and *italic*
  - a [[Receding horizon|link to the concept]] and #mpc/robust
1. first
2. second

> a plain quotation

> [!warning]- Provable
> The terminal set keeps the loop inside the constraints.

```python
print("hello")
```

| term | role |
| --- | --- |
| Q | state |
| R | input |

$$J = \\sum x^T Q x$$

![a diagram](figure.svg)

See the note[^1] and a [link](https://example.org).

[^1]: a footnote

---

%% this is hidden %%
"""


def doc(*blocks, **page):
    p = {"page": {"width": 800, "height": 1000}, "blocks": list(blocks)}
    p.update(page)
    return {"type": model.KIND, "version": model.VERSION, "pages": [p]}


class Parsing(unittest.TestCase):
    def setUp(self):
        self.front, self.blocks = parse_markdown(NOTE)
        self.types = [b["type"] for b in self.blocks]

    def test_frontmatter_keeps_a_dash_list_at_column_zero(self):
        self.assertEqual(self.front["course"], "RCI")
        self.assertEqual(self.front["tags"], ["mpc", "control"])

    def test_every_construct_becomes_its_block(self):
        for want in ("heading", "paragraph", "list", "quote", "callout",
                     "code", "table", "math", "embed", "divider"):
            self.assertIn(want, self.types, want)

    def test_list_items_nest_checkboxes_and_link(self):
        lst = next(b for b in self.blocks
                   if b["type"] == "list" and not b["ordered"])
        self.assertTrue(lst["items"][0]["checked"])
        self.assertFalse(lst["items"][1]["checked"])
        kids = lst["items"][1]["children"][0]
        self.assertEqual(kids["type"], "list")
        first = kids["items"][0]["spans"]
        self.assertTrue(next(sp for sp in first
                             if sp.get("bold"))["text"] == "bold")
        self.assertTrue(next(sp for sp in first
                             if sp.get("italic"))["text"] == "italic")
        second = kids["items"][1]["spans"]
        self.assertEqual(next(sp for sp in second
                              if sp.get("wikilink"))["wikilink"],
                         "Receding horizon")
        self.assertEqual(next(sp for sp in second
                              if sp.get("tag"))["tag"], "mpc/robust")

    def test_an_ordered_list_is_ordered(self):
        self.assertTrue([b for b in self.blocks
                         if b["type"] == "list" and b["ordered"]])

    def test_callout_keeps_flavour_fold_and_body(self):
        c = next(b for b in self.blocks if b["type"] == "callout")
        self.assertEqual(c["flavour"], "warning")
        self.assertTrue(c["foldable"])
        self.assertTrue(c["folded"])
        self.assertEqual(c["children"][0]["type"], "paragraph")

    def test_code_table_math_and_comment(self):
        code = next(b for b in self.blocks if b["type"] == "code")
        self.assertEqual(code["language"], "python")
        table = next(b for b in self.blocks if b["type"] == "table")
        self.assertEqual(table["rows"][0][0][0]["text"], "Q")
        math = [b for b in self.blocks if b["type"] == "math"]
        self.assertGreaterEqual(len(math), 1)
        comment = next(b for b in self.blocks
                       if b["type"] == "comment")
        self.assertEqual(comment["spans"][0]["text"], "this is hidden")

    def test_inline_spans_cover_the_note_vocabulary(self):
        spans = parse_spans("**b** *i* ~~s~~ ==h== `c` "
                            "[[w|W]] [l](u) #tag $x$ [^1]")
        got = {k for sp in spans for k in sp if k != "text"}
        self.assertEqual(got, {"bold", "italic", "strike", "highlight",
                               "code", "wikilink", "link", "tag",
                               "math", "footnote"})
        again = parse_spans(render_spans(spans))
        self.assertEqual([sp.get("text") for sp in again],
                         [sp.get("text") for sp in spans])

    def test_render_and_parse_again_is_a_fixed_point(self):
        first = model.validate(doc(*self.blocks,
                                   frontmatter=self.front))
        text = render_markdown(first["pages"][0])
        front2, blocks2 = parse_markdown(text)
        self.assertEqual(front2, self.front)
        self.assertEqual(
            [{k: v for k, v in b.items() if k != "id"}
             for b in blocks2],
            [{k: v for k, v in b.items() if k != "id"}
             for b in self.blocks])


class RoundTrip(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-md-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_a_note_through_reachnotes_and_back(self):
        src = os.path.join(self.tmp, "lecture.md")
        with open(src, "w", encoding="utf-8") as f:
            f.write(NOTE)
        mid = os.path.join(self.tmp, "lecture.reachnotes")
        back = os.path.join(self.tmp, "back.md")
        middle = notes.save(notes.load(src)[0], mid, "reachnotes")
        self.assertEqual(middle.summary().split(":")[0], "exact")
        notes.save(notes.load(mid)[0], back, "markdown")
        front, blocks = parse_markdown(open(back, encoding="utf-8").read())
        self.assertEqual(front["tags"], ["mpc", "control"])
        for want in ("heading", "callout", "table", "math", "comment"):
            self.assertIn(want, [b["type"] for b in blocks])

    def test_a_vault_reads_and_writes_as_a_folder(self):
        vault = os.path.join(self.tmp, "vault")
        os.makedirs(os.path.join(vault, "week1"))
        open(os.path.join(vault, "index.md"), "w").write(
            "# Home\n\n- [[week1/notes]]\n")
        open(os.path.join(vault, "week1", "notes.md"), "w").write(
            "---\ntags: [a]\n---\n\n## Lecture\n\nSome text.\n")
        d, report = notes.load(vault, "markdown")
        self.assertEqual(len(d["pages"]), 2)
        self.assertIn("pages", [e["capability"] for e in report.entries])
        out = os.path.join(self.tmp, "copy")
        notes.save(d, out, "markdown")
        files = sorted(os.listdir(out))
        self.assertEqual(len(files), 2)
        again, _ = notes.load(out, "markdown")
        self.assertEqual(len(again["pages"]), 2)
        headings = []
        for page in again["pages"]:
            for b in page["blocks"]:
                if b["type"] == "heading":
                    headings.append("".join(
                        sp["text"] for sp in b["spans"]))
        self.assertIn("Home", headings)
        self.assertIn("Lecture", headings)


class ElementsToBlocks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="reach-md-el-")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def _doc(self):
        return model.validate({"type": model.KIND,
                               "version": model.VERSION,
                               "pages": [{
                                   "page": {"width": 800,
                                            "height": 1000},
                                   "elements": [
                                       {"id": "t", "type": "text",
                                        "x": 10, "y": 20,
                                        "text": "a caption"},
                                       {"id": "n", "type": "note",
                                        "x": 10, "y": 40, "width": 80,
                                        "height": 40,
                                        "text": "sticky"},
                                       {"id": "a", "type": "audio",
                                        "x": 0, "y": 0, "width": 10,
                                        "height": 10,
                                        "file": "voice.m4a"},
                                       {"id": "v", "type": "freedraw",
                                        "points": [[0, 0], [1, 1]]}]}]})

    def test_text_note_and_media_become_blocks_and_ink_is_rendered(self):
        out = os.path.join(self.tmp, "x.md")
        report = notes.save(self._doc(), out, "markdown")
        text = open(out, encoding="utf-8").read()
        self.assertIn("a caption", text)
        self.assertIn("![[voice.m4a]]", text)
        self.assertIn("canvas-01.png", text)
        self.assertTrue(os.path.isfile(os.path.join(self.tmp,
                                                    "canvas-01.png")))
        approx = [e["detail"] for e in report.entries
                  if e["status"] == "approx"]
        self.assertTrue(any("rendered image" in d for d in approx))
        self.assertTrue(any("reading order" in d for d in approx))

    def test_rendered_ink_rides_in_the_sidecar_and_comes_back(self):
        out = os.path.join(self.tmp, "round.md")
        notes.save(self._doc(), out, "markdown")
        self.assertTrue(os.path.isfile(out + ".reachmeta.json"))
        back, report = notes.load(out, "markdown")
        kinds = [e["type"] for p in back["pages"]
                 for e in p.get("elements") or []]
        self.assertIn("freedraw", kinds)
        self.assertIn("a caption", " ".join(
            e.get("text") or "" for p in back["pages"]
            for e in p.get("elements") or []))
        caps = {(e["capability"], e["status"]) for e in report.entries}
        self.assertIn(("sidecar", "exact"), caps)


if __name__ == "__main__":
    unittest.main()
