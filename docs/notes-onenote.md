# OneNote `.one` port plan

Status: text, table, image, page and ink reader implemented; the
object-space writer and sidecar are implemented. The section store
is read through the vendored pyOneNote parser. App acceptance is the
remaining verification step.

## What the format is

A `.one` section is an MS-ONESTORE revision store. The published
specifications are:

- [MS-ONESTORE] OneNote Revision Store File Format, `.one` and
  `.onetoc2`
- [MS-ONE] OneNote file format, the higher-level section/page/content
  model
- [MS-ISF] Ink Serialized Format, the ink layer inside OneNote

The store has a file header with GUIDs, a transaction log as an
embedded CAB, an object space of typed objects, a revision store
with object IDs and references, and a section/page/content graph.
Text, images, tables, embedded files and ink are separate object
types. The writer must also produce the revision IDs, CRC fields and
transaction state that OneNote expects.

## Vendored reader

`src/reach/notes/_pyonenote/` is a copy of DissectMalware/pyOneNote
(Apache License 2.0). The only change is the import path: the modules
use relative imports inside the vendored package. The license text is
in `src/reach/notes/_pyonenote/LICENSE`. The reader extracts pages,
rich text, headings, lists, tables, images, embedded files and ink; it
does not write. The ink reader lives in
`src/reach/notes/_onenote_ink.py`. Page content is expanded through
the page node's object graph, so objects in a separate page space are
still attached to the right page.

## References with usable licenses

- **OfficeIMO.OneNote** (MIT): a C# reader and writer for desktop
  `.one`, FSSHTTP packages and `.onetoc2`. The writer is the closest
  complete reference; the relevant code is under
  `Sources/OfficeIMO.OneNote/Internal/Writing` and
  `Internal/OneStore`.
- **pyOneNote** (Apache 2.0): a Python reader for MS-ONESTORE. It
  gives the object-space and section parser shape; it does not write.
- **onenote.rs** (MIT): a Rust reader for the same format.
- **onenote-exporter** (MIT): an app-sample-driven parser with real
  `.one` files under `tests/test_data/Example-NoteBook-1`; useful as
  an app-authored reader corpus, with attribution, not as a
  synthetic fixture.

The repository has no runtime dependencies today. A reader can either
port the pyOneNote object-space walk or add it as an optional
dependency; the writer needs a port of the OfficeIMO graph serializer.

## Reader milestones

1. **Header and detection.** The 16-byte file-type GUID, file GUID,
   format GUID, version fields and the transaction-log pointer.
2. **Transaction log and object space.** The embedded CAB, object
   space manifest, object IDs and the revision store's reference
   tables.
3. **Section/page graph.** Section properties, page series, page
   metadata and the content object list. Page nodes group content by
   page GUID; revision history is not yet separated.
4. **Content.** Text runs and formatting, lists, tables, images,
   embedded files. Text with paragraph styles, lists, tables and
   images are read; tags and links are still declared.
5. **Ink.** The ink object graph: `InkContainer`, `InkDataNode`,
   `InkStrokeNode`, `StrokePropertiesNode`, the multibyte delta path,
   dimensions, scaling, offsets, colour, width, pressure and
   transparency. Done; `tests/fixtures/onenote/ink.one` is a
   synthetic authored section.
6. **Report.** Every object kind that is not mapped is counted and
   named; the original bytes stay in `source`.

## Writer milestones

1. **A minimal section store.** One section, one object space and
   property sets. `src/reach/notes/_onenote_store.py` writes the
   object-space subset and the ink fixture reads back through it; the
   full revision-manifest and transaction-log shape is still to add.
2. **Text and lists.** Paragraphs, runs, bullets, numbering and basic
   styles.
3. **Images and tables.** File-data objects and table structures.
4. **Ink.** Page, `InkContainer`, `InkDataNode`, `InkStrokeNode` and
   `StrokePropertiesNode` objects with the multibyte delta path.
5. **Payload.** A custom object or a companion sidecar for content the
   visible section cannot carry, so a reach round trip restores every
   component.
6. **App acceptance.** Open the rebuilt section in OneNote, edit and
   save, and record the version and result separately from the codec
   test.

Until step 6 passes, the writer is a structural round trip, not a
verified OneNote export. The docs must say that. Steps 1, 4 and 5
are implemented; steps 2 and 3 are visible for text and strokes but
not yet for every block and media object, which the sidecar covers.

## Test plan

- Reader: the MIT `onenote-exporter` sample section, read page titles,
  text, images and table cells; compare with the exporter's Markdown.
- Ink reader: `tests/fixtures/onenote/ink.one`, authored by
  `tests/fixtures/make_onenote_ink.py`, checks the object graph, path
  codec and geometry against hand-computed points.
- Writer: our synthetic minimal section, read back by our reader and
  by an independent parser if one is available.
- Round trip: `.one` -> `.reachnotes` -> `.one` with the payload, then
  compare all canonical components.
- App: a named OneNote version opens the rebuilt section, edits it,
  saves it and reopens it; record the result in the handoff.

## What remains

The reader is done for text, lists, tables, images, embedded files and
ink. The writer emits the object-space subset and a sidecar. The
remaining work is the full revision-manifest and transaction-log
shape that the OneNote application expects, plus the app acceptance
loop. The other core formats are done.
