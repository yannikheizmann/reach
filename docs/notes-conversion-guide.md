# GoodNotes conversion guide

GoodNotes is reach's only external notebook format. `.reachnotes` is the
internal JSON design language for pages, canvas elements and flow blocks.

```sh
reach-notes Lecture.goodnotes Lecture.reachnotes
reach-notes Lecture.reachnotes Edited.goodnotes
```

Keep the extracted image and PDF assets beside the `.reachnotes` document
and the output, or copy them to the output directory. Add elements to the
page's `elements` array and blocks to its `blocks` array. See the
[specification](reachnotes-spec.md) for coordinates, styles, and required
fields. Import `Edited.goodnotes` in GoodNotes to check the result.

For supported schema-25 notebooks with their source retained, additions
to existing pages preserve the original GoodNotes records and assets. An
unchanged document re-exports the original bytes. Edits to old objects or
the page list take the rebuild path and can change vendor-specific content.

The [mapping rules](notes-adapters.md) describe each element's native or
composed representation. For example, a sticky note uses a filled shape
and an editable text box; an audio, video, or file element uses a labelled
card. The sidecar preserves exact reachnotes data where required, but
GoodNotes displays the objects in the notebook itself. Media cards don't
play media. See [app acceptance](notes-app-acceptance.md) for what has been
verified and the remaining limits.

`reach-notes --adapters` lists the supported formats. `reach-notes matrix DIR`
checks element coverage and archive links. `reach-notes conformance DIR`
creates a comparison notebook and reads the GoodNotes output without its
sidecar. Neither command runs GoodNotes itself.
