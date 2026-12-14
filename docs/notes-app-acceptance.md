# Owner-app acceptance

Status: first pass on macOS 26.2 (arm64) on 2026-12-14. This file records
what the real owner application or framework did with reach output, as
opposed to what the public format notes say it should do.

The distinction matters. A format note describes the syntax of the data.
It does not describe every invariant an app enforces when it reopens a
file. The PencilKit result below is an example: the bytes matched the
documented channel table, and Apple still rejected the archive.

## Summary

| format | owner | result |
|---|---|---|
| PencilKit | Apple `PKDrawing` framework | **accepted** after fixing the encoder; geometry and channels exact |
| GoodNotes | GoodNotes 7.2.0 (Mac) | missing archive members found and fixed; import still did not surface a document in this environment |
| OneNote | Microsoft OneNote 16.115.3 (Mac) | app does not open a local `.one` section; it opened cloud notebooks and ignored the file |
| Notability, Nebo, reMarkable | no app installed | not tested; App Store sign-in required for Notability and MyScript Notes |
| Boox, Supernote, Noteful | no Mac app | not testable on this platform |

## PencilKit

Harness: `tests/tools/pkaccept/`. It loads a drawing with Apple's own
framework and prints what Apple reconstructs.

First attempt: `PKDrawing(data:)` returned
`NSCocoaErrorDomain Code=3 "Apple Drawing Format data is malformed."`
A second case loaded with `strokes=0`.

Cause, from a native Apple-generated fixture:

- the per-point and constant channel masks must satisfy
  `per | const == 0x7FF` and `per & const == 0`. The writer assigned only
  location, force, width and opacity, leaving seven channels unassigned.
- the stroke message needs its CRDT fields (5.2, 5.3), the drawing needs
  the replica table, clock triples, clock summary and drawing UUID
  (fields 2, 3, 7, 8), and the ink message needs its version field and
  trailing double (4.3, 4.8).
- the render bounds field is a protobuf message with four fixed32
  fields, not four raw floats.

The writer now writes all eleven channels, every one of them either
per-point or constant, with native defaults (aspect 1000, azimuth 0,
altitude perpendicular, opacity 1.0, secondary width equal to width).

After the fix, Apple loads all five test drawings (pen ramp, pencil with
azimuth and altitude, translucent marker, shapes, two inks) and
reconstructs them point for point:

```
pencil-tilt  ink=com.apple.ink.pencil color=#c0392b
  (10,10|f=0.1000|az=0.0000|alt=1.2000)
  (60,30|f=0.4000|az=0.3000|alt=0.9000)
  (110,20|f=0.7000|az=-0.5000|alt=0.5000)
```

`tests/test_pencilkit.py` asserts the structure unconditionally and,
when a compiled harness is present, also asserts that Apple loads the
file.

## GoodNotes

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

- `search/<pageId>` per page, a length-prefixed record with field 2 = 1
  and field 3 empty;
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

Content still did not appear. The app's own processed notes kept our
stroke record, but the stroke body was in reach's old `bv4-` raw frame.
The writer now emits the native `bv41` compressed frame, the version-2
`tpl` layout, and the kind-105 and kind-104 content events. The app
stores the objects with the same descriptor, item and `tpl` geometry as
a native export.

The remaining failure is not in the archive. Importing the app's **own
native GoodNotes export** into the same app also produces empty pages,
with the same log line for each page:

```
[GraphRender] Sending pending page 815F4AD0-... graphIds []
[GraphRender] Sending pending page C50E2A25-... graphIds []
```

Every page of the native export gets an empty render graph, exactly as
reach's pages do, and every imported page keeps `needs_index = 1` with
`indexed_version = 0`. So this GoodNotes 7.2.0 install on macOS 26.2
does not build a render graph for imported ink at all. The writer work
above is structure-identical to the native export and to the app's own
stored objects; the empty pages are an app-side limit in this
environment, not a reach format defect.

Repeating the check on a clean install, another machine, or after a
reboot is the way to separate the two. Do not claim GoodNotes ink
rendering until a native export also renders on that setup.

Two environment notes for whoever repeats this:

- GoodNotes is stateful about its library. Do not force-kill it or run a
  second instance with `open -n`; it will refuse the library afterwards
  until a clean relaunch.
- The library UI is a canvas with no accessibility text, so the only
  observable signals are the app log and whether a document actually
  persists. Screen recording permission was not granted, so screenshots
  were not available.

## OneNote

`Microsoft OneNote.app` declares no document type for `.one`, only the
`onenote` and `onenote-cmd` URL schemes. Opening a reach-written section
with `open -a "Microsoft OneNote"` launched the app, which opened its
two cloud notebooks and ignored the file. Nothing in its diagnostics log
mentioned the path.

So OneNote for Mac cannot be used to accept a local `.one` section.
Acceptance needs desktop OneNote on Windows, or uploading the section to
a notebook and opening it through the service.

## Formats with no owner on this machine

| format | reason |
|---|---|
| Notability classic and `.ntb` | Mac app is App Store only and needs an Apple ID purchase/sign-in |
| Nebo | MyScript Notes is App Store only |
| reMarkable | the desktop app is a viewer for cloud/device content, not a document editor |
| Boox, Supernote, Noteful | no macOS app |

For these, the fidelity report and the format notes remain the evidence,
and the docs must not imply owner acceptance.
