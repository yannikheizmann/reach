# Notes adapters and the mapping rulebook

`.reachnotes` is the interchange document for notes: one JSON file,
a list of pages, each an A3-shaped sheet (or the source's own
size) with a background (a PDF page, an image, or blank paper) and
ink elements on top. Adapters read vendor files into it and write
it back out. Every conversion answers with a fidelity report, and
that report is what this page promises.

## The model in one table

| concept | reachnotes | notes |
|---|---|---|
| page size | `page.width`, `page.height` | in points |
| paper | `background.type = "pdf"`, `file`, `page` | a rendered pdf page |
| photograph | `background.type = "image"`, `file` | the image itself |
| pen stroke | `freedraw` + `points` + `widths` | per-point width when the source has it |
| closed shape with interior | `path` + `closed` + `backgroundColor` + `fillOpacity` | the shape tools' box |
| vector shape | `rectangle`, `ellipse`, `diamond`, or a `path` with a `shape` hint | keeps its native form where the target has one |
| arrow | `arrow` + `points` | a route, with a head in the stroke-only formats |
| typed text | `text` + `text`, `fontSize`, position | real text, not paths |
| image element | `image` + `file`, position, size | a picture placed on the page |
| vendor object | `opaque` | bytes the model does not draw, kept for its own format |
| identity | every element has an `id` | stable within the document |
| provenance | `conversion` + `source` | adapter, source hash, and the source bytes |

## Statuses

`exact` means the concept survived byte for byte in the model.
`approx` means it survived with a stated difference. `lost` means
it did not survive; the report says what and why, and a lossy
import keeps the source file in the document's lossless bucket
when its bytes are available. A conversion with no entries is
exact by definition.

## Adapters

### reachnotes (read, write)

The native format. Reading validates; writing validates. The
report is always exact. Unknown extra fields on elements ride
through untouched.

### image (read)

A photograph becomes a one-page note whose background is the
image, sized at its pixel dimensions (approximately 96 dpi; the
viewer scales the sheet). The image file stays beside the
document, referenced by name.

### pdf (read, write, roundtrip-comments)

