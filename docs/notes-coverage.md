# Notes coverage: every vendor component against the canonical model

Working inventory for the universal interchange goal (2026-12-13).
It answers one question per row: can `.reachnotes` hold this object
today, and can a writer put it back where it came from?

Statuses:

- **now** — the canonical model holds it and the named writer emits it.
- **model** — the canonical model cannot hold it yet; a model
  addition is required (phase `canonical`).
- **lossy** — representable, but the target's shape differs; the
  writer must declare it in the fidelity report.
- **impossible** — no faithful representation exists in the target;
  it must be flagged on conversion and kept in the lossless bucket.
- **audit** — believed handled, not verified; a fixture must decide.

The model today (v1) has nine element kinds (`freedraw`, `path`,
`rectangle`, `diamond`, `ellipse`, `line`, `arrow`, `text`,
`image`), page backgrounds (`pdf`, `image`), a per-page `opaque`
list for verbatim vendor objects, and a document-level lossless
`source` bucket. Everything below is measured against that.

## GoodNotes

Object kinds are the numbers the archive's live records carry
(`src/reach/notes/goodnotes/archive.py`). "Reader" is the branch
that consumes it; "writer" is what a write emits.

| kind | object | reader | writer | status |
|---|---|---|---|---|
| 7 | stroke, pencil, shape (f9 geometry), filled shape | yes | yes | now |
| 8 | RTF text box, lists, alignment | yes | yes | now |
| 9 | shape/other marked record | partial | partial | audit |
| 12 | flowing paragraph (kind-12 text) | yes | yes | now |
| 21 | styled text run | yes | yes | now |
| 1 | image / attachment | yes | yes | now |
| 22 | connector (straight, elbow) | yes | yes | now |
| other live kinds | anything the app writes that the reader has no branch for | kept in `opaque` and counted | no | **fixed**: preserved and reported |
| page paper | PDF paper per page | yes | yes | now |
| document index, event log | open/import registration | yes | yes | now |
| document id, page ids | uuid graph | yes | yes | now |
| document title, folder, cover | notebook metadata | partial | partial | model |
| starred pages, last-opened | app state | no | no | impossible in a file, app-owned |
| layers / z-order groups | stacking above paint order | partial | partial | audit |
| tape, highlighter, stickers | decorative objects | audit | audit | audit |
| audio recording per stroke | time-indexed audio track | no | no | **model** (media track on a page) |
| study sets, flashcards | app feature, stored in the document | no | no | impossible; flag |
| handwriting recognition text | OCR layer beside strokes | audit | audit | audit |
| shapes with text inside | shape + child text | partial | partial | audit |

The reader's gap is the one the handoff already names: `read_page()`
has explicit branches for 7, 8, 9, 12, 21, 1 and 22 and no
catch-all, so an unhandled live kind disappears without an entry.
That contradicts rule 2 of the spec (lossless same-format round
trips) and is the first safety fix.

## Obsidian

An Obsidian note is a folder of markdown files plus attachments,
`.canvas` files and `.base` files. One note is one page; a vault is
many pages in one document, or many documents.

| construct | canonical today | status |
|---|---|---|
| frontmatter (YAML) | nothing | **model**: page-level `frontmatter` map |
| headings h1–h6, paragraphs | text element only, no structure | **model**: block layer |
| bold, italic, strike, highlight, inline code | `text.runs` holds text only | **model**: run styles |
| links `[a](b)`, wikilinks `[[a]]`, aliases, block refs | nothing | **model**: inline link/wikilink spans |
| tags `#a/b`, nested tags | nothing | **model**: tags |
| unordered, ordered, nested lists | nothing | **model**: list blocks with nesting |
| task lists `- [ ]`, `- [x]` | nothing | **model**: checkbox state |
| blockquotes, callouts `> [!note]` | nothing | **model**: quote/callout blocks with kind + fold |
| code fences with language | nothing | **model**: code block |
| tables (pipe) | nothing | **model**: table block |
| `$$…$$`, `$…$` | nothing | **model**: math block and inline math |
| horizontal rule | nothing | **model**: divider |
| images, audio, video, PDF embeds | `image` only (raster) | **model** for non-image media; image now |
| `![[file.canvas]]` | nothing | **model**: embed block |
| footnote references and definitions | nothing | **model** |
| comments `%%…%%` | nothing | **model** (carry, hidden) |
| HTML in markdown | nothing | **lossy**: keep raw HTML in a block's `raw` |
| Dataview / plugin query blocks | nothing | **impossible** to evaluate; carry as code + flag |
| `.canvas` (JSON nodes text/file/link/group + edges) | nothing | **model**: canvas page (nodes as elements, edges as arrows) |
| `.base` (YAML views over vault data) | nothing | **impossible** to reproduce; carry verbatim + flag |
| vault structure, folder tree | nothing | **model**: document-level `meta.vault` |
| mermaid diagrams | nothing | **lossy**: code block with language |

