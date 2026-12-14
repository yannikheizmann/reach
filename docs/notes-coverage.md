# Notes coverage: vendor components and what crosses

Status as of 2026-12-14, branch `notes`.

This file answers two questions, component by component:

1. Can `.reachnotes` hold this object today?
2. Which writers can put it into another format, and what does the
   conversion report declare?

The answer to the second question is not "every object into every
format". The sections below state exactly what crosses and what does
not. The adapter rulebook (`notes-adapters.md`) has the per-format
detail; the handoff (`notes-interchange-handoff.md`) separates
verified behaviour from unverified claims.

Statuses:

- **now**: the canonical model holds it and at least one writer emits
  it.
- **lossy**: representable, but a target changes its shape; the
  writer declares the change in the fidelity report.
- **impossible**: no faithful representation exists in the target; the
  conversion reports it and keeps the source bytes in the document's
  `source` bucket.
- **unverified**: claimed by a reader or writer but not yet proven by
  an app-authored fixture or a destination-app check.

## The canonical model (v2)

A document has pages. A page is either `canvas` (positioned elements)
or `flow` (blocks with a width, laid out at write time).

- Element kinds: `freedraw`, `path`, `rectangle`, `diamond`,
  `ellipse`, `line`, `arrow`, `text`, `image`, `note`, `frame`,
  `audio`, `video`, `file`.
- Block kinds: `heading`, `paragraph`, `list`, `quote`, `callout`,
  `toggle`, `code`, `table`, `math`, `divider`, `embed`, `database`,
  `child-page`, `comment`, `raw`.
- Inline spans carry text, style, links, wikilinks, tags, mentions,
  math and footnote references.
- Page metadata: `frontmatter`, `tags`, `cover`, `icon`, `ruling`,
  `columns`, `background`.
- Placement and pen channels: `z`, `layer`, `group`, `pen`, `widths`,
  `pressures`, `tilts`, `arrowheads`, `label`.
- `opaque` holds vendor objects a reader does not model; `source`
  holds the original file bytes.

A v1 document is refused by name.

## Core notes set

The per-format object inventory and mapping decisions are in
`notes-core-mapping.md`; the OneNote port plan is in
`notes-onenote.md`. The core set is what this branch supports
and what the goal is judged on:

| core format | status | role |
|---|---|---|
| GoodNotes | read, write | handwritten pages |
| PDF | read, write | universal export and import; print target |
| Xournal++ / Xournal | read, write | open handwritten pages |
| Excalidraw | read, write | handwritten and diagram canvas |
| Markdown / Obsidian | read, write | text notes and vaults |
| JSON Canvas | read, write | Obsidian `.canvas` boards |
| Notion | read, write | text and database notes |
| Evernote | read, write | text notes through ENEX |
| SVG | read, write | print/export target and round-trip carrier |
| Notability classic `.note` | read, write | handwritten pages |
| Notability modern `.ntb` | read, write | handwritten pages |
| Samsung Notes `.sdocx` | read, write | handwritten pages |
| reMarkable | read, write | e-ink pages |
| Onyx Boox | read, write | e-ink pages |
| Apple PencilKit | read, write | iPad pages |
| images | read, write | scans and screenshots; writing rasterizes the page and embeds the document |
| OneNote | read, write | handwritten pages with ink; the visible section plus a sidecar keep the full document |
| Nebo `.nebo` | read, write | BINK v5 ink; text and recognition ride in the sidecar |
| Noteful `.noteful` | read, write | TLV container and ink; text, images and PDF backgrounds ride in the sidecar |
| Supernote | read, write | e-ink pages; PNG layers with the payload, RATTA_RLE declared |


Extended coverage was removed from this branch and preserved on
`notes-extended`: DOCX/ODT/RTF, EPUB, HTML, JEX, draw.io, tldraw,
InkML, Wacom UIM and Saber. See `notes-extended-coverage.md` for the
inventory, fixtures and the preservation commit.

## Is every object transferable to every format?

Today: 21 core adapters, all 21 read and all 21 write. OneNote
reads text, headings, lists, tables, images, embedded files and ink;
its writer emits a reach object-space section and a sidecar carrying
the full canonical document. Nebo reads and writes BINK v5 ink, and
Noteful reads and writes its TLV container; both keep the rest in
the sidecar.

SVG reads and writes. Markdown, SVG, image and Supernote carry the
fragments their visible format cannot show in an embedded payload;
every other core writer writes a full-document sidecar, so a reach
round trip through any core writer keeps everything reach can model.
The report still says what the visible target does not show.

