# GoodNotes app acceptance


An unmodified native schema-25 notebook now returns its original archive
byte-for-byte when saved from `.reachnotes`. The `Test5` native export
was verified through the CLI with `cmp` and SHA-256. Changes to the
canonical document or to available extracted assets prevent exact
source reuse. Additions on otherwise unchanged pages instead preserve
the source records and attachments. Other edits still rebuild records
and report that not every native object can be kept verbatim.

`reach-gn-additive-render-check-v2.goodnotes` starts from native `Test5`
and adds two ink examples, a sticky-note composition, a PNG, and a
labelled audio card to its cover. GoodNotes imported all three pages.
Its stored cover contains eleven stroke records, two fills, the image,
and both text labels. The audio label was normalized by the app into
a kind-21 text object. A user screenshot shows both ink examples, the
sticky note and its text, the PNG, and the labelled audio card on the
original blue cover. The user selected and edited the sticky-note text
in GoodNotes. This verifies the additive workflow for those
representations. The audio card is not playable media, and the
variable-width example is made of editable segments rather than one
native pressure stroke. This check does not establish support for every
GoodNotes archive version or for changes to existing pages and objects
beyond the supported additive edits.

Test file: a one-page notebook with a stroke and a text box, written by
reach. Owner: GoodNotes 7.2.0.

First import raised:

```
[Folders][ImportService] importFile: ...
[Router] Import Document
[FileManager][unzip single file] error: cannotFindItemInZip
```

A native app-exported document in the same account showed the members
the importer expects and our writer omitted:

- `search/<pageId>` for a page with a search index. In the native sample
  this is a protobuf with the page entity ID and recognition metadata.
  The five-byte length-prefixed record observed elsewhere in the same
  archive was for the PDF attachment, not a page;
- `index.search.pb` as records of `(1: page id, 2: "search/<pageId>")`;
- `thumbnail.jpg`, a real JPEG.

The writer now emits all three, and the `cannotFindItemInZip` error is
gone. Import then reached the app and produced a real document: the
projection database has the document, a page with our canvas size and a
template. The page was still not editable, because the template pointed
at a paper attachment the archive did not contain.

A native page always has a paper attachment, including a plain page. The
writer now synthesizes a one-page blank PDF at the canvas size for every
page that has no background, references it from the layer event (paper id,
page number, paper flag), and writes the native layer, page and notebook
envelope with CRDT clocks. With that file the user could import the
document and draw on the page.

GoodNotes retained the stroke record but displayed blank paper in the
earlier reach imports. The native control rendered in the same app.
Matching protobuf field numbers and finding the stroke in the store did
not establish that GoodNotes could decode its geometry.

A native one-page Mac export terminates its LZ4 streams with `bv4$`.
Apple's `compression_decode_buffer` returned zero bytes for the stroke
in the failed `reach-gn-order` import. Adding just `bv4$` made it decode
all 126 geometry bytes. The writer now terminates the stream and obeys
the LZ4 block-end constraints. Reach still reads its older unterminated
streams. The user opened `reach-gn-lz4-verified.goodnotes` in GoodNotes
and confirmed that the stroke was visible. This verifies rendering for
the one-page, one-stroke fixture. Mixed content and multi-page rendering
have not passed app acceptance. The first mixed-content import after
the LZ4 fix appeared blank. The writer has since been corrected to emit
one field each for the marker tool and stroke geometry, and to use the
observed pencil layout for pencil strokes. The separated component
probe checks a control stroke, PDF paper, highlighter, marker, pencil,
variable-width ink, fill, two text encodings, and image attachments on
separate pages. Reach reads the intended objects on all ten pages and
Apple's decoder accepts every ink frame. GoodNotes crashed while
scrolling that probe. The crash log points to the page containing the
generated kind-21 rich-text object. The writer now uses styled RTF
text boxes instead and retains the original rich runs and paragraph
metadata in the sidecar. A two-page probe keeps ink and shape on the
first page and PDF paper, plain and styled RTF boxes, and an image on
the second. A screenshot from the first two-page probe confirms a pen,
highlighter, pencil, and filled rectangle. Its marker, variable-width
stroke, and PDF paper were absent, and the user reported that the second
page was empty. The follow-up probe adds an outline to pressure strokes,
removes the built-in template ID from pages with their own PDF, and adds
a plain pen control to page two. Screenshots confirmed that both PDFs
render, but the PDF layer was enlarged relative to the ink. Two native
exports corroborate the ratio of 11 canvas units per 6 PDF points. The
writer now applies that ratio to the canvas size and overlays on PDF
pages. The aligned probe renders both PDF backgrounds at the expected
scale and aligns the visible pen, highlighter, pencil and rectangle.
Marker and variable-width strokes did not appear. On page two the
editable text, image and control stroke were not visible in the capture.
The app did store the four page objects and their version references.
Swapping the page position keys left the image-and-text page blank
and the ink-and-shape page visible. The failure followed the content.
The `ex2` and `ex4` native samples from `Kaih1825/parser-for-goodnotes`
show image fields the writer omitted: a centre-based rectangle, the
attachment UUID in the object body, and a copy of the header version.
The writer now emits those fields. A follow-up probe puts an image
and a text box on separate pages, each with a control stroke. Screenshots
confirmed that the PNG and its control stroke render together. The
text-only page still showed neither editable text nor its control stroke.
The native `Test5`–`Test7` archives from `franzthiemann/goodparse` put
the textbox RTF in field 6 and put inner bounds in field 3. Generated
boxes now use those fields and echo their header version. In-app
rendering of the repaired text record is pending.

The record audit used 19 public native samples from the two sources
above. In all 120 examined flat-triplet pressure strokes, array 4's
command counts sum to the length of array 5, array 8 has six floats
per occurrence of command 2, array 6 has two floats per segment, and
array 9 has five floats per array-10 flag. `[0, 2, 3, 2, 3]` occurred
in 3,124 of 3,890 segments. These are observed relationships, not a
complete specification of the geometry or dynamics. The reconstructed
writer is marked approximate until its output renders in GoodNotes.

All 22 native flowing paragraphs in `Test_13` echo the header version
in body field 15 and set header field 10 to 1. Generated paragraphs
now match those two fields; app rendering is unverified.
