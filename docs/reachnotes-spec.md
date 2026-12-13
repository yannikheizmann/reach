# The `.reachnotes` specification (version 2)

`.reachnotes` is the interchange document for handwritten and
typed notes: one JSON file holding a list of pages. A page is a
*canvas* (elements placed on a sheet) or a *flow document* (blocks
of text), and both carry the same page metadata. Adapters
read vendor files into this document and write it back out.

This document is normative. It defines the model, the vendor
object bucket, the fidelity contract, and the adapter interface.
The mapping rulebook (`notes-adapters.md`) records how each
adapter maps and what it cannot carry; the conformance suite
(`tests/test_matrix.py`, `tests/test_passthrough.py`,
`tests/test_crossformat.py`, `tests/test_images.py`) enforces it.

## 1. Design rules

1. **The document is plain JSON.** No scripts, no external
   references beyond sibling files, no vendor SDKs. Any JSON
   parser can read it.
2. **Same-format round trips lose nothing.** Objects a vendor
   format holds and this model does not draw are kept verbatim
   (`opaque`) and written back verbatim.
3. **Cross-format export carries every concept the target format
   can express, and declares the rest.** A target cannot hold
   what it has no concept of; the fidelity report names each
   downgrade, and the conformance suite fails on an undeclared
   loss.
4. **Coordinates are the page's own units, origin top left.**
   Page size and element geometry share the unit; the renderer
   scales the page to the display.
5. **Additive evolution.** Readers ignore fields they do not
   know; writers must not drop unknown fields they read. A
   breaking change increments `version`.
6. **A page's files are siblings.** Backgrounds and image
   elements name files relative to the document. A file a note
   references is an attachment, not a note page of its own.

## 2. Document

```json
{
  "type": "reach-notes",
  "version": 2,
  "title": "Lecture 3",
  "pages": [ ... at least one page ... ],
  "meta": { ... free form ... },
  "conversion": {
    "adapter": "goodnotes",
    "at": "2026-12-12T10:00:00Z",
    "source": "Lecture 3.goodnotes",
    "source_sha256": "…",
    "source_size": 1600189,
    "report": [ ... fidelity entries ... ]
  },
  "source": {
    "name": "Lecture 3.goodnotes",
    "encoding": "base64",
    "bytes": "…"
  }
}
```

| field | meaning |
|---|---|
| `type` | always `"reach-notes"` |
| `version` | document version, `1` |
| `title` | optional display title |
| `pages` | ordered pages, at least one |
| `meta` | optional free-form project data |
| `conversion` | provenance: adapter, time, source name and hash, the fidelity report |
| `source` | optional lossless bucket: the original file's bytes |

The lossless bucket keeps the source whenever the importing
adapter had it, so no conversion is ever one-way.

## 3. Page

```json
{
  "page": {"width": 841.89, "height": 1190.55},
  "layout": "canvas",
  "background": {"type": "pdf", "file": "paper.pdf", "page": 1},
  "ruling": null,
  "elements": [ ... ],
  "blocks": [],
  "frontmatter": null,
  "cover": null,
  "icon": null,
  "tags": [],
  "opaque": [ ... ]
}
```

| field | meaning |
|---|---|
| `page.width`, `page.height` | the sheet's size in page units, positive |
| `layout` | `canvas` (default) or `flow`; a flow page carries `blocks` |
| `background` | `null`, or `{"type": "pdf", "file", "page"}` with a 1-based page, or `{"type": "image", "file"}` |
| `ruling` | optional template name (`lined`, `grid`, `dotted`, `staff`, `blank`) |
| `elements` | canvas content, painted in array order (later on top) |
| `blocks` | flow content (see 5); empty on a canvas page |
| `frontmatter` | optional object: a note's own metadata (Obsidian YAML, Notion properties) |
| `cover` | optional `{"file"}`: the page's cover image |
| `icon` | optional emoji or icon name |
| `tags` | optional list of tag strings |
| `opaque` | vendor objects the model does not draw (see 7) |

A canvas page may also carry blocks (a note beside a sketch); a flow
page with no blocks and no elements is invalid, because it would be
a page that says nothing.

## 4. Elements