### The element matrix

`reach-notes matrix` writes fourteen canvas features through the
twenty-one core writers that can read back and marks each cell `exact`,
`approximate` or `declared`. `declared` means the element did not
survive as that element and the fidelity report names it. No cell is
`SILENT`.

Every element kind now reaches every core writer in some form:

| feature | element carriers | count |
|---|---|---|
| freedraw, constant width | all twenty-one | 21/21 |
| freedraw, per-point widths | all twenty-one | 21/21 |
| closed path with fill | all twenty-one | 21/21 |
| rectangle, ellipse, diamond | all twenty-one | 21/21 |
| line | all twenty-one | 21/21 |
| arrow | all twenty-one | 21/21 |
| text (plain, styled, unicode) | Excalidraw, GoodNotes, JSON Canvas, PDF, reachnotes, SVG, Xournal++, ENEX, Notion, Notability, modern Notability, Samsung Notes, reMarkable, Boox, PencilKit, image, Supernote, OneNote, Nebo, Noteful; Markdown carries the words as blocks | 21/21 in some form |
| opacity below 100 | all twenty-one | 21/21 |
| image | Excalidraw, GoodNotes, JSON Canvas, PDF, reachnotes, SVG, Xournal++, ENEX, Notion, Notability, modern Notability, Samsung Notes, reMarkable, Boox, PencilKit, image, Supernote, OneNote, Nebo, Noteful; Markdown carries it as an embed | 21/21 in some form |
| one-point stroke | all twenty-one | 21/21 |

The all-pairs gate (`tests/test_all_pairs.py`) extends this from
canvas features to notes and frames, audio/video/files, every block
kind, page metadata, a background and a foreign opaque object across
all 21 x 21 writer pairs. `tests/test_fuzz_flow.py` repeats that mix
with seeded random block and media combinations for every writer.

The matrix reads each file back through its adapter, so an element
restored from a round-trip payload counts as carried. The element
rows for text and image show seventeen because Markdown carries those two
as blocks or embeds, not as elements; a later canvas write lays the
blocks out again. There is no silent loss.

The block writers (Markdown, ENEX and Notion) carry text and blocks.
All three turn canvas text elements into paragraphs, notes into
callouts, frames into headings and media into embeds before writing,
so a canvas note's words are not lost when it enters a text format.
Markdown embeds the dropped ink and shapes; ENEX and Notion keep them
in the sidecar, which the reader restores. The other writers carry the
elements natively or in the sidecar.

### Round-trip metadata

Markdown and SVG carry a page-scoped payload of exactly the fragments
`policy.prune` dropped:

- Markdown appends one HTML comment
  `<!-- reach-roundtrip: <base64 JSON> -->`. Obsidian and other
  Markdown tools ignore it; reach reads it and restores the
  fragments by id.
- SVG writes the same payload in
  `<metadata id="reach-roundtrip">`, and wraps each visible element
  in a `<g data-reach="<base64 JSON>">` so an element's exact type,
  id and channels survive even when the visible drawing does not
  distinguish an arrow from a path.

The payload includes dropped elements, backgrounds, page metadata
and foreign `opaque` objects. On read, visible content stays
authoritative: an element with the same id is not duplicated, and a
page field the visible file carries is not overwritten. A GoodNotes
opaque object can therefore survive GoodNotes to Markdown to
GoodNotes, even though Markdown cannot display it.

Every other core writer gets a sidecar. `reach-notes` writes
`<output>.reachmeta.json` beside the output, records the same dropped
fragments and a SHA-256 of the output, and restores them only when
the output still matches. That is how a foreign opaque object can
survive Xournal++ and how a PDF can keep page metadata it cannot
print.

The embedded carrier is best effort: an app that strips HTML comments
or SVG metadata removes the payload, and a different app's edits to
the visible file are respected rather than replaced. The sidecar is
reliable only while it travels with the output. For a fully
self-contained archive, use `.reachnotes`.

### What crosses outside the element matrix

