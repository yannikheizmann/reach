# PencilKit acceptance harness

`pkaccept` loads a `.pkdrawing` with Apple's own PencilKit framework and
prints what Apple reconstructs: stroke count, ink family and colour, and
every point's location, size, opacity, force, azimuth, altitude and time.

That is the owner-framework check reach cannot get from the public format
notes. It is how the encoder regression was found: the first version of
the writer produced bytes that `PKDrawing(data:)` rejected as malformed
because the per-point and constant channel masks did not cover all eleven
channels.

## Build

```
swiftc -O main.swift -o pkaccept
```

Needs Xcode and the macOS SDK.

## Run

```
./pkaccept path/to/drawing.pkdrawing
```

`LOAD_OK strokes=N` means Apple accepted the archive. The printed points
can be compared with the values reach wrote. `LOAD_ERROR` means Apple
rejected it.

The Python suite (`tests/test_pencilkit.py`) asserts the structural
invariants unconditionally and, when a compiled `pkaccept` is present at
`/tmp/pkaccept/pkaccept`, also asserts that Apple loads the file with the
expected azimuth and altitude.