Out: ink is written as stroked paths at its real point widths,
shapes carry their fills and alphas (PDF ExtGState), text is text
(Helvetica, an approximation of the app's face), image elements and
image backgrounds are embedded (jpeg passthrough, png decoded to
rgb), and a pdf-page background is redrawn as vector elements so
foreign viewers see the paper.

Every page also carries its canonical page document, zlib
compressed, as a private comment (`reach-page-z <base64>`).
Viewers ignore comments;
reach restores the document from them, so our own PDF round trip
is exact — verified by the test suite over random documents.

In: a PDF carrying reach's comments restores its exact pages. A
foreign PDF opens through its page tree, every page with the pdf as
its background, and each content stream is unflattened: lines,
curves and rectangles become strokes or filled shapes, text becomes
text at its position and size (literal and hex strings, `Tj`, `TJ`
arrays with word gaps, the quote operators, UTF-16 and escapes), and
embedded images are extracted beside the note as image elements.
Types, ids and pressure are inferred (declared). That is the honest
limit of unflattening, and the reason a `.goodnotes` import is exact
where a PDF is not.

### xournal (read, write)

Xournal++'s open notebook format: gzip-compressed XML, pages with
a size and an optional pdf background, layers of strokes whose
points are space-separated floats and whose width is one number
or one per point, colours `#rrggbbaa`, and `fill` as the interior
alpha. Text is text. reach reads it into pages and writes it back
the same way (shapes as their closed outlines, which the report
names). A ruled, graph or coloured page has no field in the model,
so it reads as a blank page and the report says so, as does a text
font family other than the default. The format has
no object ids; ids are minted on import.

### excalidraw (read, write)

The open canvas JSON. Elements share reach's vocabulary one to
one (rectangle, ellipse, diamond, line, arrow, freedraw, text),
so a scene round-trips almost untouched: points, pressures,
colours, opacity and text all survive. There are no pages; a
multi-page document writes one file per page, and the page is
sized to the drawing. Canvas styling the model has no field for
(roughness, stroke style, fill style, font family, alignment) is
declared when a file uses it. A filled `path` becomes a freedraw whose
interior colour rides in `backgroundColor` (the canvas draws the
outline).

### goodnotes (read, write)

The archive is a ZIP whose pages are protobuf record streams with
Apple-LZ4 stroke blobs; the event log holds page order, size, paper
and the paper's page. reach reads and writes it with its own code:
the wire format, the LZ4 frame, the `tpl` path container, the page
records and the event log are implemented in
`src/reach/notes/goodnotes/`, standard library only. The reusable
parsers found in the wild were not vendored: they are GPL,
depend on numpy and PyMuPDF, or are not Python.

Mapping:

| GoodNotes | reachnotes | status |
|---|---|---|
| page order (position keys) and canvas | pages, in display order, at the paper's size | exact |
| paper PDF and its page | `background` (pdf, file, page), the paper kept beside the document | exact |
| stroke path (`tpl`, pressure and uniform layouts), per-point widths, colour, opacity | `freedraw` with `points`, `widths`, colour, opacity | exact |
| filled shape (outline `f9` plus fill `f7`) | `path`, closed, with fill colour and alpha | exact |
| recognised shape without a fill (`f9` geometry) | `path` with its `shape` hint (rectangle, ellipse, polygon) | exact |
| connector (kind 22, straight or elbow) | `arrow` with its route, colour and width | exact |
| text box (kind 8, Cocoa RTF) | `text` with `runs`: content, styling, paragraph list (marker, id, level) and alignment | exact |
| text object (kind 21, Cocoa run blob) | `text` with `runs`: content, colour, size, font, bold, italic, underline, strike, list and alignment | exact |
| "start typing" paragraph (kind 12, RTF, no geometry) | `text` with `runs` and `flow` metadata, laid out in reading order | approximate (layout), exact (write back) |
| image placements (attachment and matrix) | `image` with its file, position and size | exact |
| pencil grain | flat ink at the recorded width and colour | approximate |

Writing maps the same model back: strokes as `tpl` paths at their
real widths (the pressure layout when widths vary), shapes as `f9`
geometry (rectangle centre and size, ellipse semi-axes, polygon
corner points) plus their fill object, arrows as kind-22
connectors, text with `runs` as a native kind-21 object in an
uncompressed `bv4-` frame, plain typed text as an RTF text box,
images as attachments
with their placement matrix, and the paper PDF embedded as page paper.
Exports include a fresh document UUID in the notebook creation event,
the schema version, and events and indexes for page and attachment members.
GoodNotes app import is verified separately from reach's round trip.
A connector variant the published
format does not describe stays in the opaque bucket rather than
being guessed at, so a same-format round trip keeps its bytes. A
plain line has no connector form (connectors always carry the app's
arrowhead), so it is written as its stroke and reported; a polyline
arrow that is not an orthogonal elbow keeps its leading legs as ink
and its last as a connector, also reported.

The independent reference parser reads an archive reach wrote
with the same pages, strokes, fills, page sizes and paper — the
cross-check that this is the real format, not a dialect.

### markdown (read, write)

The wide net: Obsidian, Logseq, Joplin, Roam and Notion all export
Markdown, so one Markdown adapter reaches most of the text-note
market. A `.md` file becomes one flow page; a folder becomes a
vault of pages, one per file, in a deterministic walk (hidden
folders skipped, files sorted).

Reading maps GFM to the block model: YAML frontmatter (scalars,
inline lists and maps, dash lists) becomes page `frontmatter` and
`tags`; `#`-headings become `heading` with the level; paragraphs
become `paragraph`; `-`, `*`, `+` and `1.` lists become `list`
with `ordered`, nesting as nested `list` blocks and `[ ]`/`[x]`
as `checked`; `>` becomes `quote`, and `> [!type]±` a `callout`
with `flavour`, `foldable`, `folded` and its body as children;
fences become `code` (with `language`), Mermaid fences a `raw`
block of format `mermaid`; pipe tables become a `table` with a
header row; `$$…$$` becomes `math`; `---` a `divider`;
`![[file]]` and `![alt](file)` become `embed` with the kind its
extension implies (image, pdf, audio, video, canvas, note); block
comments `%%…%%` become `comment` blocks; footnote definitions are
collected into a `raw` block of format `footnotes`. Inline text is
tokenized into `spans`: bold, italic, strike, highlight, inline
code, links, wikilinks (target and label kept separately), tags,
inline math and footnote references.

Writing is the reverse and is a fixed point: parse, render, parse
again yields the same blocks and frontmatter (tested). Several
pages cannot live in one `.md`, so the first keeps the path and
the rest are written beside it as `name-02.md`, declared as an
approximation; a folder document writes one file per page.

All five block writers (Markdown, HTML, ENEX, JEX and Notion) call
`markdown_adapter.as_flow` before the policy prunes. Elements a text
note can still say become blocks: `text` becomes a `paragraph` (runs
become spans), `note` a `callout`, `frame` a level-3 `heading` from
its label, and `image`/`audio`/`video`/`file` an `embed`, in
top-to-bottom, left-to-right reading order, each declared as a
layout approximation. Vector ink has no visible Markdown
equivalent: freedraw, paths, shapes, lines and arrows are reported
`lost`, page backgrounds too, and a canvas page's geometry is not
fake-rendered as text.

Markdown also appends a `reach-roundtrip` HTML comment containing
the elements, backgrounds, page fields and foreign opaque objects
it had to drop. The reader restores them by id, so a GoodNotes
notebook survives a Markdown round trip even though a Markdown
viewer shows only the text. An app that strips HTML comments removes
the payload; the report says so when the payload is present.

What Markdown cannot carry is honest in the report: plugin query
blocks (Dataview) are read as code and flagged, `.base` files are
not evaluated, HTML blocks ride as `raw` of format `html`, and
Notion-specific computed content (views, formulas, rollups) never
survives a Markdown export at all; the Notion adapter declares
that when it writes.

### jsoncanvas (read, write)

The open infinite-canvas format (spec 1.0, the one behind
Obsidian's `.canvas`). A canvas has nodes and edges, no sheet.
Nodes of type `text` become `note` elements (their Markdown is
tokenized into spans, so a canvas keeps its styling), `file` nodes
become the media element their extension implies (image, audio,
video, pdf), `link` nodes a `text` element whose span carries the
URL, and `group` nodes a `frame` with its label and background
colour. Edges become `arrow` elements that remember the two nodes
they joined (`edgeFrom`, `edgeTo`) plus their label, colour and
head ends, so they return as edges on the way out. Nodes are
painted in array order, which is the spec's z-order.

Writing maps back: notes to `text` nodes, media to `file`, frames
to `group`, a URL text to `link`, and arrows with remembered ends
to edges. Free ink, shapes and straight lines have no JSON Canvas
node; they are reported `lost`, as are page backgrounds (the
format has none). A page's blocks are laid out first as a column
of nodes (see the flow layout below), declared as an approximation.

### html (read, write)

The format behind Evernote, Notion, Apple Notes and Google Keep
exports, and the one every app can print to. A file is one flow
page; a folder of HTML pages is a document. The reader walks the
DOM with the standard library and maps the tags notes use: h1–h6,
p/div, ul/ol with nesting and `<input type="checkbox">` items,
blockquote, `<details>` as a `toggle`, pre/code, tables with
`th` headers, hr, img/audio/video sources as `embed`s, links
(including `.md`/`.html` targets as `wikilink`s), and inline
b/strong, i/em, u, s/del, mark and code as spans. The writer emits
the same semantics from blocks. Scripts, stylesheets and layout are
reported as dropped; one file holds one page.

### enex (read, write)

Evernote's published export (ENEX doctype 3/4): one XML file of
notes, each with an ENML body, tags, timestamps and base64
resources. reach reads every note as a flow page through the HTML
reader, extracts each resource beside the document and rewrites
`en-media` to the file, keeps tags and the created time, and
declares note attributes it has no field for (author, source URL,
geo). Writing builds the export by hand so the body really is
ENML in CDATA, converts each image the note references into a
resource with its MD5 hash, and writes the tags and timestamps
back.

### notion (read, write)

The Notion export, read as what it is: a page tree of Markdown and
one CSV per database, in a folder or the zip Notion hands you. Each
`.md` becomes a flow page through the Markdown reader, with Notion's
dialect understood: `<details>`/`<summary>` becomes a `toggle` block
with its body as children, a blockquote that starts with an emoji is
a `callout` with that `icon`, and `[Title](Title.md)` is a page link,
read as a `wikilink` to that page. A `.csv` beside a page becomes a
`database` block on it, with the property schema inferred from the
rows (title, text, number, date, checkbox, select, multi-select) and
one row per record; a CSV with no page of its own becomes a page
holding only its database.

Writing is the export Notion imports: one Markdown file per page,
toggles as `<details>`, callouts as emoji blockquotes, page links as
`[Title](Title.md)`, each database as a CSV beside its page, and a
zip when the target ends in `.zip`. The report declares the export's
own limits, which are Notion's, not reach's: views, formulas,
rollups, relations and synced blocks are computed server-side and
exist in no export; covers and icons are dropped by it. Those are
named on every run, so nobody mistakes an export for a backup.

### drawio (read, write)

draw.io / diagrams.net: open XML of `mxCell`s, one or more diagrams
per file (a diagram may be inline XML or the URL-encoded raw
deflate + base64 form the app exports; both are read). Vertices
become rectangle, ellipse, diamond or text by their style, with
fill and stroke colours and the label as spans; edges become
arrows that keep their source and target ids, their label, their
head ends and their route points. Writing emits an `mxfile` with
one diagram per page. draw.io styling with no model field (sketch,
shadow, containers) is declared as approximated; geometry and the
two colours are what survive.

### tldraw (read)

A `.tldr` is a JSON snapshot: a `StoreSnapshot` (`store`) or a
`TldrawFile` (`records`), shapes with page-space props. reach reads
`geo` shapes (rectangle, ellipse, diamond; triangles and the other
polygons as closed `path`s with a `polygon` hint), `text`, `note`
(as a sticky `note`), `frame`, `arrow` (bend flattened), `draw`
(first segment; the rest declared), `image` (its data URL asset
extracted beside the note) and `embed`/`bookmark` (as a link text).
Palette colours are mapped to hex. Shape kinds reach has no element
for are named `lost`, one entry with the kinds listed. Writing a
tldraw snapshot is deliberately not offered: it means carrying the
schema version and its migrations, which the format does not keep
stable.

### inkml (read, write)

The W3C ink interchange. `<trace>` elements carry points in the
channels the file declares (x, y, time, pressure); reach reads each
trace as a freehand stroke, with pressure driving per-point widths
when the channel is present, and writes strokes back as traces on
one continuous canvas (InkML has no pages). Annotations and ink
semantics are declared as not carried.

### svg (read, write)

A print target every browser reads: strokes and paths as `<path>`
with round caps, rectangles, ellipses and diamonds as their native
shapes, text as `<text>`, images as `<image>`, frames as dashed
guides, arrow heads as two short lines, and a flow page laid out
first so a text note is readable.

The writer tags each visible element with `data-reach` (the element
as base64 JSON) and puts the fragments it could not draw in
`<metadata id="reach-roundtrip">`. Reading reach's own SVG therefore
restores every element exactly. Foreign SVG is read from visible
geometry: path commands and curves, rect, ellipse, circle, polygon,
polyline, line, text, image, groups and basic transforms. Curves are
flattened, text is measured with reach's own metrics, transforms are
applied as a bounding box, and CSS or unsupported elements are
declared. One SVG is one drawing; further pages and media without an
SVG form are declared.

### docx, odt, rtf (read)

The office documents people keep notes in, read for their text
layer: Word's `Heading N` styles as headings, runs with bold,
italic, underline and strike, numbered paragraphs as a list,
tables as tables, drawings as images extracted beside the document
(Word), ODT's `text:h` outline levels, `text:span` styles, lists
and tables, and RTF's paragraphs, style groups and escapes
(font/colour/style tables and pictures are skipped). A page
layout, columns, headers and footers, footnotes and fields have no
model field; the report names that on every read. Writing office
files is out of scope on purpose: the blocks are simpler than a
page layout, and a file that opens in Word but loses the layout is
not an honest conversion.

### epub (read)

A published book: the zip's container names the OPF package, the
spine lists the XHTML documents, and each is read by the HTML
reader, one page per spine document in reading order; images the
package declares are extracted beside the document. Navigation,
cover and the book's styling are declared as not note content.

### jex (read, write)

Joplin's export: a tar of Markdown notes and their resources. Each
note's header (title, `=====`, then `key: value` metadata) supplies
the title and the timestamps, the body is read as Markdown, and
`:/<id>.<ext>` references are rewritten to the resources, which are
extracted to `<name>-resources/` beside the archive. Writing builds
the tar again: a Joplin header per note (keeping the created time),
the Markdown body, and every referenced file added under
`resources/` with its MD5 name.

### remarkable (read)

reMarkable v6 (`.rm`): one file is one page of length-prefixed
tagged blocks; strokes are line blocks whose points carry x, y,
speed, direction, width and pressure. The reader keeps the stored
width (`point.width / 4` canvas units — the tablet already computed
it, so no width law is applied), keeps the rgba colour when the
stroke carries one and otherwise maps the pen-colour enum to the
public palette, keeps per-point pressures, skips eraser strokes and
CRDT tombstones, reads the SceneInfo paper size (or the content
extent when the page grows), and counts any block kind it does not
read into an `objects` loss. A notebook folder is read through its
`.content` (page order, template, deleted pages) and `.metadata`
(visible name); a template becomes the page's ruling name, its drawn
art is declared lost, as are layers and groups, which are flattened
into paint order.

### saber (read)

Saber's open format: a `.sba` zip holding `main.sbn2`, or a bare
`.sbn2`, one BSON document. Pages (`z`) carry a size, strokes (`s`)
and Quill text (`q`). A stroke names its tool (`ty`), pressure flag
(`pe`), ARGB colour (`c`, translucent for the highlighter), base
size (`s`) and a binary point array (x, y, pressure). The reader
keeps tool families, colours, opacity and per-point pressures, and
places the Quill text at the margin in reading order. Saber's own
pressure-to-width curve is not reimplemented: strokes draw at their
base size, declared as an approximation.

### notability (read)

The classic `.note` archive: a zip of `<Document>/Session.plist`, an
NSKeyedArchiver plist whose `HandwritingObject` holds
`curvespoints` (float32 x, y), `curvesnumpoints`, `curveswidth`,
`curvescolors` (RGBA) and `numcurves`. All strokes go on one
continuous page sized to the ink (Notability scrolls), translucent
colours become opacity, and the per-point fractional-width blob is
declared unread because its stroke mapping is not documented; text,
PDF backgrounds, images and audio are declared not mapped. The
modern `.ntb` export has its own adapter (`ntb`). Supernote's binary
`.note` is refused with its route named (export PDF).

### boox (read)

Onyx Boox Notes: a zip rooted at `<noteId>/` with `note_info`
(protobuf: title, page order, page size), `pageModel` entries,
`point/<pageId>/...points` (all page strokes, each a 16-byte
big-endian record with x, y, tilt, pressure and a cumulative time,
indexed by a trailing table) and `shape/...zip` (nested zips of
protobuf stroke metadata: UUID, ARGB colour, thickness, pen type,
text). The reader follows the document's page order, keeps pressure
and colour, maps the pen families, draws constant pens at their
stored thickness, applies the published fits to fountain and marker
(declared approximated), turns text boxes into text, and names what
it does not map: page templates and background images (not in the
file's reach), charcoal grain, and rich-text formatting. The `.note`
extension is shared with Notability and Supernote, so detection
reads the content: zip plus `note_info` here, zip plus
`Session.plist` for Notability, and Supernote's binary signature
refused with its route.

### pencilkit (read)

Apple PencilKit's serialized canvas (`PKDrawing.dataRepresentation`):
a magic, a version, then one protobuf message holding inks (RGBA
colour plus an ink id) and strokes in z-order, each with a path of
control points. The path declares two channel bitmasks, per-point
and constant, and the values follow in ascending bit order. reach
reads location, size.width and force (pressure), keeps the ink's
colour and per-point widths and pressures, and names the PencilKit
channels it drops (azimuth, altitude, nib aspect) and the partial
erase mask it cannot see: a partially erased stroke reads in full.

### uim (read)

Wacom's Universal Ink Model, from its Apache-2.0 reference and the
public spec: a RIFF `UINK` file whose HEAD names the version and
each following chunk's content type and compression, and whose
`INKD` chunk is one protobuf `InkData` (v3.0 keeps a single `DATA`
chunk with an `InkObject`). Strokes carry spline control points as
plain floats or as zigzag deltas with a per-purpose precision, a
colour and size either inline per point or by index into a property
table, and a brush URI. reach reads strokes, points, colours,
widths, brush families (a brush naming "highlight" is the
highlighter), alpha as opacity, and a 2D transform when present;
it declares what it does not map: the ink tree and views, input
sensor channels, the knowledge graph, and compressed or JSON
chunks (zlib and LZMA are attempted, then reported).

### ntb (read)

The modern Notability export: a stored zip whose `noteBundle` is a
FlatBuffers op log. The reader walks the bundle without a schema
(vtable field offsets, forward uoffsets, length-prefixed strings and
vectors): operation tables name their type, type 15 adds a stroke,
and a stroke table carries its tool, colour, base width and a point
blob of fitted cubic Bézier chains with per-segment width
multipliers, coordinates as f16 or f32. reach flattens each cubic at
four samples per segment, keeps colour, widths and opacity, reads
the title and page size when the document-metadata op is present,
and declares what it does not map: op types with no reader (counted
and named), text, images, PDF backgrounds, audio, and partial-erase
masks. Control points are read as relative to each segment's start,
which the report states as an inference.

### sdocx (read)

Samsung Notes: a zip with one `<uuid>.page` member per page. A page
is a header (size, origin, flags, version) that ends at a declared
offset, then a layer count and framed layers; a layer is a framed
header followed by an object count and framed objects, each with a
32-byte hash. A stroke object is its common object base (skipped by
its frame) and a stroke frame holding a flag block, the event array
(uncompressed, or compressed as 16-bit fixed-point deltas), the tool
type, and flag-gated fields such as the BGRA colour and the pen size.
reach reads page geometry, layers, strokes, colours, pen sizes and
pressures, and applies the public reference's pressure-clamp width,
declared approximated. It names what it does not map: non-stroke
object types (counted and listed), the document's string registry
(so a highlighter is drawn as a pen of its colour and size), and
page templates and backgrounds.

### The conformance kit

`reach-notes conformance <dir>` writes one sample note in every
writable format, converts each back to `.reachnotes`, compares the
canonical documents, and builds a reach project whose topics pair
every source with its conversion
(one numbered topic per adapter, plus a real
GoodNotes notebook as `05-real` when `REACH_CONFORMANCE_GOODNOTES`
points at one). `real/written-back.goodnotes` is the archive reach
wrote back, for the note app to open. The report
(`report.html` / `report.json`) names each verdict: exact,
approximate or lossy, and every declared fidelity entry.

### Formats without an open reader

OneNote (`.one`), Noteful, Nebo/BINK, MS-ISF, Supernote's raster
`.note` container and the older Samsung `.sdoc` are refused with a
teaching message that names the way in: every note app exports PDF,
and the PDF adapter imports it. A vendor adapter is a module of its
own when a format is documented and its objects are worth carrying
exactly. reMarkable, modern Notability and Samsung `.sdocx` now have
readers, so they are not in this list.

## Where a writer cannot follow

Every adapter declares what it can draw, and `src/reach/notes/policy.py`
enforces it before the writer sees the document:

- `draws`: the element types the writer emits.
- `blocks`: whether it has a block model.
- `page_meta`: the page fields it keeps (`frontmatter`, `tags`,
  `cover`, `icon`, `ruling`).
- `backgrounds`: the page background types it can embed (`pdf`,
  `image`), or an empty tuple when it has no page-background concept.

`prune(doc, adapter, report)` returns the document the writer can
actually draw and adds one `lost` entry per dropped element kind,
per dropped block page, per dropped page field and per dropped
background. A writer never
meets an element it cannot draw, so no conversion can turn content
into a blank page without saying so.

Before the filter, two kinds are downcast rather than dropped when
the target can draw a rectangle and text: a sticky **note** becomes
a filled rectangle plus a text box holding its words, and a
**frame** an outlined rectangle plus its label. Both are declared
`approx`, because the note's and frame's own semantics (folding,
clipping, colour) do not travel; the geometry and the words do.
Elements with no ink form at all (audio, video, files) are still
named `lost`.

| adapter | draws | blocks | page metadata | backgrounds |
|---|---|---|---|---|
| reachnotes | every type, verbatim | yes | all | pdf, image |
| goodnotes | freedraw, path, rectangle, ellipse, diamond, line, arrow, text, image | no | none | pdf, image |
| xournal | the same ink vocabulary | no | none | pdf, image |
| excalidraw | the same ink vocabulary | no | none | none |
| pdf | the same ink vocabulary | no | none | pdf, image |
| markdown | none (blocks only) | yes | all | none |
| html | none (blocks only) | yes | all | none |
| enex | none (blocks only) | yes | all | none |
| jex | none (blocks only) | yes | frontmatter, tags | none |
| notion | none (blocks only) | yes | all | none |
| jsoncanvas | note, frame, image, audio, video, file, arrow, text | no | none | none |
| drawio | rectangle, ellipse, diamond, text, arrow, line | no | none | none |
| inkml | freedraw | no | none | none |
| svg | the ink vocabulary plus note and frame | no | none | none |

The block layer is where the flow formats live. `src/reach/notes/flow.py`
lays blocks out top to bottom at the page width and answers with
elements a canvas writer already draws. GoodNotes, Xournal++,
Excalidraw, PDF, draw.io and SVG call it before pruning. JSON Canvas
maps blocks to note nodes. InkML has no text concept, so a block
document converted to InkML reports its blocks lost. That is a
declared limitation, not a silent loss.

Foreign elements are handled in the same place: a writer that has
the concept maps to it, one that has a near concept maps and
declares the approximation, and one without either drops it by
name. The mapping table below is the record of which is which.

### Round-trip metadata

Markdown and SVG are the two writers that keep what they cannot show.
`policy.prune` records every dropped element, background, page field,
block and foreign opaque object on the report; the writer packs those
fragments into a page-scoped base64 JSON payload. Markdown puts it in
an HTML comment, SVG in `<metadata id="reach-roundtrip">`. The reader
decodes the payload and restores the fragments by id, leaving the
visible file authoritative for anything it does carry. The payload is
also how a vendor opaque object crosses a text format.

The limit is the target app: an editor that strips comments or
metadata removes the payload, and a different app's edits to the
visible file are respected rather than overwritten.

## The completeness contract

A universal format is judged by what it never loses. reachnotes
states two rules, and the suite proves them:

1. **Same format never loses anything.** Objects a vendor format
   holds that the model does not draw are kept verbatim on the
   page (`opaque`: the vendor's own bytes) and written back
   verbatim. GoodNotes text, images and connectors, Xournal++
   images and unknown elements, Excalidraw unknown elements all
   survive a same-format round trip; the test suite checks the
   bytes, not just the counts.
2. **Across formats, every concept the target can express is
   carried; the rest is declared.** A target cannot hold what it
   has no concept of (Xournal++ has one colour per stroke,
   Excalidraw has no polygon fill, a PDF is paths). The fidelity
   report names each such downgrade; the matrix fails on an
   undeclared loss.

Arrow heads are drawn as two short strokes in the
stroke-only formats (GoodNotes, Xournal++), and a pdf-page
background is redrawn as vector elements on PDF export so foreign
viewers see the paper; the canonical page still rides in the
comment, so reach's own round trip stays exact. A closed path
with a `shape` hint (a GoodNotes rectangle or ellipse) is written
as the target's native shape where one exists (Excalidraw, PDF),
not as an outline; the stroke-only formats draw its outline. Rich
text (per-run weight, slant, underline and colour) is kept where
the target has it: GoodNotes writes native runs, reachnotes keeps
them, and PDF, Xournal++ and Excalidraw write the flattened text in
one style and say so. A foreign PDF's every page is read, not only
the first.

Images and typed text are model elements now. `image` carries
its file, position, size and opacity; the viewer draws it on the
page, the crawler copies the file beside the note and rewrites
the reference, and files referenced by a note are attachments,
never pages of their own. GoodNotes images are attachments with
a placement matrix (exact both ways); PDF images are XObjects
(embedded on write, extracted from a `Do` on read); Xournal++
images are the format's own `<image>`; Excalidraw images ride in
its `files` map. GoodNotes typed text is read from its Cocoa RTF
text boxes through a run parser (style stack, font and colour
tables, list controls and text, escapes) and written back as a
native kind-8 box, so weight, slant, underline, strike, colour,
size, font, list structure and alignment survive a same-format
round trip. The original list tables ride along so the app's own
numbering still has its definitions; a box that references a list
defined in another box borrows that definition, and a numbered run
without its own marker takes the next number in reading order for
its list id, so numbering continues across separate boxes. "Start typing" paragraphs use the same
parser, keep their runs, list kind and `flow` metadata (index,
indent, pitch, marker), and are written back as native kind-12
paragraphs with that metadata; only their on-screen flow layout is
reach's own, which the reader declares.

Remaining limits: object ids are not preserved across formats
(geometry, widths and colours are), though a same-format
round trip keeps the ids the format itself carries; a target's own
limits remain
(Xournal++ has one colour per stroke and no shapes or arrows;
Excalidraw has no polygon fill and no page backgrounds; PDF stores
paths, not objects); GoodNotes pencil grain is flattened to ink; a flowing
paragraph is laid out on screen by reach's own simple rules, not
the app's exact wrap, though its native kind-12 object and styling
are written back.

## The mapping matrix

`reach-notes matrix <dir>` checks every element against every
adapter: one document holds each element kind (constant and
per-point widths, filled path, the three shapes, line, arrow,
plain, rich and unicode text, opacity, a one-point stroke) and three
pages (plain, a pdf background, an image background). It writes
the document through each adapter, reads it back, and looks for
each feature by kind and geometry. A feature is exact,
approximate (with a declared difference), declared absent, or a
failure — an element missing with no fidelity entry. The matrix
is also run as a test, so an adapter cannot regress into dropping
something quietly.

Foreign fixtures test reading against the formats themselves, not
against our writers: a Xournal++ file with a highlighter, an
eraser (skipped) and a fill, an Excalidraw scene with a
three-point arrow, opacity and a two-line text, and a PDF with
text, a line and an embedded image. The PDF reader unflattens the
page's content stream into strokes, shapes and text; a foreign
PDF's embedded images are extracted as image elements and every
page of its tree is read. A committed, hand-built GoodNotes archive
(`tests/fixtures/foreign-lists.goodnotes`, built by the script beside
it, not by the writer) holds three text boxes sharing one numbered
list with centered, left and right alignment and only the first
box's list definition; reading it proves kind-8 list and alignment
fidelity against a file reach did not write.

## The proof protocol

The suite in `tests/test_notes_format.py` enforces the mapping:

- seeded random documents run through every writer and must lose
  nothing silently; a second conversion is a fixed point;
- every ordered pair of formats carries a note A -> B -> A and
  declares whatever either step could not carry;
- the schema, the specification table and the model name the same
  element vocabulary;
- every claimed loss must appear in the report and the test names
  the capability, so a silent drop fails the suite;
- unknown formats are refused with a teaching message;
- `docs/notes-adapters.md` must mention every registered adapter,
  so the rulebook cannot drift from the code.
