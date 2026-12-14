# Converting notes between apps

`reach-notes` reads a note file into a `.reachnotes` document and
writes it back in any format reach supports. Every conversion
answers with a report: what it carried exactly, what it
approximated, and what it could not carry. Nothing disappears
without being named.

## Quick start

```bash
# what is in this file?
reach-notes "Lecture 3.goodnotes"
reach-notes "Lecture 3.goodnotes" --json

# convert it, keeping everything reach can read
reach-notes "Lecture 3.goodnotes" "Lecture 3.reachnotes"

# write it back in another app's format
reach-notes "Lecture 3.reachnotes" "Lecture 3.xopp"

# a chain works like any other conversion
reach-notes "Lecture 3.goodnotes" "Lecture 3.pdf"

# the text-note side
reach-notes "My vault" my-vault.reachnotes      # a folder of .md
reach-notes "Notion Export.zip" notion.reachnotes
reach-notes notion.reachnotes "Notion Export"   # a folder or .zip
```

The target's extension chooses the writer. `--to` and `--from`
force one when the extension is ambiguous. `--adapters` lists what
is available on this machine: twenty-one core adapters today, all 21
read and write. They cover ink archives (GoodNotes, Xournal++,
Xournal, Excalidraw), canvases (JSON Canvas, PDF, SVG), text notes
(Markdown, Evernote, Notion, Obsidian) and e-ink or tablet formats
(Notability, Samsung, reMarkable, Boox, PencilKit).

Every core adapter is a target. OneNote reads text, lists, tables,
images, files and ink, and writes an object-space section plus a
sidecar; app acceptance is not claimed. The image writer emits PNG;
the element matrix in `notes-coverage.md` states which object reaches
which writer: every element kind now reaches every core writer in
some form, with text and images carried as blocks or embeds by the
text writers. Every conversion report names what it could not show,
and the round-trip payload or sidecar keeps it for reach. The
extended adapters are archived on `notes-extended`; see
`notes-extended-coverage.md`.

## The fidelity contract

1. **Same-format export aims to preserve the source's content and
   editability.** Adapters keep supported opaque objects for re-export.
   The original source bytes and a newly written export are separate
   artifacts.
2. **Cross-format export reports approximations and losses.** A
   target cannot express what it has no concept of:
   Xournal++ has one colour per stroke and no shapes, Excalidraw
   has no page backgrounds, a PDF holds paths rather than objects.
   The report names each such downgrade, and the conformance suite
   fails on an undeclared loss. Markdown and SVG additionally keep
   the dropped fragments in a round-trip payload, so reach can
   restore them on the way back even though the visible target does
   not show them.
3. **Every import remembers its source.** The adapter, the source
   name, its SHA-256, its size, and the original bytes (base64)
   ride in the document. A conversion is never one-way.

An exporter is verified for a destination app only after a named
app version imports the file, opens every page, renders the sample,
and can edit and save the supported objects. Record that result
separately from the codec matrix. GoodNotes exports are experimental:
iPad testing confirmed that the revised export opens and shows
strokes and filled rectangles in one notebook. Broader rendering
and editability in GoodNotes still need confirmation. See the
[interchange handoff](notes-interchange-handoff.md) for the evidence
and remaining checks.

## What each format carries

| format | read | write | notes |
|---|---|---|---|
| `.reachnotes` | yes | yes | the document itself; exact |
| `.goodnotes` | yes | yes | strokes, shapes with fills, typed text, images, arrows, paper, ids |
| `.pdf` | yes | yes | every page; images and text; reach's own PDFs round-trip exactly |
| `.xopp` / `.xoj` | yes | yes | strokes, text, images; no shapes or arrows of its own |
| `.excalidraw` | yes | yes | shapes, arrows, text, images, opacity; one canvas |
| `.md` / `.markdown` | yes | yes | the whole block layer, spans, frontmatter; a folder is a vault; ink and shapes ride in a round-trip comment for reach |
| `.canvas` | yes | yes | JSON Canvas: text, file, link and group nodes, edges |
| Notion export folder / `.zip` | yes | yes | Markdown + CSV: pages, blocks, toggles, callouts, databases, page links |
| `.enex` | yes | yes | Evernote: notes, tags, timestamps, resources extracted and re-embedded |
| `.svg` | yes | yes | a print target: paths, shapes, text, images, arrow heads; reach's own SVG round-trips exactly through embedded metadata, foreign SVG reads approximately |
| `.rm` | yes | yes | reMarkable v6: every page, strokes, root text, stored widths/pressure/colours, templates as ruling; layer labels are a named Meta limit |
| Notability classic `.note` | yes | yes | zip + Session.plist: flow text, text boxes, images, sticky notes, audio, PDF paper, ink; fractional-width blob is Meta |
| Onyx Boox `.note` | yes | yes | zip + note_info: layers, templates, cover/background/PDF/media resources, text and ink; charcoal/grain is Meta |
| `.ntb` | yes | yes | modern Notability: text, images, sticky notes, audio, PDF paper, shapes and Bézier strokes; text-box positions/erase masks are Meta |
| `.sdocx` | yes | yes | Samsung Notes: pages, layers, strokes, colours, pen sizes; partial visible form asks for the sidecar |
| `.pkdrawing` | yes | yes | PencilKit: inks, strokes, per-point widths, pressure, azimuth and altitude; nib aspect/erase masks are Meta |
| images (`.png`, `.jpg`, `.webp`) | yes | yes (`.png`) | read as a one-page note; written as a raster page with the document in a PNG text chunk |
| `.one` | yes | yes | OneNote section: formatting runs, links, note tags, lists, tables, images, files and ink; history separated; writer emits object-space subset plus sidecar |
| `.noteful`, `.nebo` | yes | yes | Noteful ink/images/shapes/tapes/PDF paper and Nebo BINK ink/text/shape labels; unread records are Meta and same-format source re-emits exactly |
| `.sdoc` | refused | no | the older Samsung format has no reader; export to PDF first (`.sdocx` is read) |
| Supernote `.note` | yes | yes | SN_FILE_VER container: PNG layers with the document payload; RATTA_RLE decoded; TOTALPATH/recognition are Meta with source preservation |