| construct | native to | carried or approximated elsewhere | not carried |
|---|---|---|---|
| blocks | reachnotes, Markdown, ENEX, Notion | canvas writers lay blocks out as text elements, then as glyph strokes when the writer has no text; JSON Canvas makes note nodes | none of the core writers |
| notes and frames | reachnotes, JSON Canvas, SVG | GoodNotes, Xournal++, Excalidraw and PDF downcast to a rectangle plus a text box; Markdown, ENEX and Notion make a callout or heading block | none of the core writers |
| audio, video, file | reachnotes, JSON Canvas | Markdown, ENEX and Notion write an embed block; every writer that cannot carry the media object draws a labelled rectangle and keeps the original in the sidecar | nothing is dropped; the visible form is a labelled box |
| page metadata | reachnotes, Markdown, ENEX, Notion, SVG* | the sidecar keeps fields a target cannot show | nothing is dropped on a reach round trip |
| PDF or image page background | reachnotes, GoodNotes, PDF, Xournal++, SVG* | image and Supernote render an image background; text writers keep it in the sidecar | nothing is dropped on a reach round trip |
| an opaque vendor object from another format | the format's own adapter on a same-format round trip; reachnotes | Markdown* and SVG* carry it in the round-trip payload; every other core writer keeps it in the sidecar | no core writer drops it |

`*` again means the round-trip payload. So the honest statement is:
every component is represented, carried in a round-trip payload, or
reported with a named capability. A reach round trip through any
core writer preserves everything reach models; the report still names
what the visible target does not show.

## GoodNotes

Object kinds are the numbers the archive's live records carry
(`src/reach/notes/goodnotes/archive.py`). "Reader" is the branch that
consumes it; "writer" is what a write emits.

| kind | object | reader | writer | status |
|---|---|---|---|---|
| 7 | stroke, pencil, shape (f9 geometry), filled shape | yes | yes | now |
| 8 | RTF text box, lists, alignment | yes | yes | now |
| 9 | shape/other marked record | partial | partial | unverified |
| 12 | flowing paragraph (kind-12 text) | yes | yes | now |
| 21 | styled text run | yes | yes | now |
| 1 | image / attachment | yes | yes | now |
| 22 | connector (straight, elbow) | yes | yes | now |
| other live kinds | an object the reader has no branch for | kept in `opaque`, counted | same-format re-emit | now, same format only |
| page paper | PDF or image paper per page | yes | yes | now |
| document index, event log | open/import registration | yes | yes | now |
| document id, page ids | uuid graph | yes | yes | now |
| document title | notebook metadata | yes | yes | now |
| folder, cover | notebook metadata | partial | partial | unverified |
| starred pages, last-opened | app state | no | no | impossible in a file, app-owned |
| layers / z-order groups | stacking above paint order | partial | partial | unverified |
| tape, highlighter, stickers | decorative objects | partial | partial | unverified |
| audio recording per stroke | time-indexed audio track | no | no | the model has a page `audio` element, but this adapter does not map the recording |
| study sets, flashcards | app feature, stored in the document | no | no | impossible; flagged |
| handwriting recognition text | OCR layer beside strokes | no | no | unverified |
| shapes with text inside | shape plus child text | partial | partial | unverified |

The reader has a catch-all: an unknown live object kind is kept
verbatim in `opaque`, counted, and the read report names it. A
same-format write-back keeps it. A foreign opaque object is reported
lost by writers that cannot carry it; Markdown and SVG keep it in
their round-trip payload, and `.reachnotes` keeps it verbatim.

## Obsidian

An Obsidian note is a folder of markdown files plus attachments,
`.canvas` files and `.base` files. One note is one page; a vault is
many pages in one document.

| construct | canonical today | status |
|---|---|---|
| frontmatter (YAML) | page `frontmatter` | now |
| headings h1 to h6, paragraphs | block layer | now |
| bold, italic, strike, highlight, inline code | inline spans | now |
| links, wikilinks, aliases, block refs | inline spans | now |
| tags, nested tags | page `tags` and spans | now |
| unordered, ordered, nested lists | list blocks with nesting | now |
| task lists | checkbox state on list items | now |
| blockquotes, callouts | quote and callout blocks with flavour and fold | now |
| code fences with language | code block | now |
| tables (pipe) | table block | now |
| `$$...$$`, `$...$` | math block and inline math | now |
| horizontal rule | divider | now |
| images, audio, video, PDF embeds | embed block and media elements | now |
| `![[file.canvas]]` | embed block; a vault read includes the board | now |
| footnote references and definitions | span and block data | now |
| comments `%%...%%` | comment block | now |
| HTML in markdown | `raw` block | lossy |
| Dataview / plugin query blocks | carried as code or raw text | impossible to evaluate; flagged |
| `.canvas` | JSON Canvas page | now |
| `.base` (YAML views over vault data) | carried verbatim | impossible to reproduce; flagged |
| vault structure, folder tree | document and page names | now |
| mermaid diagrams | `raw` block of format `mermaid` | lossy |

