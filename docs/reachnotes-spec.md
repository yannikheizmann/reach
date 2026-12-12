# The `.reachnotes` specification (version 1)

`.reachnotes` is the interchange document for handwritten and
typed notes: one JSON file holding a list of pages, each page an
unchanged sheet with a background and content on top. Adapters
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
  "version": 1,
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
  "background": {"type": "pdf", "file": "paper.pdf", "page": 1},
  "elements": [ ... ],
  "opaque": [ ... ]
}
```

| field | meaning |
|---|---|
| `page.width`, `page.height` | the sheet's size in page units, positive |
| `background` | `null`, or `{"type": "pdf", "file", "page"}` with a 1-based page, or `{"type": "image", "file"}` |
| `elements` | the page's content, painted in array order (later on top) |
| `opaque` | vendor objects the model does not draw (see 5) |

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

## 5. Opaque vendor objects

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

## 6. Fidelity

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

## 7. Adapter interface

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

## 8. Conformance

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

## 9. Limits and versioning

The format deliberately has no rendering engine, no scripts and no
remote references. Version 1 admits new optional fields and new
element fields without a version change; a new element `type`, a
changed required field, or a changed meaning increments `version`.