Obsidian has no fixed page size; a page is a flow document. The
canonical model needs a **flow page**: blocks with a width, no
coordinates, laid out at render time. Canvas targets (GoodNotes,
Xournal++, Excalidraw) then need a **flow-to-canvas layout** that
turns blocks into positioned text elements, declared as an
approximation (wrapping and font metrics differ).

### Status, 2026-12-13

The Markdown adapter (`src/reach/notes/markdown_adapter.py`) now
carries every row above except the ones marked impossible: frontmatter,
the whole block layer, inline spans, lists and checkboxes, nested
lists, quotes and callouts with flavour and folding, code, tables,
math (block and inline), dividers, image/audio/video/pdf embeds,
footnotes, comments, and a vault as many pages. The JSON Canvas
adapter (`jsoncanvas_adapter.py`) carries `.canvas` boards, and a
vault read includes them beside the markdown notes. Plugin queries
(Dataview) and `.base` evaluation remain impossible and are flagged;
HTML rides as a `raw` block; Mermaid as a `raw` block of format
`mermaid`.

## Notion

Notion exports arrive as markdown + CSV (databases as CSV) or as
HTML. The block vocabulary is larger than markdown's.

| construct | canonical today | status |
|---|---|---|
| page, child page, sub-page tree | nothing | **model**: nested page blocks |
| paragraph, headings h1–h3 | nothing | **model**: block layer |
| bulleted, numbered, to-do lists (nesting, indent) | nothing | **model** |
| toggle details | nothing | **model**: foldable block |
| quote, callout (emoji, colour) | nothing | **model** |
| divider | nothing | **model** |
| code (language, caption) | nothing | **model** |
| equation (block and inline) | nothing | **model** |
| table, table row, column headers | nothing | **model** |
| column list / columns | nothing | **model**: page-level columns |
| synced block, its copies | nothing | **impossible** to keep synced; carry + flag |
| bookmark, embed, link preview | nothing | **model** as link/embed block |
| image, video, audio, file, PDF | `image` only | **model** for the rest |
| database (inline or full page) with properties | nothing | **model**: database block + property schema |
| database views (table, board, calendar, gallery, timeline) | nothing | **impossible** to reproduce views; carry view config + flag |
| formulas, relations, rollups | nothing | **impossible** to evaluate; carry the formula + last value + flag |
| mentions (person, page, date) | nothing | **model**: user/page/date mention spans |
| comments | nothing | **model** (annotations) |
| page icon, cover | nothing | **model**: page `cover`, `icon` |
| breadcrumb, table of contents, template button | nothing | **lossy**: derived blocks, regenerate on read |
| backlinks, synced databases | nothing | **impossible** in a file |

Notion's export is lossy by design (it prints markdown/CSV, not a
document model). Reading the API JSON instead is a separate adapter
with better fidelity; the file adapter must still be honest about
what the export itself dropped.

### Status, 2026-12-13

The Notion adapter (`notion_adapter.py`) reads the export — a
folder or its zip — into pages: Markdown through the Markdown
reader, Notion's dialect understood (`<details>` as a `toggle`
block, an emoji blockquote as a `callout` with its icon, page links
as `wikilink`s), and every CSV as a `database` block with an
inferred property schema. It writes the same shape back, one
Markdown file per page and one CSV per database, and names what no
export can hold: views, formulas, rollups, relations, synced
blocks, covers and icons. HTML exports read through the Markdown
reader as `raw` blocks; not yet mapped: columns, bookmarks and
mentions beyond text.

## Xournal++, Excalidraw, PDF, images (already supported)

Known and declared approximations, kept here so the table is whole:

- **Xournal++**: shapes flatten to `freedraw`; a round trip of the
  conformance sample turns 10 elements into 12, and the report does
  not say which. **Audit** the writer's splits and name each.
- **Excalidraw**: `path` becomes `freedraw`; declared.
- **PDF**: a print target. Reading it back reconstructs geometry, not
  editing intent; text boxes are approximation, never exact.
- **Raster images**: read-only, one page per image.

## Cross-cutting model additions this inventory forces

1. **A block layer** (`blocks`: heading, paragraph, list, todo,
   quote, callout, code, table, math, divider, embed, database,
   child-page) with page `layout: "flow" | "canvas"`.
2. **Inline spans** richer than `text.runs`: styles, links,
   wikilinks, tags, mentions, math, footnotes.
3. **Media beyond raster images**: audio, video, PDF attachments.
4. **Page metadata**: frontmatter, cover, icon, tags, columns.
5. **Document metadata**: vault/project structure for folder-based
   formats.
6. **A flow-layout engine** so a block page can be written to a
   canvas vendor, with the approximation declared.
7. **Opaque safety net everywhere**: any object no branch handles is
   kept and reported, never dropped.

