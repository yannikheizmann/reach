# Core format mapping inventory

Status as of 2026-12-14, branch `notes`.

This is the working map behind the core-only goal: every object kind
of every core format, the canonical representation it becomes, the
choice made when semantics differ, and where the round-trip payload
keeps what a visible target cannot show.

The canonical vocabulary is in `reachnotes-spec.md` and
`reachnotes.schema.json`. This file does not replace them; it records
the per-vendor decisions the spec leaves open.

## 1. The canonical target

Elements: `freedraw`, `path`, `rectangle`, `diamond`, `ellipse`,
`line`, `arrow`, `text`, `image`, `note`, `frame`, `audio`, `video`,
`file`.

Blocks: `heading`, `paragraph`, `list`, `quote`, `callout`, `toggle`,
`code`, `table`, `math`, `divider`, `embed`, `database`,
`child-page`, `comment`, `raw`.

Channels: `pen` (kind, name, colour, size, highlighter), `widths`,
`pressures`, `tilts`, `z`, `layer`, `group`, `arrowheads`, `label`,
`spans`, `runs`.

Page: `layout` (`canvas` or `flow`), `page` size, `background`
(`pdf` or `image`), `ruling`, `frontmatter`, `tags`, `cover`, `icon`,
`columns`, `opaque`.

## 2. Universal mapping rules

1. **A stroke becomes `freedraw`.** Keep points, per-point widths,
   pressures, tilts, colour, opacity and a pen descriptor. A source
   that stores a shape as strokes is read as strokes unless its own
   object type says otherwise.
2. **A shape becomes its shape kind.** Rectangle, ellipse, diamond,
   line and arrow map directly. A closed polygon with no better kind
   becomes `path` with `closed: true`. A shape with a label becomes
   the shape plus `text`/`spans`, never a flattened picture.
3. **A connector becomes `arrow`.** Straight and elbow connectors map
   to `arrow` with points, start/end arrowheads and a label. A line
   without a head becomes `line`.
4. **A text box becomes `text`.** Runs and spans keep style. A flowing
   paragraph becomes a `text` element with `flow` metadata, or a
   `paragraph` block when the page is flow.
5. **A page image becomes `image`.** Audio, video and arbitrary files
   become `audio`, `video` and `file`.
6. **A sticky note becomes `note`; a frame or group becomes `frame`
   (or a `group` field when the target only groups).** A writer that
   cannot draw notes or frames downcasts to a rectangle plus a text
   box and reports the approximation.
7. **Layers become `layer` plus `z`.** A target without layers keeps
   paint order and reports the loss of the layer names.
8. **Page paper becomes `background` (pdf/image) or `ruling`.** A
   target without paper keeps the page and reports the paper.
9. **Unknown vendor objects become `opaque`.** They are counted,
   named in the report, and carried in the round-trip payload.
10. **App and server state is not invented.** Starred pages, study
    sets, views, formulas, synced blocks and query engines are
    reported impossible; their source bytes stay in `source` or the
    payload.

## 3. Per-format inventory

### GoodNotes

| vendor object | canonical | writer behaviour |
|---|---|---|
| kind 7 stroke | `freedraw` with widths, pressure, colour, pen | native stroke; pencil grain flattened and declared |
| kind 7 shape (f9) | `rectangle`, `ellipse`, `diamond`, `path` | native shape and fill; a bodyless line becomes a stroke |
| kind 8 RTF text box | `text` with `runs`, list data, alignment | native RTF box |
| kind 9 marked record | partial | opaque if no branch; payload |
| kind 12 flowing paragraph | `text` with flow metadata | native flowing text |
| kind 21 styled run | `text` with `runs` | native styled run |
| kind 1 image | `image` | native image/attachment |
| kind 22 connector | `arrow` with label and heads | native connector |
| paper | `background` pdf/image | native paper |
| document index/event log | registration metadata | native |
| document and page ids | ids | native |
| unknown live kind | `opaque` | same-format re-emit; payload elsewhere |
| layers | `layer`, `z` | partial; unverified |
| audio per stroke | `audio` element on the page | not read yet; payload |
| study sets, starred pages | impossible | reported |

### Notability classic `.note`

| vendor object | canonical | writer behaviour |
|---|---|---|
| `HandwritingObject` curves | `freedraw` with widths and colour | writer implemented: one curve per stroke |
| translucent highlighter | `freedraw` with `pen.highlighter`, opacity | writer implemented: alpha in `curvescolors` |
| fractional width blob | per-point widths | currently read as base width; sidecar keeps the exact widths |
| text | `text`/blocks | dropped by the visible archive; sidecar restores |
| PDF background | `background` pdf | dropped; sidecar restores |
| images, audio | `image`, `audio` | dropped; sidecar restores |