Every element is an object with `id` (a string, unique in the
document) and `type`. Extra fields are permitted and preserved.

| `type` | required fields | optional fields |
|---|---|---|
| `freedraw` | `points` | `widths` (per point), `pressures`, `strokeWidth`, `strokeColor`, `opacity` |
| `path` | `points` | `closed`, `backgroundColor`, `fillOpacity`, `shape` (`rectangle`, `ellipse`, `diamond`, `polygon`), `widths`, `strokeWidth`, `strokeColor`, `opacity` |
| `rectangle`, `ellipse`, `diamond` | `x`, `y`, `width`, `height` | `angle`, `backgroundColor`, `fillOpacity`, `strokeColor`, `strokeWidth`, `opacity` |
| `line`, `arrow` | `points` | `strokeColor`, `strokeWidth`, `opacity`, `angle` |
| `text` | `x`, `y`, `text` | `runs`, `fontSize`, `width`, `height`, `angle`, `strokeColor`, `opacity` |
| `image` | `x`, `y`, `width`, `height`, `file` | `angle`, `opacity` |
| `note` | `x`, `y`, `width`, `height` | `text`, `spans`, `backgroundColor`, `color`, `angle`, `opacity` |
| `frame` | `x`, `y`, `width`, `height` | `label`, `backgroundColor`, `opacity` |
| `audio`, `video`, `file` | `x`, `y`, `width`, `height`, `file` | `mime`, `caption`, `angle`, `opacity` |

Every element may also carry placement and grouping fields:

| field | meaning |
|---|---|
| `z` | explicit stacking order; wins over array order where a format has layers |
| `layer` | layer name (GoodNotes, Xournal++, Samsung, Notability) |
| `group` | id of the group this element belongs to |
| `locked`, `hidden` | state a vendor can store and a writer should keep |
| `pen` | `{kind, name, color, size, highlighter}`: the tool that drew it |
| `pressures`, `tilts` | per-point channels beside `widths` |
| `spans` | inline rich text, for elements that carry `text` |
| `align`, `fontFamily` | text layout |
| `startArrow`, `endArrow`, `label` | arrow heads and a connector's label |

Conventions:

- `points` are relative to the element's `x`/`y` (usually `0, 0`).
- `widths` is the pen's true width per point, in page units; when
  present it wins over `strokeWidth`. `pressures` (0..1) is the
  fallback when a format stores pressure instead of width.
- `strokeColor` and `backgroundColor` are `#rgb` or `#rrggbb`, or
  `"transparent"`.
- `opacity` and `fillOpacity` are percentages 0..100.
- `shape` on a `path` is a hint that the closed outline is a
  native shape; writers that have native shapes use it, others
  draw the outline.
- `fontSize` is in page units; text is text, never paths.
- `runs` is optional rich text: a list of `{text, bold, italic,
  underline, strike, color, size, font, list, align, marker,
  listId, level}` pieces. The flattened `text` is always present for
  readers that cannot style; a format that has native runs keeps
  them, and one that does not reports the styling as lost. A run's
  `list` (`bullet` or `numbered`), `marker`, `listId`, `level` and
  `align` describe the paragraph that run starts.

## 5. Blocks

A block is one unit of a flow document. Every block is an object
with `type`; `id` is optional (formats without block ids stay
without them).

| `type` | required fields | purpose |
|---|---|---|
| `heading` | `spans` | `level` 1..6 |
| `paragraph` | `spans` | plain text |
| `list` | `items` | `ordered`, `start`; each item is `{spans, checked?, children?}` |
| `quote` | `spans` | a quotation |
| `callout` | `spans` | `flavour` (note, warning, …), `icon`, `color`, `foldable`, `folded`, `children` |
| `toggle` | `spans` | `open`, `children` |
| `code` | `text` | `language`, `caption` |
| `table` | `rows` | `header` (one row of cells), cells are span lists, `align` |
| `math` | `text` | a display formula |
| `divider` | — | a horizontal rule |
| `embed` | — | `kind` (`link`, `image`, `audio`, `video`, `pdf`, `note`, `canvas`, `bookmark`), `url`, `file`, `title`, `caption`, `width`, `height` |
| `database` | `properties`, `rows` | `title`; properties `{name, type, options?}`, rows `{id?, cells}`; `views` carried verbatim |
| `child-page` | `title` | `page` (1-based index into this document), `key` |
| `comment` | `spans` | a comment kept with the content |
| `raw` | `format`, `text` | content carried but not modelled (`html`, `mdx`, `latex`, …) |

