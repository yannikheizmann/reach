# The note format landscape

Research note for the universal interchange goal (2026-12-13). It maps
every established note format we could find, says how open it is, and
sets the adapter tiers `.reachnotes` grows in. Nothing here is a
promise until the adapter exists and has a fixture; the status column
says where each format stands.

Sources: the JSON Canvas specification, Inkterop's public format
documentation (MIT code, CC BY docs, reverse-engineered and validated
against the apps' own exports), Evernote's published ENEX doctype,
the tldraw file format documentation, the Xournal++, Excalidraw,
InkML and Xournal++ specifications, and the apps' own export help.
Claims about proprietary formats are marked **inferred** where they
come from third-party reverse engineering rather than the vendor.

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

`reachnotes` must hold all five. Ink and canvas are the canvas page;
flow text is the flow page; document formats map to either; app
exports feed all of them.

## 2. Ink formats

| format | vendor | openness | read | write | status in reach |
|---|---|---|---|---|---|
| `.goodnotes` | GoodNotes 5/6 | reverse-engineered, documented publicly | yes | yes | **adapter, tested** |
| `.xopp` | Xournal++ | open, XML + gzip | yes | yes | **adapter, tested** |
| `.xoj` | Xournal | open, XML | — | — | planned |
| `.excalidraw` | Excalidraw | open JSON | yes | yes | **adapter, tested** |
| `.canvas` | JSON Canvas (Obsidian, and the open spec) | open spec | — | — | planned, tier 1 |
| `.tldr` | tldraw | JSON, documented shape | — | read | planned, tier 1 |
| `.rm` | reMarkable v6 / Paper Pro | reverse-engineered, documented | — | — | planned, tier 2 |
| `.ntb`, `.note` | Notability (modern FlatBuffers, legacy zip) | reverse-engineered, documented | legacy now | — | **adapter** for legacy; `.ntb` planned |
| `.sdocx` | Samsung Notes | reverse-engineered, documented | — | — | planned, tier 2 |
| `.noteful` | Noteful | reverse-engineered, documented | — | — | planned, tier 2 |
| `.sba`, `.sbn2` | Saber | open BSON | **now** | — | **adapter** |
| `.note` | Supernote | raster only, vector in progress | — | — | planned, tier 3 (raster) |
| `.note` | Onyx Boox | reverse-engineered, documented | **now** | — | **adapter** |
| `.one` | OneNote | reverse-engineered, documented (MS-ONESTORE) | — | — | planned, tier 2 (read) |
| `.pkdrawing` | Apple PencilKit | reverse-engineered | **now** | — | **adapter** |
| `.nebo` | Nebo / MyScript | BINK codec, partially documented | — | — | tier 3 |
| InkML | W3C | open standard | — | — | planned, tier 1 |
| Wacom UIM, MS-ISF | Wacom / Microsoft | documented by Inkterop | **UIM now**; ISF pending | — | UIM **adapter** |
| `.svg` | W3C | open standard | — | yes | planned, tier 1 (write) |
| `.pdf` | ISO 32000 | open standard | yes | yes | **adapter, tested** |

Notes that matter for design:

- **Layers and z-order.** GoodNotes, Notability, Samsung, and
  Xournal++ all have layers or stacking; tldraw and JSON Canvas
  order by array index. The canonical page needs explicit `z` and
  a `layer` name, not only paint order.
- **Pressure and width per point.** Most ink formats store per-point
  width, some pressure and tilt. The model keeps `widths`; it needs
  optional `pressures` and `tilts`, and a `pen` descriptor (kind,
  colour, size, highlighter flag).
- **Text inside shapes.** Notability, OneNote and Samsung allow a
  label bound to a shape. The model must express this, not flatten
  it: a shape element with `text` and `spans`.
- **Ruled paper.** reMarkable, Supernote, Boox and Notability carry a
  page template (lined, dotted, grid, staff). Add `ruling` beside
  `background`.
- **Groups.** tldraw, Excalidraw, JSON Canvas and GoodNotes 6 have
  groups; add `group` membership plus an optional group element.

## 3. Canvas formats

| format | openness | read | write | notes |
|---|---|---|---|---|
| JSON Canvas `.canvas` | open spec (2024) | planned | planned | nodes: text, file, link, group; edges with sides, ends, colours |
| Excalidraw `.excalidraw` | open JSON | yes | yes | done |
| tldraw `.tldr` | documented JSON snapshot | planned | read | records-based; shapes: geo, text, note, frame, arrow, draw, image, embed, bookmark |
| draw.io / diagrams.net `.drawio` | open XML | planned | planned | mxGraph model; very expressive shapes |
| Mermaid `.mmd` | open text DSL | — | write | diagrams as code; a lossy render target |
| Apple Freeform | proprietary | — | — | export PDF/SVG only; **no native adapter** |
| Miro, Mural, FigJam | proprietary | — | — | export SVG/PDF; **no native adapter** |
| Concepts, Milanote, Scrintal, Kosmik | proprietary | — | — | export PDF/SVG only |

Canvas specifics the model needs: **frames** (a labelled container
that clips), **sticky notes**, **embeds** (iframe/video), **bookmarks**
(link cards), **connector labels and arrowheads**, and **groups**.

## 4. Flow-text formats

| format | openness | read | write | notes |
|---|---|---|---|---|
| Markdown (CommonMark, GFM) | open | planned | planned | the base of Obsidian, Logseq, Joplin, Roam exports, Notion export |
| MDX | open | — | — | markdown plus JSX; carry JSX as raw |
| Djot | open | — | — | markdown successor syntax |
| Org mode | open | — | — | Emacs; lists, tables, drawers, babel blocks |
| AsciiDoc | open | — | — | docbook-ish blocks and attributes |
| reStructuredText | open | — | — | Sphinx directives |
| HTML | open | — | — | the lowest common denominator, and Notion's other export |
| LaTeX, Typst | open | — | — | typesetting; blocks map to sections and math |
| DOCX, ODT, RTF | ISO / OASIS / MS | — | — | office documents; page layout, styles |
| EPUB | open | — | — | published books |

The flow forms matter because most note apps export **to** one of
them, so a good markdown/HTML reader is the widest net in the
landscape: Obsidian, Logseq, Roam, Joplin, Notion, Bear, Craft,
Heptabase, AnyType, Capacities and Tana all export markdown or HTML.

## 5. App exports and archives

| app | native | export we can read | status |
|---|---|---|---|
| Obsidian | markdown vault + `.canvas` + `.base` | the vault itself | planned, tier 1 |
| Notion | server-side blocks | markdown + CSV, HTML | planned, tier 1 |
| Evernote | proprietary | ENEX (published DTD), HTML | planned, tier 1 |
| Joplin | SQLite + resources | JEX (tar), markdown, RAW | planned, tier 1 (JEX) |
| Logseq | markdown / EDN | the graph folder | planned, tier 2 |
| Roam Research | server-side | JSON, markdown | planned, tier 2 |
| Bear | SQLite | `.bear2bk` (SQLite/zip), markdown | tier 3 |
| Apple Notes | protobuf, undocumented | PDF, HTML, markdown via Shortcuts | tier 3 (export only) |
| Google Keep | server-side | Takeout HTML/JSON | planned, tier 3 |
| OneNote | `.one` sections | `.one` files, PDF | tier 2 (read) |
| AnyType, AFFiNE, AppFlowy, Trilium | local DBs | markdown / JSON export | tier 3 (export only) |
| Tana, Capacities | server-side | JSON / markdown | tier 3 (export) |
| Confluence, Coda, Google Docs | server-side | HTML/XML, DOCX | tier 3 (export) |

## 6. What is genuinely impossible, and why

App state and server state cannot travel in a file. The list is
short, and each item gets a named fidelity entry and keeps its source
bytes in the lossless bucket:

- **Views over data.** Notion database views, Tana queries, Obsidian
  Dataview. The data can travel; the query engine cannot.
- **Formulas and computed properties.** Notion formulas, rollups,
  relations; carry the expression and the last computed value.
- **Synced blocks and transclusion.** One source, many renderings;
  a copy is not a sync.
- **Backlinks and graph indexes.** Derivable from the content, but
  the index belongs to the app.
- **App-owned state.** GoodNotes starred pages and study sets,
  Notability's recording bindings, reMarkable's cloud state.
- **Plugin behaviour.** Obsidian plugins, Excalidraw libraries,
  Notion integrations: the data is carried, the behaviour is not.
- **Live collaboration and comments threads with authors' identities**
  where the export drops them.

## 7. Adapter tiers

Tier 1 is open or published, and covers most of the market through
exports: **JSON Canvas, tldraw (read), draw.io, Markdown/HTML,
ENEX, JEX, InkML, SVG, DOCX/ODT/RTF, EPUB**. Tier 2 is documented
reverse engineering with per-format specs, where a file changes hands
as a native archive: **reMarkable, Notability, Samsung, Noteful,
Saber, Boox, OneNote (read), PencilKit (read), Wacom UIM, MS-ISF,
Xournal, Nebo (read)**. Tier 3 is export-only: **Apple Notes,
Freeform, Miro, Mural, FigJam, Supernote (raster), Bear, Google Keep,
AnyType/AFFiNE/AppFlowy/Trilium, Tana, Capacities, Coda, Confluence**.

The order of work is tier 1, because each tier-1 adapter also serves
every app whose export is that format. GoodNotes, Xournal++,
Excalidraw, PDF and raster images are already done; the model and
safety phases come first, then the tier-1 adapters, then tier 2.
