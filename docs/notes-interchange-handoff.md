# Notes interchange handoff

Status as of 2026-12-14, branch `notes`.

## Focus: the core notes set

The core set is page-based notes: GoodNotes, PDF, Xournal++,
Excalidraw, Notability, OneNote, Samsung Notes, reMarkable,
Supernote, Boox, PencilKit, Nebo/Noteful and images, plus the text
side Markdown/Obsidian, JSON Canvas, Notion, Evernote and SVG. Those
are the formats a "notes interchange" question is really about.

The extended adapters (DOCX/ODT/RTF, EPUB, HTML, JEX, draw.io,
tldraw, InkML, Wacom UIM, Saber) were removed from this branch and
preserved on `notes-extended` at `c36d547`; `notes-extended-coverage.md`
lists what they did. Refused and unverified core formats stay named
honestly rather than being implied to work.

## What works, and what remains unverified

The goal is a universal note interchange: read and render source content,
preserve editability where the target supports it, and report every downgrade.
For same-format export, test that the rebuilt file preserves the original note
in its own app. Keeping the original bytes in `.reachnotes` makes recovery
possible, but does not prove that a rebuilt export is lossless.

The format, schema, adapters and test harness are in place. Start with
[the specification](reachnotes-spec.md), [JSON Schema](reachnotes.schema.json),
[adapter rulebook](notes-adapters.md), [conversion guide](notes-conversion-guide.md),
[the format landscape](notes-format-landscape.md), [component coverage](notes-coverage.md)
and [the core mapping inventory](notes-core-mapping.md). The
OneNote port plan is in [notes-onenote.md](notes-onenote.md).

**Since the first handoff (2026-12-13, later the same day):**

- `.reachnotes` is **v2**: a page is a canvas or a flow document
  (`layout`, `blocks`), with inline `spans`, page metadata
  (frontmatter, cover, icon, tags, ruling), note/frame/audio/video/file
  elements, and placement and pen channels (z, layer, group, pen,
  pressures, tilts, arrowheads, labels). A v1 document is refused by
  name.
- **Twenty-one writers**: `.reachnotes`, GoodNotes, Xournal++,
  Excalidraw, PDF, Markdown, JSON Canvas, Notion (export folder or
  zip), Evernote ENEX, SVG, classic Notability, modern Notability
  `.ntb`, Samsung Notes `.sdocx`, reMarkable v6, Onyx Boox, Apple
  PencilKit, raster images, Supernote, OneNote, Nebo and Noteful. OneNote reads
  pages, text, headings, lists, tables, images, embedded files and
  ink, and writes an object-space section plus a sidecar; the image
  writer emits PNG. SVG reads its own output exactly through embedded metadata and
  foreign SVG approximately.
- **Nothing drops silently.** Every writer declares `draws`, `blocks`,
  `page_meta` and `backgrounds`; `policy.prune` downcasts notes,
  frames, images and media to labelled shapes, renders text as glyph
  strokes where a target has no text object, and adds one entry per
  dropped kind, block page, page field and background. Text writers
  render leftover vector ink to an image block. The sidecar keeps the
  original object.
- **Text crosses to canvas and back.** `flow.textualize` lays blocks
  out and the ink writers carry them as real text; the Markdown,
  ENEX and Notion writers map text, notes, frames and media back to
  blocks.
- **Synthetic fixtures** we authored: `tests/fixtures/all-kinds.goodnotes`
  (strokes with widths, filled path, rectangle, ellipse, diamond, text
  with runs, flowing paragraph, image, connector, paper),
  `mixed-pages.goodnotes` (three pages, one empty) and
  `unknown-kind.goodnotes` (hand-built, an object kind no branch reads:
  kept in opaque, counted, reported, survives a write-back). Their
  generators sit beside them.
- **Chains are tested**: `tests/test_chains.py` runs a text note through
  the eight writers that cover the block and canvas families in a row
  (the words survive each step), ink across the canvas formats, ink
  through Markdown and back to GoodNotes, and a flow note onto a JSON
  Canvas board and back. `tests/test_all_pairs.py` runs every ordered
  pair of the twenty-one writers and checks text, an image, notes and
  frames, audio/video/files, every block kind, page metadata, a
  background and an opaque object, and a seeded flow fuzzer mixes
  block kinds, media and metadata through every writer.