What crosses families:

- **A text note becomes a canvas note.** Blocks are laid out top to
  bottom at the page width (`src/reach/notes/flow.py`) and written
  as real text elements, so a Markdown note reached through
  GoodNotes, Xournal++, Excalidraw, PDF or JSON Canvas still reads.
  Wrapping and font metrics are reach's own, declared as an
  approximation.
- **A canvas note becomes text in Markdown, ENEX and Notion.** Text
  boxes become paragraphs, sticky notes callouts, frames headings,
  images and media embeds, in reading order. Vector ink has no
  visible text equivalent. Markdown keeps it in a round-trip comment
  for reach; ENEX and Notion report it lost, never silently dropped.
- **Notion is an export.** Views, formulas, rollups, relations and
  synced blocks are computed by Notion and exist in no export;
  covers and icons are dropped by it. Every Notion conversion says
  so on the report.

GoodNotes pencil grain is flattened to ink, a bodyless GoodNotes
line is written as its stroke (connectors always carry the app's
arrowhead), and an imported flowing paragraph is laid out by
reach's own simple rules. Xournal++ flattens shapes, lines and
arrows to its stroke model and writes text in one style. Excalidraw
flattens a closed path and text runs. Those are declared in the
report, not hidden.

## Round-trip metadata

Markdown and SVG carry a page-scoped payload of exactly the elements,
backgrounds, page fields and opaque vendor objects the visible format
cannot show. Markdown appends an HTML comment
(`<!-- reach-roundtrip: ... -->`) that Obsidian and other Markdown
tools ignore. SVG writes the same payload in
`<metadata id="reach-roundtrip">` and tags each visible element with
`data-reach` so its exact type and channels survive. On read, reach
restores the fragments by id; visible content stays authoritative.

Every other core writer gets a sidecar: when it cannot embed the
payload, `reach-notes` writes `<output>.reachmeta.json` beside the
file. The sidecar records the dropped fragments and a SHA-256 of the
output. On read, it is restored only when the output still matches;
an edited or replaced file is left alone and the stale payload is
reported. This is how a GoodNotes notebook can go to Xournal++ and
back with a foreign opaque object, or how a PDF can keep the page
metadata it cannot print.

The sidecar is not self-contained; keep it with the output. The
embedded payload is best effort because an app can strip HTML
comments or SVG metadata. Use `.reachnotes` when the archive itself
must be self-contained.

## Verifying a conversion

```bash
# the element x format matrix, with foreign fixtures
reach-notes matrix reach-matrix
#   reach-matrix/report.html and report.json

# one note written in every format, converted back, compared
reach-notes conformance reach-conformance
#   reach-conformance/report.html and report.json
```

`matrix` writes every canvas element kind through every writer and
marks each cell `exact`, `approximate` or `declared`. A text writer
that turns a text element into a paragraph block is marked
`declared`, because the element kind did not survive as an element;
the words are checked by the chain tests. `SILENT` means an
element vanished and the report did not mention it; that is a
failure, not a warning. The matrix also reads files each format
produced on its own (a PDF with text and an image, an Excalidraw
scene with a multi-segment arrow, a Xournal++ page with a
highlighter and an eraser stroke), so reading is tested against
the formats, not only against reach's writers.

`conformance` builds one note in every writable format, converts
it back, and publishes a reach project whose topics pair each
source with its conversion. Open a topic's notes shelf to compare
the two pages side by side.

## Writing an adapter

The normative contract is
[the specification](reachnotes-spec.md#7-adapter-interface); the
mapping rulebook is [notes-adapters.md](notes-adapters.md). A new
adapter registers a name, extensions, capabilities and `read` /
`write`, then adds:

- a row in the element matrix (`src/reach/notes/matrix.py`),
- a fidelity test for every loss it claims,
- a same-format round trip where the format allows one,
- its section in the rulebook,
- its `draws`, `blocks`, `page_meta` and `backgrounds` declarations,
  which `policy.prune` enforces before the writer runs,
- a chain test in `tests/test_chains.py` when it crosses families.

The machine-readable document shape is
[reachnotes.schema.json](reachnotes.schema.json). The test suite
checks that the schema, the specification and the model name the
same element vocabulary.

## Privacy

Everything runs locally. Beside its output, a conversion writes
referenced images or paper PDFs, and, when the target cannot embed a
round-trip payload, `<output>.reachmeta.json`. The document names the
siblings so a folder stays self-contained. The source bytes in the
document are there so the original can always be recovered; remove
the `source` field before sharing a document if the original should
not travel with it.