### Notability modern `.ntb`

| vendor object | canonical | writer behaviour |
|---|---|---|
| type-15 stroke op | `freedraw` with cubic flattening, widths, colour | writer implemented: one op per stroke |
| tool, colour, base width | `pen`, `strokeColor`, `widths` | writer implemented |
| title, page size | document title, page size | derived from the document and ink extent |
| text, images, PDF, audio | elements/blocks | dropped; sidecar restores |
| partial erase | erase mask | declared unread; sidecar keeps the document |
| unknown op types | `opaque`/payload | counted |

### Samsung Notes `.sdocx`

| vendor object | canonical | writer behaviour |
|---|---|---|
| page header | page size and ids | writer implemented |
| layer | `layer`, `z` | writer implemented: one layer per page |
| stroke object | `freedraw` with events, pressure, colour, pen size | writer implemented |
| compressed events | the same after fixed-point decoding | read; writer emits uncompressed |
| tool type | `pen.kind` | writer implemented |
| other object types | `opaque` | counted; sidecar restores |
| string registry | pen names/highlighter identity | not read; sidecar keeps the document |
| page templates/backgrounds | `ruling`/`background` | not read; sidecar keeps them |

### reMarkable v6

| vendor object | canonical | writer behaviour |
|---|---|---|
| line block | `freedraw` with stored widths, pressure, colour | writer implemented |
| SceneInfo paper | page size, `ruling` | writer implemented |
| layers/groups | `layer`, `z`, `group` | flattened on read; sidecar keeps the document |
| template art | `background`/`ruling` | ruling written; art declared lost, sidecar keeps the document |
| block kinds with no reader | `opaque` | counted; sidecar keeps the document |

### Onyx Boox

| vendor object | canonical | writer behaviour |
|---|---|---|
| `note_info` protobuf | title, page order, page size | writer implemented |
| point files | `freedraw` with pressure, colour, pen family | writer implemented |
| shape zips | `freedraw`/text/shape metadata | writer implemented |
| pen types | `pen.kind`, highlighter | writer implemented |
| templates/backgrounds | `ruling`/`background` | not read; sidecar keeps the document |
| charcoal/rich text | texture/runs | declared; sidecar keeps the document |
| media/resources | `image`/`file` | counted; sidecar restores |

### Apple PencilKit

| vendor object | canonical | writer behaviour |
|---|---|---|
| ink | `pen` colour and kind | writer implemented |
| stroke path | `freedraw` with per-point widths and force | writer implemented |
| other channels | `tilts` or payload | declared; sidecar keeps the document |
| partial erase | mask | declared; sidecar keeps the document |

### PDF

| vendor object | canonical | writer behaviour |
|---|---|---|
| content paths | `freedraw`, `path`, shapes, lines | native PDF drawing |
| text operators | `text` | native text |
| images | `image` | native image |
| page tree | pages and page sizes | native |
| annotations/forms | `opaque`/payload | reported |
| reach private comment | full page documents | exact reach round trip |

PDF is a print target: reading reconstructs geometry, not editing
intent. The report says so.

### Xournal++

| vendor object | canonical | writer behaviour |
|---|---|---|
| stroke | `freedraw` with per-point widths, pressure, fill | native stroke |
| text | `text` | native text |
| image | `image` | native image |
| pdf background | `background` pdf | native background |
| ruled/graph/dotted page | `ruling` | reported, not modelled |
| layers | `layer`, `z` | native layers |
| shapes/lines/arrows | outline strokes | flattened and declared |
| audio | `audio` | not read; payload |

### Excalidraw

| vendor object | canonical | writer behaviour |
|---|---|---|
| rectangle/ellipse/diamond | same | native |
| line/arrow | same | native |
| freedraw | `freedraw` | native |
| text | `text` | native, runs approximated |
| image | `image` | native |
| frame/embed/bookmark | `frame`/`file`/`text` | partial; payload |
| unknown element | `opaque` | same-format re-emit; payload |
| page background | none | reported |

### Markdown / Obsidian

| vendor object | canonical | writer behaviour |
|---|---|---|
| headings, paragraphs, lists, quotes, callouts, toggles, code, tables, math, dividers | blocks | native |
| bold/italic/strike/highlight/code/link/wikilink/tag/mention/math/footnote | spans | native |
| frontmatter/tags | page metadata | native |
| image/audio/video/pdf embed | embed block or media element | native |
| canvas board | JSON Canvas page | native through JSON Canvas |
| raw HTML/plugin query | `raw` block | carried, flagged |
| vector ink, shapes, page background | elements | payload; visible Markdown reports lost |
| `.base` evaluation | impossible | flagged |

