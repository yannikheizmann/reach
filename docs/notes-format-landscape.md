# The note format landscape

Research note for the universal interchange goal, updated 2026-12-14
against the adapters registered in `src/reach/notes/`. It maps every
established note format we could find, says how open it is, and says
where each format stands. Nothing here is a promise until the adapter
exists and has a fixture; the status column is the current state.

Sources: the JSON Canvas specification, Inkterop's public format
documentation (MIT code, CC BY docs, reverse-engineered and validated
against the apps' own exports), Evernote's published ENEX doctype,
the tldraw file format documentation, the Xournal++, Excalidraw and
InkML specifications, and the apps' own export help. Claims about
proprietary formats are marked **inferred** where they come from
third-party reverse engineering rather than the vendor.

## 1. How to read this

Formats fall into five families, and each family stresses the
canonical model differently:

| family | what it is | model pressure |
|---|---|---|
| **Ink** | pen strokes on pages, page by page | geometry, pressure, width, tilt, layers |
| **Canvas** | objects placed on an infinite plane | z-order, groups, frames, connectors |
| **Flow text** | a document of blocks | blocks, inline spans, nesting |
| **Document** | print/office page layout | pages, styles, tables, images |
| **App export** | a vendor's own archive | everything above, plus provenance |

`reachnotes` holds all five. Ink and canvas are the canvas page; flow
text is the flow page; document formats map to either; app exports
feed all of them.

The core set is the page-based notes people actually use: GoodNotes,
PDF, Xournal++, Excalidraw, Notability, OneNote, Samsung Notes,
reMarkable, Supernote, Boox, PencilKit, Nebo/Noteful, images, and the
text side Markdown/Obsidian, JSON Canvas, Notion, Evernote and SVG.
The extended adapters are archived on `notes-extended`; see
`notes-extended-coverage.md`. The core object inventory is in
`notes-core-mapping.md`. The rest of this file is landscape research.

Status vocabulary:

- **adapter**: registered, read and write.
- **read adapter**: registered, reads; no writer yet.
- **write adapter**: registered, writes; no reader yet.
- **refused**: no reader; the conversion error names the route
  (usually export PDF).
- **archived**: removed from this branch and preserved on
  `notes-extended`.
- **not implemented**: no adapter; the format is research only.

## 2. Ink formats

| format | vendor | openness | read | write | status in reach |
|---|---|---|---|---|---|
| `.goodnotes` | GoodNotes 5/6 | reverse-engineered, documented publicly | yes | yes | **adapter** |
| `.xopp` | Xournal++ | open, XML + gzip | yes | yes | **adapter** |
| `.xoj` | Xournal | open, XML | yes | yes | **adapter** |
| `.excalidraw` | Excalidraw | open JSON | yes | yes | **adapter** |
| `.canvas` | JSON Canvas (Obsidian, open spec) | open spec | yes | yes | **adapter** |
| `.tldr` | tldraw | JSON, documented shape | no | no | **archived** |
| `.rm` | reMarkable v6 / Paper Pro | reverse-engineered, documented | yes | yes | **adapter** |
| `.ntb` | Notability modern | reverse-engineered, documented | yes | yes | **adapter** |
| `.note` | Notability classic | reverse-engineered, documented | yes | yes | **adapter** |
| `.sdocx` | Samsung Notes | reverse-engineered, documented | yes | yes | **adapter** |
| `.noteful` | Noteful | reverse-engineered, documented | no | no | **refused** |
| `.sba`, `.sbn2` | Saber | open BSON | no | no | **archived** |
| `.note` | Supernote | footer-first container, PNG layers | yes | yes | **adapter**: PNG layers; RATTA_RLE and TOTALPATH declared |
| `.note` | Onyx Boox | reverse-engineered, documented | yes | yes | **adapter** |
| `.one` | OneNote | documented (MS-ONESTORE) | yes | no (same-format bytes) | **read adapter**: text and images; the revision-store writer is pending |
| `.pkdrawing` | Apple PencilKit | reverse-engineered | yes | yes | **adapter** |
| `.nebo` | Nebo / MyScript | BINK codec, partially documented | no | no | **refused** |
| InkML | W3C | open standard | no | no | **archived** |
| `.uim` | Wacom UIM | documented by Inkterop | no | no | **archived** |
| MS-ISF | Microsoft | documented by Inkterop | no | no | **refused** |
| `.svg` | W3C | open standard | yes | yes | **adapter**: exact for reach-written SVG via its payload; foreign SVG is read approximately |
| `.pdf` | ISO 32000 | open standard | yes | yes | **adapter** |
| PNG, JPEG, WebP | raster images | open | yes | yes (PNG) | **adapter**: read a page; write a raster page with the document in a PNG text chunk |

Notes that matter for design:

- **Layers and z-order.** GoodNotes, Notability, Samsung and
  Xournal++ all have layers or stacking; tldraw and JSON Canvas order
  by array index. The canonical page has explicit `z` and a `layer`
  name, not only paint order. GoodNotes layers are read partially and
  are still unverified.
- **Pressure and width per point.** Most ink formats store per-point
  width, some pressure and tilt. The model keeps `widths`, optional
  `pressures` and `tilts`, and a `pen` descriptor (kind, colour, size,
  highlighter flag). Not every adapter reads every channel; each
  reader names what it drops.
- **Text inside shapes.** Notability, OneNote and Samsung allow a
  label bound to a shape. The model can express a shape with `text`
  and `spans`, but the adapters that read those formats are partial.
- **Ruled paper.** reMarkable, Supernote, Boox and Notability carry a
  page template (lined, dotted, grid, staff). The model has `ruling`
  beside `background`.
- **Groups.** tldraw, Excalidraw, JSON Canvas and GoodNotes 6 have
  groups; the model has `group` membership and a frame element.

## 3. Canvas formats

| format | openness | read | write | status and notes |
|---|---|---|---|---|
| JSON Canvas `.canvas` | open spec (2024) | yes | yes | **adapter**: text, file, link and group nodes; edges with sides, ends and colours |
| Excalidraw `.excalidraw` | open JSON | yes | yes | **adapter** |
| tldraw `.tldr` | documented JSON snapshot | no | no | **archived**; the reader is preserved on `notes-extended` |
| draw.io / diagrams.net `.drawio` | open XML | no | no | **archived**; the adapter is preserved on `notes-extended` |
| Mermaid `.mmd` | open text DSL | no | no | **not implemented**; a diagram source, not a note target |
| Apple Freeform | proprietary | no | no | export PDF/SVG only; no native adapter |
| Miro, Mural, FigJam | proprietary | no | no | export SVG/PDF; no native adapter |
| Concepts, Milanote, Scrintal, Kosmik | proprietary | no | no | export PDF/SVG only |

Canvas specifics the model has: **frames** (a labelled container that
clips), **sticky notes**, **embeds** (iframe/video), **bookmarks**
(link cards), **connector labels and arrowheads**, and **groups**.

## 4. Flow-text formats

| format | openness | read | write | status and notes |
|---|---|---|---|---|
| Markdown (CommonMark, GFM) | open | yes | yes | **adapter**: the base of Obsidian, Logseq, Joplin and Roam exports, and Notion's markdown export; ink and shapes ride in a round-trip comment for reach |
| HTML | open | no | no | **archived**; the ENEX adapter keeps an internal ENML helper |
| DOCX | ISO | no | no | **archived** |
| ODT | OASIS | no | no | **archived** |
| RTF | Microsoft | no | no | **archived** |
| EPUB | open | no | no | **archived** |
| JEX | open tar | no | no | **archived** |
| MDX | open | no | no | **not implemented**; markdown plus JSX, carry JSX as raw |
| Djot | open | no | no | **not implemented**; markdown successor syntax |
| Org mode | open | no | no | **not implemented**; Emacs lists, tables, drawers, babel blocks |
| AsciiDoc | open | no | no | **not implemented** |
| reStructuredText | open | no | no | **not implemented** |
| LaTeX, Typst | open | no | no | **not implemented**; typesetting, blocks map to sections and math |

The flow forms matter because most note apps export **to** one of
them, so the Markdown reader is the widest net in the landscape:
Obsidian, Logseq, Roam, Notion, Bear, Craft, Heptabase, AnyType,
Capacities and Tana all export markdown or HTML. Markdown raw blocks
carry HTML that has no block mapping.

## 5. App exports and archives

| app | native | export we can read | status |
|---|---|---|---|
| Obsidian | markdown vault + `.canvas` + `.base` | the vault itself | **adapter** through Markdown and JSON Canvas; `.base` is carried, not evaluated |
| Notion | server-side blocks | markdown + CSV | **adapter**; HTML export is archived |
| Evernote | proprietary | ENEX (published DTD), HTML | **adapter** through ENEX; the HTML adapter is archived |
| Joplin | SQLite + resources | JEX (tar), markdown, RAW | **not implemented**; JEX is archived, Markdown still reads a Joplin export |
| Logseq | markdown / EDN | the graph folder | **not implemented** as a dedicated adapter; a markdown vault reads through Markdown |
| Roam Research | server-side | JSON, markdown | **not implemented** |
| Bear | SQLite | `.bear2bk` (SQLite/zip), markdown | **not implemented** |
| Apple Notes | protobuf, undocumented | PDF, HTML, markdown via Shortcuts | **not implemented**; export only |
| Google Keep | server-side | Takeout HTML/JSON | **not implemented** |
| OneNote | `.one` sections | `.one` files, PDF | **read adapter**: text and images; cross-format writer pending |
| AnyType, AFFiNE, AppFlowy, Trilium | local DBs | markdown / JSON export | **not implemented**; export only |
| Tana, Capacities | server-side | JSON / markdown | **not implemented** |
| Confluence, Coda, Google Docs | server-side | HTML/XML, DOCX | **not implemented**; export only |

## 6. What is genuinely impossible, and why

App state and server state cannot travel in a file. The list is short,
and each item gets a named fidelity entry and keeps its source bytes
in the lossless bucket:

- **Views over data.** Notion database views, Tana queries, Obsidian
  Dataview. The data can travel; the query engine cannot.
- **Formulas and computed properties.** Notion formulas, rollups,
  relations; carry the expression and the last computed value.
- **Synced blocks and transclusion.** One source, many renderings; a
  copy is not a sync.
- **Backlinks and graph indexes.** Derivable from the content, but the
  index belongs to the app.
- **App-owned state.** GoodNotes starred pages and study sets,
  Notability's recording bindings, reMarkable's cloud state.
- **Plugin behaviour.** Obsidian plugins, Excalidraw libraries, Notion
  integrations: the data is carried, the behaviour is not.
- **Live collaboration and comment threads with authors' identities**
  where the export drops them.
- **A print target's editability.** A PDF holds paths and text, not
  editable vendor objects; reading it reconstructs geometry.

A file format can also be a real limit: plain Markdown has no vector
ink, so ink entering Markdown is reported lost rather than silently
turned into a blob. That is a declared loss, not a hidden one.

## 7. Adapter tiers

Tier 1 is open or published: **JSON Canvas, Markdown, ENEX, SVG**.
All four are core adapters. SVG reads its own output exactly through
embedded metadata and foreign SVG approximately.

Tier 2 is documented reverse engineering with per-format specs, where
a file changes hands as a native archive: **GoodNotes, Xournal++,
Excalidraw, PDF, Notability (classic and modern), Samsung, reMarkable,
Boox, PencilKit**. These are core adapters; GoodNotes, Xournal++,
Excalidraw, PDF, both Notability formats, Samsung Notes,
reMarkable, Boox, PencilKit and Supernote write, the rest read.
Noteful, MS-ISF and Nebo remain refused or goal work; OneNote is
read-only for cross-format work.

The archived tier-1 and tier-2 adapters (tldraw, draw.io, HTML, JEX,
InkML, DOCX/ODT/RTF, EPUB, Wacom UIM, Saber) live on
`notes-extended`.

Tier 3 is export-only: **Apple Notes, Freeform, Miro, Mural, FigJam,
Bear, Google Keep, AnyType/AFFiNE/AppFlowy/Trilium, Tana,
Capacities, Coda, Confluence**. They are not adapters; the way in is
an export, usually PDF or markdown.

The order of work is the core set: GoodNotes, PDF, Xournal++,
Excalidraw, both Notability formats, Samsung Notes, reMarkable,
Boox, PencilKit, raster images and Supernote already read and
write. OneNote reads and re-emits original bytes; Nebo and Noteful
need readers and writers. The
canonical model, fidelity policy and the round-trip payload are in
place. The remaining work is named per format, not implied.
