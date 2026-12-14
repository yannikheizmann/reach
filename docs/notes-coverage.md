# Notes format coverage

## Adapters today

| adapter | extension | read | write |
|---|---|---|---|
| reachnotes | `.reachnotes` | yes | yes |
| goodnotes | `.goodnotes` | yes | yes |

Still refused: other notebook formats and standalone PDF, image, or text
conversions. PDFs and images remain supported as document assets.

The [GoodNotes mapping](notes-adapters.md#goodnotes-read-write) covers every
canonical canvas element. It specifies how to compose GoodNotes objects
when no native counterpart exists and what remains in reach metadata.
[App acceptance](notes-app-acceptance.md) records what actually rendered
and was edited in GoodNotes, separately from archive-level verification.
