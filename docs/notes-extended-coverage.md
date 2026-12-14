# Extended note-format coverage (archived)

Status: archived 2026-12-14.

The core `notes` branch now carries only the formats that matter for
page-based and text notes. The broader adapter set was preserved on
the `notes-extended` branch before it was removed:

- branch: `notes-extended`
- commit: `c36d547`
- command: `git checkout notes-extended`

That branch is the complete earlier state: the adapters, their
fixtures, their tests and the long rulebook sections.

## What was archived

| adapter | format | capabilities at archive |
|---|---|---|
| `docx`, `odt`, `rtf` | Word, OpenDocument, Rich Text | read |
| `epub` | EPUB books | read |
| `html` | HTML files and folders | read, write |
| `jex` | Joplin JEX archive | read, write |
| `drawio` | draw.io / diagrams.net XML | read, write |
| `tldraw` | tldraw JSON snapshot | read |
| `inkml` | W3C InkML | read, write |
| `uim` | Wacom Universal Ink Model | read |
| `saber` | Saber `.sbn2` / `.sba` | read |

The archived tests live beside them: `test_office.py`,
`test_epub_jex.py`, `test_html_enex.py` (HTML half), `test_uim.py`,
`test_saber_notability.py` (Saber half), `test_canvas_formats.py`
(draw.io and tldraw) and `test_inkml_svg.py` (InkML half). Their
fixtures and generators were under `tests/fixtures/` in the HTML,
JEX, EPUB, office, UIM and Saber folders.

## What stayed on the core branch

The ENEX adapter still needs an HTML parser because Evernote bodies
are ENML. `src/reach/notes/html_adapter.py` remains as an internal
helper with `html_to_blocks` and `render_blocks_html`; it is not a
registered adapter and has no HTML reader or writer entry in the
command line.

## Restoring an adapter

Check out the module and its tests from the archive branch, then add
the import back to `src/reach/notes/__init__.py`:

```bash
git checkout notes-extended -- src/reach/notes/drawio_adapter.py
git checkout notes-extended -- tests/test_canvas_formats.py
```

The module's `register(...)` call adds it to the registry. Update the
coverage, landscape, conversion guide and rulebook at the same time,
and decide whether it belongs to the core set or to a separate
"extended" command.

## Why it was removed

The extended formats are useful, but they are not notes pages in the
sense this project is now judged on. Keeping them in the default
adapter list made the coverage matrix and the "supports every notes
format" claim look larger than the real handwritten-note set. The
archive keeps the work without carrying that ambiguity.
