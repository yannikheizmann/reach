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

### image (read, write)

A photograph becomes a one-page note whose background is the
image, sized at its pixel dimensions (approximately 96 dpi; the
viewer scales the sheet). The image file stays beside the
document, referenced by name.

Writing rasterizes the visible strokes and shapes into a PNG at the
page's pixel size (capped at 4000 px on the long edge) and embeds the
full canonical document in a `tEXt` chunk named `reach-roundtrip`.
Reading that PNG restores the document exactly, including text,
media and page metadata the pixels do not show. A non-PNG target is
refused with a teaching message.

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

The exporter uses these representations for added reachnotes elements.
The same writer encodes additions to supported native archives:

| reachnotes content | GoodNotes representation |
|---|---|
| `freedraw` | Native ink; pen, highlighter and pencil have rendered in the app. Added marker, brush and fountain strokes use ordinary ink, and changing widths use editable constant-width segments. The sidecar retains the original pen and widths. Imported native pressure records remain intact on the additive path. |
| `line`, open `path` | Native ink following the path. |
| Closed `path`, `rectangle`, `ellipse`, `diamond` | Native outline and, when filled, a linked fill object. Diamonds use polygon corners. |
| `arrow` | Native connector for straight and elbow routes; longer routes add ink legs before the final connector. |
| `text` | RTF text box with available formatting from `runs` or `spans`. Native text editability of generated boxes is not yet verified. |
| `image` | PNG, JPEG or PDF placed attachment with matching object version. This has rendered in the app for a PNG. A missing or unsupported file produces a labelled box, not a blank spot. |
| `note` | Filled outline plus a text box. |
| `frame` | Outlined rectangle and, if named, a text box for its label. |
| `audio`, `video`, `file` | Outlined card and a text box with the media kind and filename. The card is visible content, not a playable or embedded media object. |
| Flow blocks | Layout into canvas ink, text and image elements where applicable, followed by the same object mapping. |
| PDF or image paper | Embedded PDF template; image paper is first wrapped in a PDF. |

The sidecar keeps exact canonical objects for declared downcasts. It does
not supply the visible content in GoodNotes. Media references still need
their external files. Hidden states, grouping, and exact vendor-specific
ink and text behavior are not established by these mappings.

With a native schema-25 source archive retained in `.reachnotes`, adding
elements or blocks to existing pages can preserve every old record and
attachment. The exporter adds records to the selected pages and extends
the attachment journal and index when needed. It uses this path only
when the original canonical page prefixes and available assets match
the import. Removing or changing old content, changing the page list,
or losing source metadata takes the ordinary rebuild path.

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
connectors, plain and styled text as native RTF text boxes,
images as attachments with their placement matrix, and
the paper PDF embedded as page paper. Every page gets a paper: a page
with no canonical background receives a synthesized blank PDF at the
canvas size, because a template with no attachment leaves the app page
non-editable.
Exports include a fresh document UUID in the notebook creation event,
the schema version, events and indexes for page and attachment members,
a per-page `search/<pageId>` record, `index.search.pb`, a
`thumbnail.jpg`, the native layer/page/notebook envelope with CRDT
clocks, `bv41` ink frames, and the kind-105/104 content-bundle events
a native page carries. The first import
attempt failed on a missing member; the current result is recorded in
`notes-app-acceptance.md`.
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

The block writers (Markdown, ENEX and Notion) call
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

### enex (read, write)

Evernote's published export (ENEX doctype 3/4): one XML file of
notes, each with an ENML body, tags, timestamps and base64
resources. reach reads every note as a flow page through the HTML
helper, extracts each resource beside the document and rewrites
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

### remarkable (read, write)

