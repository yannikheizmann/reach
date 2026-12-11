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
| typed text | `text` + `text`, `fontSize`, position | real text, not paths |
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
(Helvetica, an approximation of the app's face), and image
backgrounds are embedded (jpeg passthrough, png decoded to rgb).
A pdf-page background cannot be embedded without a page merger, so
it is drawn in neither and reported lost for foreign viewers.

Every page also carries its canonical page document, zlib
compressed, as a private comment (`reach-page-z <base64>`).
Viewers ignore comments;
reach restores the document from them, so our own PDF round trip
is exact — verified by the test suite over random documents.

In: a PDF carrying reach's comments restores its exact pages. A
foreign PDF opens as one page whose background is the PDF; its
objects are not representable (a PDF holds paths, not strokes),
which the report states, and text found in content streams is
extracted approximately. This is the honest limit of unflattening,
and the reason a `.goodnotes` import is exact where a PDF is not.

### goodnotes (planned)

The source archive is a ZIP of protobuf record streams with
Apple-LZ4 stroke blobs; pages carry size, paper and, for imported
documents, a PDF page. The import will map pages, strokes (points,
per-point widths, colours, pressure), filled shapes (`path` plus
interior alpha), text and paper onto this model, keeping the
original archive in the lossless bucket. Export will write the
archive back. Decoding is reach's own (the reusable parsers found
are GPL, or depend on numpy and PyMuPDF), verified against this
document's mapping and against the reference converters.

## The proof protocol

The suite in `tests/test_notes_format.py` enforces the mapping:

- seeded random documents run through every adapter pair and come
  back canonical (native exact; pdf exact by its comments);
- every claimed loss must appear in the report and the test names
  the capability, so a silent drop fails the suite;
- unknown formats are refused with a teaching message;
- `docs/notes-adapters.md` must mention every registered adapter,
  so the rulebook cannot drift from the code.
