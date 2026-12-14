# OneNote reader fixture

`sample.one` is an app-authored OneNote section, not a file reach
wrote. It comes from the MIT-licensed `strick-j/onenote-exporter`
test corpus:

https://github.com/strick-j/onenote-exporter/tree/main/tests/test_data/Example-NoteBook-1

The original file is `Example-Section-1 (On 2-25-26 - 2).one`. It is
used only to test the reader against real MS-ONESTORE structures:
section GUID, object space, property sets and rich-text nodes. See
the local `LICENSE` for the MIT terms.

`section2.one` is the same corpus's `Example-Section-2 (On 2-27-26).one`.
It adds a 4x4 table and two images to exercise table extraction and
image extraction. The same MIT license applies.