### JSON Canvas

| vendor object | canonical | writer behaviour |
|---|---|---|
| text node | `note` with spans | native |
| file node | image/audio/video/pdf/file | native |
| link node | `text` with link span | native |
| group node | `frame` | native |
| edge | `arrow` with endpoints | native |
| free ink, shapes, lines | elements | payload; visible canvas reports lost |
| page background | none | payload |

### Notion export

| vendor object | canonical | writer behaviour |
|---|---|---|
| markdown page | flow page and blocks | native |
| CSV database | `database` block with schema/rows | native, views approximated |
| toggle/details | `toggle` | native |
| callout | `callout` | native |
| page link | `wikilink` | native |
| image/video/audio/file/PDF | media elements/embeds | native |
| columns, bookmarks, non-text mentions | partial | reported |
| views, formulas, rollups, relations, synced blocks, covers, icons | impossible/app-owned | flagged |
| canvas/ink | elements | payload |

### Evernote ENEX

| vendor object | canonical | writer behaviour |
|---|---|---|
| note | page | native |
| tags, created time | page metadata | native |
| ENML body | blocks and spans | native |
| resource | image/file/audio/video | native |
| en-media reference | resolved to the file | native |
| note attributes | frontmatter | carried |
| ink/canvas | elements | payload |

### SVG

| vendor object | canonical | writer behaviour |
|---|---|---|
| path/line/arrow | `freedraw`, `path`, `line`, `arrow` | native path; data-reach for exact type |
| rect/ellipse/circle/polygon | shapes/path | native |
| text | `text` | native |
| image | `image` | native |
| group/transform | geometry | approximate on foreign SVG |
| metadata | payload | native |
| CSS/unsupported element | reported | payload |

### Images

Read: one page, the image is the page background/element. Write:
rasterize the visible strokes and shapes into a PNG and embed the
full document in a `tEXt` chunk named `reach-roundtrip`; reading it
restores text, media, metadata and every other component the pixels
do not show.

### Supernote

| vendor object | canonical | writer behaviour |
|---|---|---|
| footer index, header | page order and page size | writer implemented |
| page metadata | page, ruling slot and ids | writer implemented |
| PNG layer | a raster page image | writer implemented: page-sized PNG with the full document payload |
| RATTA_RLE layer | raster page | reader implemented (palette, short/extended runs, X2 grayscale) |
| `TOTALPATH` vector strokes | `freedraw`/shapes | not decoded yet; declared |
| recognition text, keywords, links | text/blocks | not decoded yet; sidecar keeps the document |

### OneNote `.one`

| vendor object | canonical | writer behaviour |
|---|---|---|
| section and object space | title and flow or canvas page | reader implemented through the vendored pyOneNote parser |
| rich-text node | paragraph or heading block with spans | reader implemented |
| list outline element | list block with items | reader implemented; nesting flattened |
| image node | embed block and extracted file | reader implemented |
| embedded-file node | embed block and extracted file | reader implemented |
| table node | table block with rows and cell spans | reader implemented |
| page graph, page metadata | page order, size and titles | expanded through the page's object graph; titles kept in `frontmatter` |
| InkContainer / InkDataNode / InkStrokeNode | `freedraw` with points, pressure, colour, width and opacity | reader implemented (path, dimensions, scaling, offsets) |
| StrokePropertiesNode | pen tip, raster operation, transparency | reader implemented |
| revision history | content replay | declared: history is replayed rather than separated |
| other property sets | `opaque`/payload | counted and reported |

The writer re-emits the original section bytes for a same-format
round trip. From another format it emits the object-space subset:
page nodes, a title metadata object, rich-text objects and the ink
object graph for strokes and shapes. The full canonical document
rides in the sidecar, so blocks, media, page fields and opaque
objects restore. Opening the result in the OneNote application is not
claimed until an app-accepted round trip is recorded.

### Nebo `.nebo`

| vendor object | canonical | writer behaviour |
|---|---|---|
| `rel.json`, page list | page order | read and written |
| `meta.json` title and version | document title and `opaque` | read; version kept in `opaque` |
| page `meta.json` `pageExtent` | page width and height (millimetres to points) | written from the canonical page |
| BINK header and channels | page scale and pressure availability | read and written |
| BINK stroke (`x0`, `y0`, `i16` first differences, force) | `freedraw` points and `pressures` | read and written; deltas densified when a jump exceeds an `i16` |
| tag `pen-NNN` / `brush-NNNN` | pen name and `strokeWidth` | read and written |
| `.STYLE` tag CSS | `strokeColor`, `opacity`, highlighter | read and written |
| recognition spans and tags | none | declared; sidecar keeps the canonical document |
| `page.bdom`, `index.bdom` | none | kept as `opaque`; writer emits minimal shells |