reMarkable v6 (`.rm`): one file is one page of length-prefixed
tagged blocks; strokes are line blocks whose points carry x, y,
speed, direction, width and pressure. The reader keeps the stored
width (`point.width / 4` canvas units — the tablet already computed
it, so no width law is applied), keeps the rgba colour when the
stroke carries one and otherwise maps the pen-colour enum to the
public palette, keeps per-point pressures, skips eraser strokes and
CRDT tombstones, reads the SceneInfo paper size (or the content
extent when the page grows), maps root-text blocks to text, and
counts any block kind it does not read by type. A notebook folder is
read through its `.content` (page order, template, deleted pages) and
`.metadata` (visible name); a template becomes the page's ruling
name. Named layer/group labels have no sample; the reader preserves
the source bytes and declares the flattening.

Writing produces a v6 notebook folder: a `.content` page order with
the ruling template, `.metadata`, and one `<uuid>.rm` page per
canonical page. A stroke is a line block with per-point width and
pressure, rgba colour, pen family and stored widths; shapes become
their outlines, arrow heads two short curves. A single `.rm` path
holds one page and asks for the sidecar for exact channels, shape
types, media and extra pages. Root text is written as a native
root-text block; same-format `.rm` input re-emits the original
bytes.

### notability (read, write)

The classic `.note` archive: a zip of `<Document>/Session.plist`, an
NSKeyedArchiver plist whose `HandwritingObject` holds
`curvespoints` (float32 x, y), `curvesnumpoints`, `curveswidth`,
`curvescolors` (RGBA) and `numcurves`. All strokes go on one
continuous page sized to the ink (Notability scrolls), translucent
colours become opacity. Flow text and text boxes become paragraph or
text elements, ImageMediaObject and CanvasMediaObject become images or
sticky notes, PDF files become page paper, and Recordings files become
audio. The fractional-width blob has no per-stroke index in the
sample; its raw bytes and the force/altitude/azimuth/style blobs are
kept in `opaque` and re-emitted. The modern `.ntb` export has its own
adapter (`ntb`). Supernote's binary `.note` is refused with its route
named (export PDF).

Writing builds the same archive: a title folder, a binary
`Session.plist` with one curve per stroke (shapes as their outlines,
an arrow head as two short curves), richText for flow text, media
objects for text boxes/sticky notes/images, PDF paper and Recordings
audio, plus `metadata.plist`. Exact per-point channels and extra pages
ask for the sidecar; same-format input re-emits the original bytes.

### boox (read, write)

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
it maps pageModel layer names, template JSON as ruling, resource
cover/background images, PDF paper, audio/video/file resources and
text. Charcoal grain is device texture and rich-text HTML is
flattened, both declared. The `.note`
extension is shared with Notability and Supernote, so detection
reads the content: zip plus `note_info` here, zip plus
`Session.plist` for Notability, and Supernote's binary signature
refused with its route.

Writing builds the same archive at the root: `note/pb/note_info`
with title, page order and page size, pageModel and template members,
resource cover/background/paper/media files, one big-endian `#points`
blob per page, and a nested shape zip with UUID, colour, thickness,
pen type and text. Shapes become outline strokes and arrow heads two
short curves. Exact widths, runs, shape types and extra metadata ask
for the sidecar; same-format input re-emits the original bytes.

### pencilkit (read, write)

Apple PencilKit's serialized canvas (`PKDrawing.dataRepresentation`):
a magic, a version, then one protobuf message holding inks (RGBA
colour plus an ink id) and strokes in z-order, each with a path of
control points. The path declares two channel bitmasks, per-point
and constant, and the values follow in ascending bit order. reach
reads location, size.width and force (pressure), keeps the ink's
colour and per-point widths and pressures, maps azimuth and altitude to `azimuths`
and `tilts`, and names the nib aspect and partial-erase mask it cannot
see: a partially erased stroke reads in full.

Writing builds a drawing with one ink per colour and opacity, then
one stroke per element whose path carries location, force, azimuth
and altitude per point plus a constant width. Every one of the eleven
channels is assigned exactly once, either per point or in the constant
block, with native defaults for the ones reach has no value for. Stroke
and drawing CRDT envelopes, replica and clock fields, and the render
bounds message are written too; Apple's own `PKDrawing` rejects the
archive without them. Shapes become outline strokes and arrow heads
two short curves. Exact per-point widths, shape types, text, images
and extra pages ask for the sidecar; same-format input re-emits the
original bytes. `tests/tools/pkaccept` loads the result with Apple's
framework; see `notes-app-acceptance.md`.

