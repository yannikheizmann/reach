# Notes interchange handoff

Status as of 2026-12-13, branch `notes`.

## What works, and what remains unverified

The goal is a universal note interchange: read and render source content,
preserve editability where the target supports it, and report every downgrade.
For same-format export, test that the rebuilt file preserves the original note
in its own app. Keeping the original bytes in `.reachnotes` makes recovery
possible, but does not prove that a rebuilt export is lossless.

The format, schema, adapters and test harness are in place. Start with
[the specification](reachnotes-spec.md), [JSON Schema](reachnotes.schema.json),
[adapter rulebook](notes-adapters.md), and [conversion guide](notes-conversion-guide.md).
The five writers are `.reachnotes`, GoodNotes, Xournal++, Excalidraw and PDF.
Raster images have a read-only adapter. Other note apps and formats are not
covered by a universal import/export guarantee.

### GoodNotes: confirmed on the iPad

The owner used a private five-page lecture notebook as the source. The native
app first rejected reach's rebuilt export with **missing document id**.
Adding a document creation event and member indexes got the file imported,
but the notebook was greyed out. Adding the page-content and attachment
registration events produced an export the owner could open. Its rectangles
had outlines but no fill. Adding each fill's native bounds and geometry
resolved that in this notebook; the owner confirmed the revised copy works.

The source contains strokes, rectangle shapes and PDF paper. It is not an
acceptance fixture for rich text, lists, images, connectors or other objects.
Starring, editing, saving, and reopening the revised notebook were not
confirmed. The GoodNotes version for the reported check was not recorded.

The revised archive had a fresh document UUID, five pages, 4,102 ink objects,
paper on all five pages, and four fill records. The independent `goodparse`
parser rendered the isolated filled shapes from the source and export to
PDF; Poppler rasterized both at 36 dpi. The comparison found **0 differing
pixels out of 1,254,580** across five pages. That is a fill-only comparison,
not a full-page or GoodNotes-rendered pixel comparison. The independent
parser accepted earlier files that GoodNotes could not open or render
correctly.

### GoodNotes: local coverage and known gaps

- The codec exercises strokes and pressure, shapes and fills, paper, images,
  some connectors, kind-8 RTF boxes, kind-12 flowing text, and kind-21 styled
  runs. A hand-built archive under `tests/fixtures/` checks multiple
  text-box list items and alignment. It was not made by the GoodNotes app.
- Unsupported variants of some recognized record kinds are preserved as
  opaque records. `read_page()` in `src/reach/notes/goodnotes/archive.py`
  has no catch-all for unknown live object kinds; those can disappear without
  an object-level report. Also audit early exits on recognized kinds, orphan
  fills and attachment references. Raw passthrough needs its dependencies,
  object order and links preserved, not just the object's bytes.
- The full Python suite passed **181 tests** after the fill fix. The codec
  matrix passed for all five writers in this work, and its GoodNotes structure
  check passed. Neither result certifies the app's rendering or editability.

## Transfer the checkout

Check out the `notes` branch at the commit containing this handoff.
It includes the document ID, archive registration, fill geometry,
regression tests, and matrix reporting changes. The private lecture and
generated archives are not repository fixtures. Use the owner's original
on the new machine or author a new test notebook.

## Verification on the new machine

1. Use a supported GoodNotes installation and record its version and platform.
   Inventory every object, mode and export-relevant setting available in that
   version. Create synthetic GoodNotes-authored fixtures, with isolated examples
   and at least one mixed notebook. Use no private notebooks as committed
   fixtures.
2. For each fixture, export the native `.goodnotes` and a visual baseline
   from GoodNotes. Import to reach, export a rebuilt `.goodnotes`, then import
   it as a new notebook in GoodNotes. Check it opens, all pages render, and
   each supported object can be selected, edited, saved and reopened. Export
   an after-image or PDF from the same app and rasterize both with identical
   page size, scale, renderer and colour settings. Compare full pages and
   regions around each object; keep the diffs and document any tolerances.
3. Log the app version, source and export hashes, feature, rendering result,
   edit/save result and fidelity report. Keep app results separate from
   structural and codec checks. A visible screenshot alone is not proof the
   object remains editable.
4. Fix unmodeled or silently skipped content exposed by that inventory. For
   every new target adapter, apply the same native-fixture and destination-app
   checks before calling it reliable. Keep unsupported formats and features
   explicit until those checks pass.

From the `reach` checkout:

```bash
uv run python -m unittest discover -s tests
uv run reach-notes matrix /tmp/opencode/reach-matrix
uv run reach-notes conformance /tmp/opencode/reach-conformance
```