The writer is a BINK v5 container with a style tag per stroke. Text,
images, blocks, metadata, recognition and foreign objects ride in the
sidecar.

### Noteful `.noteful`

| vendor object | canonical | writer behaviour |
|---|---|---|
| `AABBCCDE` container and footer | document identity and object index | read and written |
| notebook info record | title | read and written |
| document and page records | page order and size | read and written |
| layer record field 2 (`f1 01` strokes) | `freedraw` points, pressure, colour, opacity, width and highlighter | read and written |
| layer record field 2 (`f1 02` colour records) | colour and style changes | read and written |
| eraser mask segments | visible `freedraw` runs | read as runs; declared approximate |
| page record paper fields | `ruling` (`dot`, `grid`, `ruled`) | read and written |
| PDF background and image elements | none | declared; sidecar keeps them |
| unknown ink and container objects | `opaque` | kept and re-emitted by name |

The container, TLV and ink codecs are the vendored MIT-licensed
`openninoor/noteful-mcp` code in `src/reach/notes/_noteful/`; the
format doc is that project's `FORMAT.md`.

## 4. Refused core formats

These are not adapters. Their vocabulary is not documented enough to
claim a reader without guessing:

| format | objects to map | route today |
|---|---|---|
| Samsung `.sdoc` | older page/object container | export PDF |
| MS-ISF | Microsoft's ink stream as a standalone file | export PDF or use OneNote ink |

## 5. Round-trip payload matrix

Every core writer must preserve what it cannot show. The payload is
page-scoped canonical JSON; the reader restores it by id.

| writer | payload location | status |
|---|---|---|
| reachnotes | the document itself | native |
| Markdown | HTML comment | implemented |
| SVG | `<metadata>` plus `data-reach` | implemented |
| PDF | private page comment plus sidecar | implemented |
| GoodNotes | sidecar | implemented; archive member later |
| Xournal++ | sidecar | implemented; page element later |
| Excalidraw | sidecar | implemented; `customData` later |
| JSON Canvas | sidecar | implemented; top-level field later |
| Notion export | `.reachmeta.json` beside the export | implemented |
| ENEX | sidecar | implemented; element later |
| image | PNG `tEXt` | implemented |
| Supernote | PNG layer payload | implemented |
| classic Notability | sidecar | implemented |
| modern Notability `.ntb` | sidecar | implemented |
| Samsung Notes `.sdocx` | sidecar | implemented |
| reMarkable v6 | sidecar | implemented |
| Boox | sidecar | implemented |
| PencilKit | sidecar | implemented |
| OneNote | sidecar | implemented |
| Nebo | sidecar | implemented |
| Noteful | sidecar | implemented |

The fallback is implemented in `registry.save`: if a writer cannot
embed the payload, `<output>.reachmeta.json` records the dropped
fragments and a SHA-256 of the output. `registry.load` restores it
only while the output matches. The sidecar is not self-contained, but
it is reliable when the pair travels together.

## 6. Gaps this inventory names

- Every core adapter reads and writes. OneNote re-emits original bytes
  for a same-format input and writes the object-space subset otherwise;
  Nebo and Noteful write their ink containers.
- Every core writer now has a payload path: Markdown, SVG, image and
  Supernote embed; the rest write a sidecar. Embedding into the native
  archives is still goal work, but the data survives a reach round
  trip today.
- The matrix tests canvas elements; it does not yet test blocks,
  media, page metadata, backgrounds or opaque objects as a matrix.
- The fixtures cover GoodNotes, the ink archives and the text sources,
  but not every object kind of every core vendor.

The next implementation order is the seven writers, then the four
refused readers/writers, then the payload on every writer, then the
all-pairs matrix and fixtures.

## 7. Remaining vendor-reader mapping contract

This is the object-level contract for the gaps named in
`notes-vendor-gaps.md`. The closure status table there records what is
now implemented and what remains a Meta limit. "Meta" means the exact
object is kept as `opaque`/`source` because the visible canonical model
has no truthful element for it, and same-format input re-emits the
original bytes.