## 6. Inline spans

`spans` is a list of runs; each run has `text` and any of `bold`,
`italic`, `strike`, `underline`, `code`, `highlight`, `color`,
`size`, `link`, `wikilink`, `tag`, `footnote`, `math`, and
`mention` (`{kind, target}`). Flattened text is what every run
concatenated; a reader without styling still has the words. A
format without inline styling reports the styling as approximated,
never as lost, because the text survives.

## 7. Opaque vendor objects

A page may carry the vendor's own bytes for objects the model
does not draw:

```json
"opaque": [
  {"vendor": "goodnotes", "header": "<base64>", "body": "<base64>"},
  {"vendor": "xournal", "xml": "<base64>"},
  {"vendor": "excalidraw", "json": "<base64>"}
]
```

Rules:

- The same format's writer re-emits its vendor's objects verbatim,
  before its own content, so a round trip is lossless.
- Vendor-specific extra fields are permitted on an entry. GoodNotes
  uses `attachment` and `data` so an image object the reader could
  not model still carries its attachment bytes back into the file.
- Any other writer does not attempt a mapping and reports
  `opaque objects` as lost.
- Opaque entries never affect rendering in reach.

## 8. Fidelity

A conversion answers with entries `{capability, status, detail,
source}` where `status` is:

- `exact` — the concept survived unchanged;
- `approx` — it survived with the stated difference;
- `lost` — it did not survive; the report says what and why.

A conversion with no entries is exact by definition. The report
is stored in `conversion.report`. Every vendor importer
records the adapter, the source file and its SHA-256, and keeps
the source bytes in `source` (the native format is the document
itself and needs no stamp).

## 9. Adapter interface

An adapter is one module registering an object with:

```python
name          # "goodnotes", "pdf", "xournal", "excalidraw", "image", "reachnotes"
extensions    # (".goodnotes", …) used for detection
capabilities  # subset of ("read", "write", "roundtrip-comments")
read(path)    # -> (document, Report); document validated
write(doc, path)  # -> Report; document validated
detect(head, path)  # optional signature probe
```

Requirements:

1. `read` returns a document that passes `model.validate`.
2. `write` validates before writing and reports every loss.
3. Files a document references are written beside it; names are
   unique per document.
4. Tests: an entry in the conformance matrix, a fidelity test per
   claimed loss, and a round trip where the format allows one.

## 10. Conformance

- **Element matrix** — every element kind and both background
  kinds through every writer, checked by kind and geometry; a
  feature absent with no fidelity entry fails the suite.
- **Foreign files** — each format's own features (eraser strokes
  skipped, highlighter kept, multi-point arrows, multi-line text,
  embedded images, every page of a PDF) tested against the
  format, not against reach's writers.
- **Random notes** — generated notes across every element kind
  through every writer: a missing feature must be declared, and a
  second conversion must be a fixed point.
- **Format pairs** — a note through every ordered pair of formats
  and back to the first: what the pair can carry survives, and
  every loss at either step is declared.
- **Opaque round trips** — the vendor bytes of unmodeled objects
  must appear in the rewritten file.
- **Rulebook drift** — every registered adapter must appear in
  `notes-adapters.md`.

## 11. Limits and versioning

The format deliberately has no rendering engine, no scripts and no
remote references. A version admits new optional fields and new
element fields without a version change; a new element or block
`type`, a changed required field, or a changed meaning increments
`version`.

Version 2 added the `layout`/`blocks` layer, inline `spans`, page
metadata (`frontmatter`, `cover`, `icon`, `tags`, `ruling`), the
element kinds `note`, `frame`, `audio`, `video` and `file`, and the
placement and pen fields (`z`, `layer`, `group`, `pen`, `pressures`,
`tilts`, `startArrow`, `endArrow`, `label`). A version 1 reader
rejects a version 2 document rather than dropping what it cannot
see.