### ntb (read, write)

The modern Notability export: a stored zip whose `noteBundle` is a
FlatBuffers op log. The reader walks the bundle without a schema
(vtable field offsets, forward uoffsets, length-prefixed strings and
vectors): operation tables name their type, type 15 adds a stroke,
and a stroke table carries its tool, colour, base width and a point
blob of fitted cubic Bézier chains with per-segment width
multipliers, coordinates as f16 or f32. reach flattens each cubic at
four samples per segment, keeps colour, widths and opacity, reads
the title and page size when the document-metadata op is present,
and maps text ops, text boxes as flow text, image ops, sticky-note
media, audio and PDF assets, and line/polygon/ellipse shape ops.
Unknown op types (3 and 20 in the sample) are counted and named;
partial-erase masks and positioned text-box geometry are declared,
with the source/sidecar preserving them. Control points are read as
relative to each segment's start, which the report states as an
inference.

Writing builds the same op log with reach's FlatBuffers builder:
document paper, text ops, image/sticky media ops, audio/PDF assets,
type-15 stroke ops and shape ops. Per-point channels, positioned text
boxes and extra pages ask for the sidecar; same-format input re-emits
the original bytes.

### sdocx (read, write)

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

Writing builds the same page tree: one `<page>.page` member per
canonical page, a framed layer, and one stroke object per element.
Shapes become their outlines, arrow heads two short curves, colours
BGRA, and the pen size is chosen so the reference's pressure clamp
shows the canonical width. Exact widths, shape types, text, images,
page metadata and backgrounds ask for the sidecar; a reach round trip
restores them exactly.

### supernote (read, write)

A Supernote notebook starts with `note` and a `SN_FILE_VER_...`
signature. Blocks are `[uint32 length][payload]`; the payload is
`<KEY:VALUE>` metadata or a binary bitmap. The footer is found from
the trailing `tail` and a final uint32 offset; it indexes the header,
pages and styles. A page points at a layer; a layer names its
protocol and bitmap. reach reads PNG layers exactly when they carry
the reach payload, treats a plain PNG layer as a page image, and
decodes RATTA_RLE bitmaps into a page image (short and extended runs,
the palette, and X2 grayscale). `TOTALPATH` vectors and recognition
text have no public decoder or sample; the source bytes are preserved
and the report names them.

Writing emits a latest-signature container with one page-sized PNG
layer per page, the page and layer metadata that point at it, and the
full document in each PNG payload. A reach round trip restores
everything; the visible layer is the rendered page. Device acceptance
of a rebuilt notebook is not yet verified.

### onenote (read, write)

A `.one` section is an MS-ONESTORE revision store. reach uses the
vendored pyOneNote parser (Apache 2.0, `src/reach/notes/_pyonenote/`)
to walk the object space and read property sets. Each page node is
expanded through its object graph, so content that lives in another
object space still belongs to the page. Page metadata or the title
object names each page, rich-text nodes become paragraph or heading
blocks from their paragraph style, list outline elements become list
blocks, table nodes become table blocks, and image and embedded-file
nodes become embed blocks with their payloads extracted beside the
note.

The ink hierarchy is read too. `InkContainer` offsets (half-inch
increments) and `InkScalingX/Y` place `InkStrokeNode` paths in page
points; `StrokeProperties` supplies the X/Y/pressure dimension GUIDs,
colour, width, pen tip, raster operation and transparency. The path
codec is the ISF multibyte encoding with first-order deltas, stored
dimension-major. A stroke becomes a `freedraw` element with pressure
samples where the file carries them. Nested containers recurse with
their parent offsets, and a path that cannot be read is counted and
declared. Rich-text formatting objects become spans with bold, italic,
underline, strike, size, colour, font and hyperlink; note-tag
containers become page tags. Revision-history objects are excluded
from current page content. Detection is the section file-type GUID.