Obsidian has no fixed page size; a page is a flow document. Canvas
targets lay blocks out with reach's own wrapping and font metrics,
declared as an approximation.

## Notion

Notion exports arrive as markdown plus CSV (databases) or as HTML.
The export itself is lossy by design: it prints markdown and CSV, not
Notion's block model.

| construct | canonical today | status |
|---|---|---|
| page, child page, sub-page tree | one page per exported markdown file | now |
| paragraph, headings h1 to h3 | block layer | now |
| bulleted, numbered, to-do lists | list blocks with nesting and checkbox state | now |
| toggle details | toggle block | now |
| quote, callout (emoji, colour) | quote and callout blocks | now |
| divider | divider block | now |
| code (language, caption) | code block | now |
| equation (block and inline) | math block and span | now |
| table, table row, column headers | table block | now |
| column list / columns | not mapped | unverified; lost |
| synced block, its copies | carried as content | impossible to keep synced; flagged |
| bookmark, embed, link preview | link or embed block | partial; unverified |
| image, video, audio, file, PDF | image element and embed blocks | now |
| database (inline or full page) with properties | database block plus inferred schema | now |
| database views (table, board, calendar, gallery, timeline) | view config carried | impossible to reproduce; flagged |
| formulas, relations, rollups | expression and last value carried | impossible to evaluate; flagged |
| mentions (person, page, date) | mention spans | text mentions now; other kinds unverified |
| comments | annotations | now |
| page icon, cover | page `icon` and `cover` | the export drops them; flagged lost |
| breadcrumb, table of contents, template button | derived blocks | lossy; regenerated on read |
| backlinks, synced databases | nothing | impossible in a file |

The Notion adapter reads a folder or its zip into pages, understands
Notion's markdown dialect (`<details>` as a toggle, an emoji
blockquote as a callout, page links as wikilinks), and turns every
CSV into a database block with an inferred property schema. It writes
one markdown file per page and one CSV per database, and names what
no export can hold: views, formulas, rollups, relations, synced
blocks, covers and icons. Only the Markdown + CSV export is read;
the HTML export needs the archived HTML adapter.

## Xournal++, Excalidraw, PDF and images

Known and declared approximations, kept here so the table is whole:

- **Xournal++**: shapes, lines and arrows flatten to `freedraw`
  outlines. The writer names shapes and lines/arrows in the report.
  Fills use the stroke colour because Xournal has no separate
  interior colour. Styled text is written in one style.
- **Excalidraw**: a closed path becomes `freedraw`, and text runs lose
  per-run styling. Declared.
- **PDF**: a print target. Reading it back reconstructs geometry, not
  editing intent; text boxes are an approximation. reach's own PDFs
  round-trip exactly only through the private page comment.
- **Raster images**: read as a one-page note; written as a PNG
  with the full document in a text chunk.

## Core readers

| adapter | reads | declares unread or lost |
|---|---|---|
| `enex` | notes, tags, timestamps, resources extracted and re-embedded | Evernote-specific attributes with no block equivalent |
| `remarkable` | v6 pages, strokes, stored widths, pressure, colours, templates as ruling | block kinds with no reader are counted; layers and groups are flattened |
| `notability` | classic archive strokes, widths, colours | the fractional-width blob, text, PDF backgrounds, images and audio |
| `boox` | protobuf pages, strokes, pressure, colours, pen families, text | page templates, background images, charcoal grain, rich text; media and resource files are counted |
| `pencilkit` | inks, strokes, per-point widths, pressure | azimuth, altitude, nib aspect, and the partial-erase mask |
| `ntb` | FlatBuffers op log, cubic Bezier strokes, title and page size | unknown op types are counted; text, images, PDF backgrounds, audio and erase masks |
| `sdocx` | pages, layers, stroke events, colours, pen sizes, pressure | non-stroke object types are counted; the string registry, page templates and backgrounds |

## What stays impossible, and how it is flagged

Anything app-owned or server-owned cannot travel in a file: GoodNotes
starred pages and study sets, Notion views, synced blocks, relations,
rollups, formulas, backlinks, Obsidian Dataview and `.base`
evaluation. Each gets one fidelity entry (`lost` or `approx` with a
named capability) and keeps its source bytes in the lossless bucket.

