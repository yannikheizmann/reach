# Notes interchange handoff

Status as of 2026-12-13, branch `notes`.

## What works, and what remains unverified

The goal is a universal note interchange: read and render source content,
preserve editability where the target supports it, and report every downgrade.
For same-format export, test that the rebuilt file preserves the original note
in its own app. Keeping the original bytes in `.reachnotes` makes recovery
possible, but does not prove that a rebuilt export is lossless.

The format, schema, adapters and test harness are in place. Start with
[the specification](reachnotes-spec.md), [JSON Schema](reachnotes.schema.json),
[adapter rulebook](notes-adapters.md), [conversion guide](notes-conversion-guide.md),
[the format landscape](notes-format-landscape.md) and [component coverage](notes-coverage.md).

**Since the first handoff (2026-12-13, later the same day):**

- `.reachnotes` is **v2**: a page is a canvas or a flow document
  (`layout`, `blocks`), with inline `spans`, page metadata
  (frontmatter, cover, icon, tags, ruling), note/frame/audio/video/file
  elements, and placement and pen channels (z, layer, group, pen,
  pressures, tilts, arrowheads, labels). A v1 document is refused by
  name.
- **Eight writers** now: `.reachnotes`, GoodNotes, Xournal++,
  Excalidraw, PDF, Markdown, JSON Canvas and Notion (export folder or
  zip); raster images read.
- **Nothing drops silently.** Every writer declares `draws`, `blocks`,
  `page_meta` and `backgrounds`; `policy.prune` hands it a document
  without the rest and adds one entry per dropped kind, block page,
  page field and background.
- **Text crosses to canvas and back.** `flow.textualize` lays blocks
  out and the ink writers carry them as real text; the Markdown and
  Notion writers map text, notes, frames and media back to blocks.
- **Synthetic fixtures** we authored: `tests/fixtures/all-kinds.goodnotes`
  (strokes with widths, filled path, rectangle, ellipse, diamond, text
  with runs, flowing paragraph, image, connector, paper),
  `mixed-pages.goodnotes` (three pages, one empty) and
  `unknown-kind.goodnotes` (hand-built, an object kind no branch reads:
  kept in opaque, counted, reported, survives a write-back). Their
  generators sit beside them.
- **Chains are tested**: `tests/test_chains.py` runs a text note through
  all eight writers in a row (the words survive each step), ink across
  the canvas formats, ink through Markdown and back to GoodNotes, and a
  flow note onto a JSON Canvas board and back.
- **Twenty-eight adapters**: the eight first ones plus HTML, Evernote
  ENEX, draw.io, tldraw (read), InkML, SVG (write), DOCX/ODT/RTF
  (read), EPUB (read), Joplin JEX, reMarkable v6 (read), Saber
  (read), classic Notability (read), Onyx Boox (read) and Apple
  PencilKit (read), Wacom UIM (read) modern Notability `.ntb` (read) and Samsung Notes `.sdocx` (read). Still refused with the way in named: the modern
  Notability `.ntb` (FlatBuffers), OneNote (`.one`), Samsung Notes
  (`.sdocx`), Noteful, Nebo and Supernote's raster container.
  A reader built on an unverified guess is worse than a clear
  refusal; the landscape doc names each format's public
  documentation and tier.
- **277 tests** pass (was 181), including schema/model agreement, the
  block layer, writer policy, canvas/flow, Markdown, Notion, HTML,
  ENEX, draw.io, tldraw, InkML, SVG, office, EPUB, JEX and chains.

What the guarantee covers: **every component inventoried in
`docs/notes-coverage.md` is either represented and mapped, or reported
with a named capability on conversion.** What it does not cover: app
acceptance of a rebuilt native file (GoodNotes below), Notion's
server-side features (views, formulas, rollups, relations, synced
blocks), and destination-app import/editing for the other vendors.

Still unverified or unmapped, named rather than hidden:

- **GoodNotes app acceptance** of the current writer beyond the
  reported notebook (see below), and all kinds beyond strokes, shapes
  and paper: rich text, lists, images, connectors.
- **Notion dialect gaps**: columns, bookmarks and mention kinds beyond
  text, and HTML export blocks beyond `raw`.
- **Flow layout fidelity**: wrapping and font metrics on a canvas
  target are reach's own, declared, not the app's.
- **Markdown**: reference-style links, tables with merges, and
  multi-line inline HTML are read approximately or as `raw`.