The writer re-emits the original `.one` bytes when the document still
carries its OneNote source, so a same-format round trip is exact.
From another format it writes a reach object-space section: one page
node per canonical page, a title metadata object, rich-text objects
with formatting-run style objects and hyperlinks, note-tag objects,
and the InkContainer/InkDataNode/InkStrokeNode graph for freedraw and
shaped strokes, with pressure, colour, width, opacity, pen tip and
raster operation. The full canonical document rides in
the sidecar, because the visible section cannot carry every block,
media object, page field or foreign opaque object. The writer targets
the public object-space subset; opening it in the OneNote application
is not claimed until an app-accepted round trip is recorded.

### nebo (read, write)

A `.nebo` file is a zip with `rel.json`, `meta.json` and a folder per
page holding `ink.bink`, `page.bdom`, `meta.json` and `style.css`.
`ink.bink` is MyScript's BINK v5 codec: X/Y first differences in
`i16` at 500 units per millimetre, one force byte per point, and a
tag table naming brushes, `.STYLE` CSS and recognition spans. reach
maps BINK strokes to `freedraw`: millimetres to points, force to
pressure, the brush tag to width and `.STYLE` to colour, opacity and
highlighter state, and recognized DIAGRAM text/shape labels to text
and shape elements. Page extent is millimetres. `page.bdom` and
`index.bdom` and recognition/math data without a public field model
are kept as opaque members; same-format input re-emits the original
bytes.

Writing emits BINK v5 with X/Y/F/T channels, a style tag per stroke
and DIAGRAM tags for text and shapes. `page.bdom` and `index.bdom`
are minimal reach-authored shells, not app-accepted documents. Other
text, images, blocks, page metadata and foreign objects ride in the
sidecar.
Format facts are adapted from the MIT-licensed inkterop Nebo reader;
the fixture is CC0.

### noteful (read, write)

A `.noteful` file starts with `AABBCCDE`, stores TLV records and raw
files, and ends with a footer object index. The document record
points at pages; each page points at a layer whose ink stream is
`f1 01` strokes and `f1 02` colour changes. reach maps strokes to
`freedraw` (page units to points, RGBA and opacity, width,
highlighter style), splits partial eraser masks into visible runs,
maps paper templates to page ruling, image/shape/tape element records
to images/shapes/rectangles, and PDF page records to a PDF background.
Unknown element records, text boxes and stickers without a public
field map are kept opaque; same-format input re-emits the original
bytes.

Writing emits a paper or PDF-page notebook with one layer per page,
the same ink stream, image elements, PDF paper and opaque objects.
Text boxes, stickers, arbitrary page fields and foreign objects ride
in the sidecar. The container, TLV
and ink codecs are vendored from the MIT-licensed
`openninoor/noteful-mcp` project (`src/reach/notes/_noteful/`,
license beside it); its `FORMAT.md` documents the format checked
against the app. App acceptance is not claimed.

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

MS-ISF and the older Samsung `.sdoc` are refused with a teaching
message that names the way in: every note app exports PDF, and the PDF
adapter imports it. A vendor adapter is a module of its own when a
format is documented and its objects are worth carrying exactly.
reMarkable, modern Notability, Samsung `.sdocx`, OneNote, Nebo and
Noteful now have readers and writers; OneNote, Nebo and Noteful use
the object-space or ink subset plus a sidecar.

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

Before the filter, shapes the target has no native object for are
downcast rather than dropped. A sticky **note** becomes a filled
rectangle plus a text box holding its words; a **frame** becomes an
outlined rectangle plus its label; an **image** becomes a rectangle
plus a filename label when the target cannot place images; and
**audio**, **video** and **file** become a rectangle plus a label.
The original object is recorded for the sidecar, so the exact element
survives a reach round trip. Each downcast is declared `approx`.

If the target draws freedraw but has no text object, text becomes
glyph strokes from the shared 5x7 font. Blocks are laid out as text
elements before that step, so a heading or paragraph in an ink-only
writer is visible as glyph strokes rather than dropped. That is a
visible choice, not a silent loss: the sidecar still restores the
original block. Text writers (Markdown, ENEX, Notion) render leftover
ink and shapes to a PNG and add it as an image block. The image and
Supernote writers rasterize text, images, notes, frames and labelled
media boxes.