A print target is also a real limit: a PDF holds paths and text, not
an app's editable objects. Reading it back reconstructs geometry and
declares the inference. A plain text format cannot hold vector ink;
the ink is reported lost rather than turned into an unreadable blob
without saying so.

## Conversion-time flags

Every limitation below is reported with a named capability when it is
met, never left to be discovered.

| limitation | where it is flagged |
|---|---|
| GoodNotes app state: starred pages, study sets | app-owned, not in the archive; nothing to flag |
| a GoodNotes object kind the model has no branch for | `unmapped objects` (`approx`): kept verbatim, counted, survives a GoodNotes round trip, lost in other targets |
| a GoodNotes line (no connector form) | `lines` (`approx`) on write: written as its stroke |
| imports from another app that a text target cannot draw | `elements` (`lost`) per kind, per page |
| blocks a canvas target cannot carry before layout | `layout` (`approx`) when the writer lays them out; `blocks` (`lost`) when it has no block model |
| sticky notes and callouts on a plain ink target | `notes as text` (`approx`): fill and icon lost |
| sticky notes and frames on a shape-and-text target | `notes as shapes`, `frames as shapes` (`approx`): rectangle plus text |
| page metadata a target has no field for | `frontmatter`, `tags`, `cover`, `icon`, `ruling` (`lost`) |
| page backgrounds a target cannot embed | `background` (`lost`) |
| a foreign opaque object in another format | `opaque objects` (`lost`) |
| a format with no writer | the conversion refuses and names the writable alternative |
| Notion views, formulas, rollups, relations, synced blocks | `notion export` (`approx`) on read; `database` (`approx`) on write |
| Notion covers and icons | `covers and icons` (`lost`) |
| a Notion HTML export | not read on the core branch; use the Markdown + CSV export |
| Obsidian `.base` files, plugin queries, other attachments | `attachments` (`approx`): left beside the notes, not evaluated |
| a plain line or vector ink entering Markdown | `elements` (`lost`) |
| PDF as a reading source | geometry is reconstructed, ids and pressure inferred (`approx`) |
| GoodNotes pencil grain | `pencils`/`strokes` (`approx`): flat ink |
| flowing paragraphs laid out by reach | `flow text` (`approx`): wrap is ours |
| a text note written as sibling files (multi-page `.md`) | `pages` (`approx`): named files beside the first |
| an unknown ntb op type | `operations` (`lost`): counted and named |
| an object type sdocx does not map | `objects` (`lost`): counted and named |

These strings are what a caller sees in `conversion.report` and in
the `reach-notes` output; a test in `tests/test_notes_format.py`
fails when a loss happens with no entry.

## Adapters today

Twenty-one core adapters, one canonical document. "read" and "write"
are the capabilities the registry reports.

| adapter | extensions | read | write |
|---|---|---|---|
| reachnotes | `.reachnotes` | yes | yes |
| image | `.png`, `.jpg`, `.jpeg`, `.webp` | yes | yes (`.png` output) |
| pdf | `.pdf` | yes | yes |
| goodnotes | `.goodnotes` | yes | yes |
| xournal | `.xopp`, `.xoj` | yes | yes |
| excalidraw | `.excalidraw` | yes | yes |
| markdown | `.md`, `.markdown` | yes | yes |
| jsoncanvas | `.canvas` | yes | yes |
| notion | export folder or `.zip` | yes | yes |
| enex | `.enex` | yes | yes |
| svg | `.svg` | yes | yes |
| remarkable | `.rm`, notebook folder | yes | yes |
| notability | `.note` (classic) | yes | yes |
| ntb | `.ntb` (modern Notability) | yes | yes |
| sdocx | `.sdocx` | yes | yes |
| boox | `.note` (zip plus `note_info`), `.boox` | yes | yes |
| pencilkit | `.pkdrawing` | yes | yes |
| supernote | `.note` (SN_FILE_VER signature) | yes | yes |
| onenote | `.one` | yes | yes (object-space section plus sidecar) |
| nebo | `.nebo` | yes | yes (BINK ink plus sidecar) |
| noteful | `.noteful` | yes | yes (ink layer plus sidecar) |

Still refused, with the way in named in the error: MS-ISF and
the older Samsung `.sdoc`. Each note app exports PDF, and the PDF
adapter reads every page. A vendor adapter is a module of its own when
a format is documented and its objects are worth carrying exactly.
