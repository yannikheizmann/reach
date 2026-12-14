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

## Supported formats

GoodNotes is the only external note format. PDF and image files can be
assets inside a document; they are not standalone conversion targets.

## Adapters

### reachnotes (read, write)

`.reachnotes` is the canonical JSON document. It retains the full canvas
and block vocabulary, source metadata, and objects that cannot be drawn
by the viewer. See the [specification](reachnotes-spec.md).

### goodnotes (read, write)

The exporter uses these representations for added reachnotes elements.
The same writer encodes additions to supported native archives:

| reachnotes content | GoodNotes representation |
|---|---|
| `freedraw` | Native ink; pen, highlighter and pencil have rendered in the app. Added marker, brush and fountain strokes use ordinary ink, and changing widths use editable constant-width segments. The sidecar retains the original pen and widths. Imported native pressure records remain intact on the additive path. |
| `line`, open `path` | Native ink following the path. |
| Closed `path`, `rectangle`, `ellipse`, `diamond` | Native outline and, when filled, a linked fill object. Diamonds use polygon corners. |
| `arrow` | Native connector for straight and elbow routes; longer routes add ink legs before the final connector. |
| `text` | RTF text box with available formatting from `runs` or `spans`. Editable text was confirmed on an added sticky note. |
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
constant widths or composed segments for variable widths, shapes as `f9`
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