| adapter | draws | blocks | page metadata | backgrounds |
|---|---|---|---|---|
| reachnotes | every type, verbatim | yes | all | pdf, image |
| image | freedraw, path, rectangle, ellipse, diamond, line, arrow as pixels | no | none | image |
| supernote | freedraw, path, rectangle, ellipse, diamond, line, arrow as a PNG layer | no | none | none |
| goodnotes | freedraw, path, rectangle, ellipse, diamond, line, arrow, text, image | no | none | pdf, image |
| xournal | the same ink vocabulary | no | none | pdf, image |
| excalidraw | the same ink vocabulary | no | none | none |
| pdf | the same ink vocabulary | no | none | pdf, image |
| markdown | none (blocks only) | yes | all | none |
| enex | none (blocks only) | yes | all | none |
| notion | none (blocks only) | yes | all | none |
| jsoncanvas | note, frame, image, audio, video, file, arrow, text | no | none | none |
| notability | freedraw, path, rectangle, ellipse, diamond, line, arrow as curves | no | none | none |
| ntb | freedraw, path, rectangle, ellipse, diamond, line, arrow as curves | no | none | none |
| sdocx | freedraw, path, rectangle, ellipse, diamond, line, arrow as strokes | no | none | none |
| remarkable | freedraw, path, rectangle, ellipse, diamond, line, arrow as v6 lines | no | none | none |
| boox | freedraw, path, rectangle, ellipse, diamond, line, arrow as point blobs; text | no | none | none |
| pencilkit | freedraw, path, rectangle, ellipse, diamond, line, arrow as strokes | no | none | none |
| onenote | freedraw and text; rectangles, ellipses and diamonds as ink outlines | yes | title | none |
| nebo | freedraw, path, line, arrow and shapes as BINK strokes | yes | none | none |
| noteful | freedraw, path, line, arrow and shapes as Noteful ink | yes | ruling | none |
| svg | the ink vocabulary plus note and frame | no | none | none |

The block layer is where the flow formats live. `src/reach/notes/flow.py`
lays blocks out top to bottom at the page width and answers with
elements a canvas writer already draws. GoodNotes, Xournal++,
Excalidraw, PDF and SVG call it before pruning. JSON Canvas maps
blocks to note nodes.

Foreign elements are handled in the same place: a writer that has
the concept maps to it, one that has a near concept maps and
declares the approximation, and one without either drops it by
name. The mapping table below is the record of which is which.

### Round-trip metadata

`policy.prune` records every dropped element, background, page field,
block and foreign opaque object on the report. Markdown and SVG pack
those fragments into a page-scoped base64 JSON payload: Markdown in an
HTML comment, SVG in `<metadata id="reach-roundtrip">`. The reader
decodes the payload and restores the fragments by id, leaving the
visible file authoritative for anything it does carry.

Every other core writer gets a sidecar, `<output>.reachmeta.json`,
written by `registry.save`. It holds the same fragments plus a
SHA-256 of the output and is restored only while the output matches.
That is how a foreign opaque object crosses Xournal++ or a PDF keeps
page metadata it cannot print.

The limits: an editor that strips comments or metadata removes the
embedded payload; a sidecar must travel with its output; and a
changed visible file is respected rather than overwritten.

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
  declares whatever either step could not carry; `tests/test_all_pairs.py`
  runs all 21 x 21 writer pairs with text, an image, notes and frames,
  every block kind, audio/video/files, page metadata, a background and
  an opaque object; `tests/test_fuzz_flow.py` randomises the block,
  media and metadata mix through every writer;
- the schema, the specification table and the model name the same
  element vocabulary;
- every claimed loss must appear in the report and the test names
  the capability, so a silent drop fails the suite;
- unknown formats are refused with a teaching message;
- `docs/notes-adapters.md` must mention every registered adapter,
  so the rulebook cannot drift from the code.