## What will stay impossible, and how it is flagged

Anything app-owned or server-owned cannot travel in a file: GoodNotes
starred/app state and study sets, Notion views, synced blocks,
relations, rollups, formulas, backlinks, plugin queries, Obsidian
`.base` evaluation. Each gets one fidelity entry (`lost` or
`approx` with a named capability) and keeps its source bytes in the
lossless bucket, so a conversion always says what it could not do.

## Conversion-time flags

Every limitation below is reported with a named capability when it
is met, never left to be discovered. This is the contract the
`lost`/`approx` vocabulary carries.

| limitation | where it is flagged |
|---|---|
| GoodNotes app state: starred pages, study sets | app-owned, not in the archive; nothing to flag |
| a GoodNotes object kind the model has no branch for | `unmapped objects` (`approx`): kept verbatim, counted, survives a GoodNotes round trip, lost in other targets |
| a GoodNotes line (no connector form) | `lines` (`approx`) on write: written as its stroke |
| imports from another app that a text target cannot draw | `elements` (`lost`) per kind, per page |
| blocks a canvas target cannot carry before layout | `layout` (`approx`): laid out as text boxes |
| sticky notes and callouts on a plain text target | `notes as text` (`approx`): fill and icon lost |
| page metadata a target has no field for | `frontmatter`, `tags`, `cover`, `icon`, `ruling` (`lost`) |
| page backgrounds a target cannot embed | `background` (`lost`) |
| Notion views, formulas, rollups, relations, synced blocks | `notion export` (`approx`) on read; `database` (`approx`) on write: "Notion's views do not survive" |
| Notion covers and icons | `covers and icons` (`lost`) |
| an HTML Notion export read as Markdown | `html pages` (`approx`) or a refusal naming the way in |
| Obsidian `.base` files, plugin queries, other attachments | `attachments` (`approx`): left beside the notes, not evaluated |
| a plain line or vector ink entering Markdown | `elements` (`lost`) |
| PDF as a reading source | geometry is reconstructed, ids and pressure inferred (`approx`) |
| GoodNotes pencil grain | `pencils`/`strokes` (`approx`): flat ink |
| flowing paragraphs laid out by reach | `flow text` (`approx`): wrap is ours |
| a text note written as sibling files (multi-page `.md`) | `pages` (`approx`): named files beside the first |

These strings are what a caller sees in `conversion.report` and in
the `reach-notes` output; a test in `tests/test_notes_format.py`
fails when a loss happens with no entry.

## Adapters today

Twenty-eight formats, one canonical document. "read" and "write" are the
capabilities the registry reports; every writer's limits are in
`notes-adapters.md` and every conversion names them.

| adapter | extensions | read | write |
|---|---|---|---|
| reachnotes | `.reachnotes` | yes | yes |
| image | `.png`, `.jpg`, `.jpeg`, `.webp` | yes | no |
| pdf | `.pdf` | yes | yes |
| goodnotes | `.goodnotes` | yes | yes |
| xournal | `.xopp`, `.xoj` | yes | yes |
| excalidraw | `.excalidraw` | yes | yes |
| markdown | `.md`, `.markdown` | yes | yes |
| jsoncanvas | `.canvas` | yes | yes |
| notion | `.zip` (export folder or zip) | yes | yes |
| html | `.html`, `.htm` | yes | yes |
| enex | `.enex` | yes | yes |
| drawio | `.drawio` | yes | yes |
| tldraw | `.tldr` | yes | no |
| inkml | `.inkml` | yes | yes |
| svg | `.svg` | no | yes |
| docx, odt, rtf | office documents | yes | no |
| remarkable | `.rm`, notebook folder | yes | no |
| saber, notability, boox | ink archives | yes | no |
| pencilkit | `.pkdrawing` | yes | no |
| uim | `.uim` | yes | no |
| epub | `.epub` | yes | no |
| jex | `.jex` | yes | yes |
| remarkable | `.rm`, notebook folder | yes | no |
| saber | `.sbn2`, `.sba` | yes | no |
| notability | `.note` (classic) | yes | no |
| ntb | `.ntb` (modern Notability) | yes | no |
| sdocx | `.sdocx` | yes | no |
| boox | `.note` (zip + note_info), `.boox` | yes | no |
| pencilkit | `.pkdrawing` | yes | no |
| uim | `.uim` | yes | no |

Still refused, with the way in named in the error: OneNote
(`.one`), Noteful, Nebo, MS-ISF and Supernote (whose `.note` is a
raster container read only through supernotelib today). reMarkable, Saber, classic
Notability, Boox and PencilKit joined the adapters above. Their native formats are documented (most publicly,
by reverse engineering) and each is a planned adapter; until one
exists, the message says to export PDF, which every one of those
apps can do and the PDF adapter reads every page of.