### Classic Notability `.note`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| `TextBlockMediaObject` / `textStore` | `text` with `runs`, position and size | a text box in the session | map |
| flow `attributedString` | `text` or paragraph block with `flow` metadata | flow text | map; layout is reach's |
| `PDFFile` / page layout PDF reference | page `background` (`pdf`, file, page) | paper file plus layout | map |
| `ImageMediaObject` / `Images/` file | `image` with position and size | image file plus placement | map |
| `Recordings/` audio | `audio` with its file | recording file | map; duration/position if present, otherwise declared |
| `curvesforces` | `pressures` | force array | map |
| `curvesaltitudeangles` | `tilts` | tilt array | map |
| `curvesazimuthunitvector` | `tilts` (azimuth channel) | tilt array | map |
| `curvesstyles` | pen/highlighter on `pen` | style enum | map |
| `curvesfractionalwidths` | `widths` if the per-point mapping can be proven | fractional array | map if proven; otherwise Meta and declared |
| unknown session keys | `opaque` | original key/value | Meta |

### Notability `.ntb`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| text op | `text` with runs | text op | map |
| image op / image resource | `image` | image op and file | map |
| PDF background op | page `background` | PDF file plus page | map |
| audio op | `audio` | audio resource | map |
| erase-mask op | visible stroke runs plus mask in `opaque` | mask op | map; runs are the visible choice |
| unknown op type | `opaque` and named in the report | original op | Meta; expand the op table each time a kind is identified |
| page/scroll state | page size and order | page state | map |

### reMarkable v6

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| text block | `text` or paragraph block | text block | map |
| layer / group block | `layer` / `group` | layer/group block | map |
| page in `.content` | one canonical page | page entry and `.rm` file | map every page |
| unknown block kind | `opaque`, counted by kind | original block | Meta; name the kind |
| template art | `ruling` name plus Meta for the art | template reference | map the name, Meta the art |

### Boox `.note`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| `template/json` page template | page `ruling` | template member | map |
| `resource/pb` background image | page `background` (`image`, file) | resource member | map |
| rich-text runs in shape metadata | `text` runs | shape text metadata | map |
| extra media/resource files | `image`/`audio`/`video`/`file` or Meta | resource member | map what has a placement; Meta the rest |
| charcoal grain | Meta | original resource | Meta; no canonical grain field |
| `stash/**` undo history | not content | not written | Meta; source keeps it |

### PencilKit `.pkdrawing`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| azimuth channel | `tilts` azimuth | channel array | map |
| altitude channel | `tilts` altitude | channel array | map |
| nib/aspect channel | Meta | original channel | Meta unless a canonical field is added |
| partial erase mask | visible stroke runs plus mask in `opaque` | mask data | map; runs are the visible choice |
| page/stroke set beyond the first | canonical page(s) | drawing per page | map every page |

### Supernote `.note`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| `TOTALPATH` vector stream | `freedraw`/`path` points | `TOTALPATH` | map |
| recognition text | `text`/paragraph with `flow` metadata | recognition block | map |
| RATTA_RLE/PNG layer | page raster/background | layer bitmap | already mapped |
| unknown layer protocol | `opaque` and named | original layer | Meta |

### OneNote `.one`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| rich-text formatting runs | `spans` (bold, italic, underline, strike, colour, size, font) | `RichTextOENode` runs | map |
| `Hyperlink` / `WzHyperlinkUrl` | span `link` | hyperlink run | map |
| note tags | page `tags` and span tags, or a comment block | note-tag objects | map what the model can hold; Meta the rest |
| revision history objects | not current page content | not written as current content | separate; Meta history |
| file/image/table objects | `file`/`image`/table block | native object | map (writer work) |
| audio/video embedded files | `audio`/`video`/`file` | file-data object | map if the object is a file; otherwise Meta |

### Noteful `.noteful`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| text-box element record | `text` with position and size | element record | map |
| PDF background file | page `background` (`pdf`, file, page) | file plus page record | map |
| sticker/other element kind | `image` or Meta | element record | map when it has an image/file; otherwise Meta by kind |
| existing image/shape/tape records | `image`/shape/`rectangle` | element records | already mapped |
| unknown element kind | `opaque` and named | original record | Meta |

### Nebo `.nebo`

| vendor object | canonical target | writer path | decision |
|---|---|---|---|
| typed text in `page.bdom` | `text` or paragraph block | BDOM text object | map |
| `DIAGRAM` label text | `text` | `DIAGRAM` tag | already mapped |
| recognition `CHAR`/`WORD`/`TEXT` spans | span text or `text` element | recognition tags | map where the payload has text |
| math `DIAGRAM` semantics | `math` block | math tag | map if the payload is documented; otherwise Meta |
| diagram semantics | shape/`raw` block | `DIAGRAM` tag | map documented shapes; Meta unknown semantics |
| `page.bdom`/`index.bdom` unread fields | `opaque` | original member | Meta |