- **Obsidian `.base` files and plugin queries** are not evaluated;
  they are carried or reported.
- **PDF** is a print target: reading reconstructs geometry, not
  editing intent, and reach's own PDFs round-trip exactly only
  through the private page comment.

### GoodNotes: confirmed on the iPad

The owner used a private five-page lecture notebook as the source. The native
app first rejected reach's rebuilt export with **missing document id**.
Adding a document creation event and member indexes got the file imported,
but the notebook was greyed out. Adding the page-content and attachment
registration events produced an export the owner could open. Its rectangles
had outlines but no fill. Adding each fill's native bounds and geometry
resolved that in this notebook; the owner confirmed the revised copy works.

The source contains strokes, rectangle shapes and PDF paper. It is not an
acceptance fixture for rich text, lists, images, connectors or other objects.
Starring, editing, saving, and reopening the revised notebook were not
confirmed. The GoodNotes version for the reported check was not recorded.

The revised archive had a fresh document UUID, five pages, 4,102 ink objects,
paper on all five pages, and four fill records. The independent `goodparse`
parser rendered the isolated filled shapes from the source and export to
PDF; Poppler rasterized both at 36 dpi. The comparison found **0 differing
pixels out of 1,254,580** across five pages. That is a fill-only comparison,
not a full-page or GoodNotes-rendered pixel comparison. The independent
parser accepted earlier files that GoodNotes could not open or render
correctly.

### GoodNotes: local coverage and known gaps

- The codec exercises strokes and pressure, shapes and fills, paper, images,
  some connectors, kind-8 RTF boxes, kind-12 flowing text, and kind-21 styled
  runs. A hand-built archive under `tests/fixtures/` checks multiple
  text-box list items and alignment. It was not made by the GoodNotes app.
- Unsupported variants of some recognized record kinds are preserved as
  opaque records. `read_page()` now has a catch-all: an unknown live object
  kind is kept verbatim in `opaque`, counted, and the read report names it
  (`unmapped objects`), and a write-back keeps it
  (`tests/fixtures/unknown-kind.goodnotes` proves it). Still to audit: early
  exits on recognized kinds, orphan fills and attachment references, and raw
  passthrough needs its dependencies, object order and links preserved, not
  just the object's bytes.
- `tests/fixtures/all-kinds.goodnotes` and `mixed-pages.goodnotes` are
  **reach-written** synthetic notebooks (generators beside them), not
  app-authored: they prove the writer/reader pair and its declarations, not
  GoodNotes' acceptance.
- The suite passes **277 tests**; the codec matrix and the conformance kit
  include all eight writers. Neither result certifies the app's rendering or
  editability.

## Transfer the checkout

Check out the `notes` branch at the commit containing this handoff.
It includes the document ID, archive registration, fill geometry, the
v2 canonical model, the writer policy, the Markdown/JSON Canvas/Notion
adapters, the synthetic fixtures and the chain tests. The private
lecture is not a repository fixture. Use the owner's original on the
new machine, or author a new test notebook with
`tests/fixtures/make_all_kinds.py` and extend it by hand for app-made
objects.

## Verification on the new machine

1. Use a supported GoodNotes installation and record its version and platform.
   Inventory every object, mode and export-relevant setting available in that
   version. Create synthetic GoodNotes-authored fixtures, with isolated examples
   and at least one mixed notebook. Use no private notebooks as committed
   fixtures.
2. For each fixture, export the native `.goodnotes` and a visual baseline
   from GoodNotes. Import to reach, export a rebuilt `.goodnotes`, then import
   it as a new notebook in GoodNotes. Check it opens, all pages render, and
   each supported object can be selected, edited, saved and reopened. Export
   an after-image or PDF from the same app and rasterize both with identical
   page size, scale, renderer and colour settings. Compare full pages and
   regions around each object; keep the diffs and document any tolerances.
3. Log the app version, source and export hashes, feature, rendering result,
   edit/save result and fidelity report. Keep app results separate from
   structural and codec checks. A visible screenshot alone is not proof the
   object remains editable.
4. Fix unmodeled or silently skipped content exposed by that inventory. For
   every new target adapter, apply the same native-fixture and destination-app
   checks before calling it reliable. Keep unsupported formats and features
   explicit until those checks pass.

From the `reach` checkout:

```bash
uv run python -m unittest discover -s tests
uv run reach-notes matrix /tmp/opencode/reach-matrix
uv run reach-notes conformance /tmp/opencode/reach-conformance
```