- **Twenty-one core adapters**, 21 readers and 21 writers. The
  readers are `.reachnotes`, image, PDF, GoodNotes, Xournal++/
  Xournal, Excalidraw, Markdown, JSON Canvas, Notion, Evernote
  ENEX, SVG, reMarkable v6, classic Notability, modern Notability
  `.ntb`, Samsung Notes `.sdocx`, Onyx Boox, Apple PencilKit,
  Supernote, OneNote, Nebo and Noteful. Still refused with the way in
  named: MS-ISF and the older Samsung `.sdoc`. OneNote reads pages,
  text, headings, lists, tables, images, embedded files and ink, and
  writes the object-space subset plus a sidecar; Nebo reads and writes
  BINK v5 ink, and Noteful reads and writes its TLV container. App
  acceptance is not yet claimed for those three. A reader built on an
  unverified guess is worse than a clear refusal; the landscape doc
  names each format's public documentation and tier.
- **310 tests** pass (was 181), including schema/model agreement, the
  block layer, writer policy, canvas/flow, Markdown, Notion, ENEX,
  JSON Canvas, SVG and chains. The vendor-gap closure is recorded in
  `docs/notes-vendor-gaps.md`; every remaining unread object is a named
  Meta limit with source preservation. Owner-app acceptance is tracked
  separately in `docs/notes-app-acceptance.md`: PencilKit passes Apple's
  loader, GoodNotes missing members are fixed, OneNote for Mac cannot
  open a local section.

What the guarantee covers: **every component inventoried in
`docs/notes-coverage.md` is either represented and mapped, or reported
with a named capability on conversion.** What it does not cover: app
acceptance of a rebuilt native file (GoodNotes below), Notion's
server-side features (views, formulas, rollups, relations, synced
blocks), and destination-app import/editing for the other vendors.

### What crosses, and what does not

The guarantee is fidelity reporting, not universal conversion. Of the
21 core adapters, all 21 read and 21 write. The element matrix
(`reach-notes matrix`) writes fourteen canvas features through the
twenty-one writers that can read back. Every element kind reaches every
writer in some form, through a visible object or a payload: strokes,
shapes, lines, arrows, text, images and opacity are 21/21. No cell is
silent. The full table, including notes, frames,
media, page metadata, backgrounds and opaque objects, is in
`notes-coverage.md`.

Markdown and SVG change the round-trip story: their writers embed the
fragments they cannot show in a page-scoped payload, and their readers
restore them. A GoodNotes notebook can therefore go to Markdown and
back with its strokes, and a foreign `opaque` object survives the same
detour. Every other core writer writes `<output>.reachmeta.json` with
the same fragments and a SHA-256 of the output; the sidecar is
restored when the output still matches. The embedded payload is best
effort because a target app can strip an HTML comment or SVG
metadata; the sidecar is reliable while it travels with the output.
`.reachnotes` remains the self-contained archive. Genuine format
limits (a PDF is a print target, Markdown has no visible vector ink,
Notion views and formulas are server-side) are flagged rather than
hidden.

### Round-trip payloads

Markdown and SVG keep what their visible form cannot show. The writer
records every dropped element, background, page field, block and
foreign opaque object, encodes the page-scoped fragments as base64
JSON, and embeds them: Markdown in an HTML comment, SVG in
`<metadata id="reach-roundtrip">` plus `data-reach` on each element.
The reader decodes the payload and restores the fragments by id. The
visible file stays authoritative for anything it does carry, so an
edit made in the target app is not overwritten by stale metadata.

Every other core writer writes a sidecar, `<output>.reachmeta.json`,
with the same fragments and a SHA-256 of the output. It is restored
only while the output matches; a changed file leaves the stale
payload reported and untouched.

This makes Markdown, SVG, the sidecar pair and `.reachnotes` lossless
carriers for a reach round trip, not visual carriers: a Markdown
viewer still does not draw the strokes. The embedded limit is the
app: a tool that strips comments or metadata removes the payload. The
sidecar limit is transport: it must travel with the output.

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
- The suite passes **310 tests**. `reach-notes matrix` reports 21 writers
  with no silent loss, and `reach-notes conformance` reports 19 exact
  and 3 approximate conversions. Neither result certifies the app's
  rendering or editability.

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
