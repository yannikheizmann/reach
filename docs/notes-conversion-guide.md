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
```

The target's extension chooses the writer. `--to` and `--from`
force one when the extension is ambiguous. `--adapters` lists what
is available on this machine.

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
   fails on an undeclared loss.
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
| images (`.png`, `.jpg`, `.webp`) | yes | no | becomes a one-page note |
| `.ntb`, `.one`, `.rm`, `.sdoc` | refused | no | proprietary and undocumented; export to PDF first |

GoodNotes pencil grain is flattened to ink, and an imported
flowing paragraph is laid out by reach's own simple rules. Those
are declared in the report, not hidden.

## Verifying a conversion

```bash
# the element x format matrix, with foreign fixtures
reach-notes matrix reach-matrix
#   reach-matrix/report.html and report.json

# one note written in every format, converted back, compared
reach-notes conformance reach-conformance
#   reach-conformance/report.html and report.json
```

`matrix` writes every element kind through every writer and marks
each cell `exact`, `approximate` or `declared`. `SILENT` means an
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
- its section in the rulebook.

The machine-readable document shape is
[reachnotes.schema.json](reachnotes.schema.json). The test suite
checks that the schema, the specification and the model name the
same element vocabulary.

## Privacy

Everything runs locally. The only file a conversion writes beside
its output is a referenced image or paper PDF, and the document
names those siblings so a folder stays self-contained. The source
bytes in the document are there so the original can always be
recovered; remove the `source` field before sharing a document if
the original should not travel with it.
