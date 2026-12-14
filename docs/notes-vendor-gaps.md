# Remaining vendor-reader gaps

Status: inventory, branch `notes`.

This is the working list behind the new goal: every vendor object named
below must become a canonical element and return to its format, or be
proven impossible and kept as exact metadata with a named declaration.
It records the encoding, the public reference or sample, the planned
mapping, and what can be tested.

## Evidence available

| format | missing objects | reference | sample / fixture |
|---|---|---|---|
| classic Notability `.note` | text, PDF paper, images, audio, fractional widths | `lh/notability-to-pdf` MIT docs (`docs/NOTABILITY_FORMAT.md`, `docs/TEXT_RENDERING.md`, `docs/NATIVE_PAGES.md`); inkterop Notability notes | committed ink-only `tests/fixtures/notability/archive.note`; local 13 MB app sample with text/media used for development, not committed |
| Notability `.ntb` | text, images, PDF paper, audio, erase masks, unknown ops | inkterop Notability notes (FlatBuffers op log); `nokcha0/Notability-notes-converter` implementation (license not yet confirmed) | committed synthetic ink-only `.ntb`; local 9 MB app sample used for development, not committed |
| reMarkable v6 | text/blocks, layers/groups, extra pages, unread block kinds | inkterop reMarkable notes; `rmscene` (MIT) | committed generated `.rm` notebook; can author pages with the writer |
| Boox `.note` | templates, background images, rich text, extra media/resources | inkterop Boox notes; `nrontsis/boox-note-optimizer` (MIT) | committed generated Boox archive; public MIT corpus cited by inkterop |
| PencilKit `.pkdrawing` | tilt (azimuth/altitude), nib channels, partial erase, extra pages | inkterop PencilKit notes; Apple PencilKit public format descriptions | committed generated `.pkdrawing`; can author multi-stroke/multi-page fixtures |
| Supernote `.note` | `TOTALPATH` vectors, recognition text | inkterop Supernote notes; `supernotelib` (MIT) | committed synthetic PNG/RATTA_RLE fixture; need a vector/recognition sample |
| OneNote `.one` | formatting runs, tags, links, note tags, revision separation | MS-ONESTORE, MS-ONE, MS-ISF; vendored pyOneNote (Apache 2.0); onenote.rs/inkterop notes | committed app-authored `sample.one`, `section2.one` and authored ink fixture; need richer app sample for tags/links/revisions |
| Noteful `.noteful` | text boxes, PDF paper, stickers/other element kinds | vendored `openninoor/noteful-mcp` MIT code and `docs/FORMAT.md` | committed authored ink/image fixture; need a real text/sticker sample or an authored record fixture |
| Nebo `.nebo` | typed BDOM text, recognition beyond text labels, math/diagram semantics | inkterop Nebo notes; inkterop MIT reader; `onenote.rs` samples for format habits | committed CC0 sample with recognized text and highlighter; need a typed-text/math sample or authored BDOM fixture |

## Mapping choices to implement

The exact object tables go into `notes-core-mapping.md` as each mapping
lands. The initial choices are:

- **Text**: a text box or flow-text run becomes canonical `text` with
  `runs`/`spans` and `flow` metadata where the source is reflowable.
  A plain source becomes a paragraph block when it has no geometry.
- **Paper**: a PDF page becomes a page `background` (`type: "pdf"`,
  file, page); images used as paper become `type: "image"`.
- **Images**: a placed image becomes canonical `image` with its file,
  position, size, rotation and opacity. The file is extracted beside
  the note.
- **Audio**: a recording becomes canonical `audio` with its file,
  duration and page position where the source has one.
- **Tilt and pressure**: force becomes `pressures`; altitude and
  azimuth become `tilts`; channels with no canonical slot remain on
  the element's `vendor`/`opaque` metadata.
- **Erase masks**: a partially erased stroke becomes its visible runs
  (`freedraw` segments), with the mask kept in `opaque` for a same-format
  write-back.
- **Layers and groups**: canonical `layer`/`group` names or ids; paint
  order stays in z-order.
- **Revision history**: separate current objects from historical ones;
  history is not rendered as page content.
- **Tags, links and note tags**: canonical `tags`, span links and
  comment/callout blocks; a source object with no equivalent becomes
  `opaque`.
- **Math and diagrams**: canonical `math`/`raw`/shape elements when
  the semantics are documented; otherwise a named declaration and an
  exact metadata copy.
- **Unknown vendor objects**: never silently dropped. A reader either
  maps the object, records it in `opaque` (same-format write-back), or
  names it in the fidelity report; the source bytes stay in `source`.

## Test strategy

- One authored fixture per new object kind, or an app-authored sample
  where the encoding is not safe to synthesize.
- A reader test for the object and a writer round trip proving the
  canonical element returns.
- Mixed documents combining text, paper, image, audio, ink and an
  opaque object.
- The all-pairs, matrix, conformance and fuzz gates run after each
  format lands.

## Closure status

The inventory above is now implemented for the object kinds that have a
truthful canonical target. The remaining entries are explicit Meta
limits: the source bytes, opaque records or the full sidecar preserve
them, and the report names them. No owner-app acceptance is claimed.

| format | mapped now | Meta limits |
|---|---|---|
| classic Notability | flow text, text boxes, images, CanvasMediaObject sticky notes, Recordings audio, PDF paper, ink, style/force/altitude blobs | fractional-width blob has no per-stroke index in the sample; raw blob kept in `opaque` and re-emitted |
| Notability `.ntb` | text ops, text boxes as flow text, image ops, sticky-note media, audio assets, PDF assets, line/polygon/ellipse shapes, ink | positioned text boxes lose their box in the visible bundle (sidecar keeps them); erase masks and op types 3/20 are named limits |
| reMarkable v6 | root text, every `.content` page, SceneInfo, lines, known block types | named layer/group hierarchy has no sample; unknown block kinds are counted and source-preserved |
| Boox | pageModel layer names, template JSON ruling, cover/background images, PDF paper, audio/video/file resources, text, strokes | charcoal grain is device texture; rich-text HTML is flattened to plain text |
| PencilKit | strokes, widths, pressure, azimuth and altitude, ink colours | nib aspect and partial-erase masks have no sample/spec; extra pages ride in the sidecar |
| Supernote | PNG payload layers and RATTA_RLE raster pages | `TOTALPATH` vectors and recognition text are opaque even in the public supernotelib work |
| OneNote | text formatting runs, hyperlinks, note tags, tables, images, files, ink, page titles; revision history excluded | multiple formatting objects collapse to the first style in the visible text (sidecar keeps every run); app acceptance of the writer is not claimed |
| Noteful | images, shapes, tapes, PDF paper, ink, ruling; opaque container/element records | text-box and sticker record layouts have no public sample/field map; unknown element records are opaque |
| Nebo | BINK strokes, recognized DIAGRAM text and shape labels, page extent | typed BDOM text, recognition beyond labels and math semantics have no public field model; page.bdom/index.bdom are opaque and same-format input re-emits the original bytes |

Same-format input for all nine formats now re-emits the original bytes
exactly when the document still carries its source. That is the
metadata guarantee for every remaining unread vendor object.

## Owner-app acceptance

Format conformance and owner-app acceptance are separate claims. The
first is tested here; the second needs the real application. The current
results are in `notes-app-acceptance.md`: PencilKit is accepted by
Apple's framework after an encoder fix, GoodNotes had a concrete missing
archive member that is now written, and OneNote for Mac does not open a
local `.one` section at all.
