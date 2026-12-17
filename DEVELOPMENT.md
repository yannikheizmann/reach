# Development and handoff

## Repository roles

| Repository | Role |
|---|---|
| `reach` | Python compiler, MCP server, JavaScript viewer, docs, bundled examples |
| `reach-machine-learning` | Separate encyclopedia content and its public viewer |
| `reach-website` | Marketing site source, maintained separately |
| `yannikheizmann` | Personal website; its `public/reach/` is a copy of the marketing site |

The latest release is `v0.7.0`. Read Git history and repository status rather
than treating a chat transcript or an old local roadmap as the source of truth.
Machine-local profiles, authentication, and private workspace inventories are
not part of this public handoff.

## Architecture

- `src/reach/crawler.py`: `.meta`/literature/videos/notes/relation parsing
  and compilation.
- `src/reach/session.py`: the live session bridge for `--serve --watch`:
  the viewer state store, the reader's pin queue and its ask
  bell, the SSE stream, the relays (focus, page scroll, page
  marks, pointer, the closing `end` word), and the file watcher
  that recompiles quiet changes and announces every rebuild.
  Stdlib only, mixed into the dev server's request handler.
- `src/reach/mcp/`: MCP protocol and graph-query tools; the
  `reach_viewer_*` tools talk to a session bridge over plain HTTP
  (`REACH_BRIDGE_URL`). `protocol.py` holds the transport-free
  JSON-RPC dispatch (`handle`) and the stdio loop; `httpapi.py`
  serves the same dispatch over HTTP (`reach-mcp --http`), bound
  to the loopback.
- `src/reach/mcp/tools/`: one module per tool. The authoring
  tools (`project.py`, `author.py`, `build.py`, `serve.py`,
  `link.py`) write a project, compile it into its own
  `<project>/.reach/site`, and serve it by starting the CLI as a
  child process; `_site.py` is their shared plumbing. They call
  the compiler and never change it. The wheel ships `webapp/`
  beside the crawler (`force-include` in `pyproject.toml`), which
  is what lets an install without a checkout compile and serve.
- `webapp/config.js`: registers the webapp modules and starts the app.
- `webapp/kernel/app.js`: state, navigation, graph worlds, search, boot stages.
- `src/reach/crawler.py`: registers GoodNotes attachments under `_notes/`
  at any folder depth, reads optional sibling `.md` summaries, and copies
  the optional GoodNotes-exported `.pdf` previews unchanged. The detail
  pane uses the existing PDF reader for previews. The watcher also
  recompiles when notebooks or previews change.
- `webapp/kernel/session.js`: the viewer's half of the live session:
  probes once, sleeps on static hosting, subscribes to the bridge's
  stream, publishes the reader's view (selection, world, camera, how
  far the open page is read, what is marked, where the dot sits,
  what is underlined, where the reader's hand rests), and
  applies the agent's commands (focus, page scroll, page marks, the
  pointer dot with `point`, `circle`, and `blink` gestures) through
  the same paths a reader's own actions take. A relayed focus first
  paints the click's echo: a short vibrating dot on the clicked
  node, a beat before the camera moves, fading within a second and
  published as nothing. The explanation ends by
  the agent's closing word or by the idle backstop, and the follow
  button sleeps grey until the next story.
  The reader's own keys ride with it: p freezes a pin onto
  the bridge's queue, a rings the bell that asks the agent to
  look.
  Marks paint through the CSS Custom Highlight API (ranges, never DOM
  surgery); the dot resolves its semantic targets from live DOM
  geometry every frame, so it rides the reader's camera. The follow
  button (under the crown's center button) and the dot are the
  session's only visible chrome.
- `webapp/kernel/loading.js`: loading indicator; the graph becomes interactive
  only after preparation finishes.
- `webapp/kernel/md.js`: shared Markdown/KaTeX rendering and plain-text search
  representation. Single approximation tildes must stay literal; intentional
  strikethrough uses `~~double tildes~~`.
- `webapp/layouts/order.js`: deterministic HACS branch ordering, with a worker
  path and a synchronous fallback.
- `webapp/layouts/radial.js`: radial placement and overlap diagnostics.
- `webapp/layouts/layered.js`: the switchable top-down view: measured layer
  bands, a tidy-tree contour merge, local vertical sublevels for dense
  fans, and parents centered over children. Very dense graphs deepen those
  sublevels per family depth while families stay side by side. The radial
  rings remain the default (`state.layoutMode`); the hash's `view=layers`
  carries the choice.
- `webapp/layouts/compact.js`: dense depth bands with a uniform primary pitch,
  adaptive sibling lanes, and parent-centered tidy-tree contour merging.
- `webapp/ui/renderer.js`: default SVG viewer; reuses geometry
  and elements, culls offscreen drawing, and clips long reference curves.
- `webapp/ui/curves.js`: exact quadratic slicing/arc-length
  helpers that retain the dash phase of clipped reference curves.
- `webapp/ui/theme.js` and `webapp/ui/profiles.js`: palette, derived
  ink/rose/cream tokens, and the shared family sampler. Repeated
  small-graph hues must retain their light/dark distinction; canvas and
  the `?colors=1` inspector must use the same sampler.
- `webapp/ui/detail.js`, `webapp/ui/pdfview.js`, `webapp/ui/widgets.js`,
  and `webapp/ui/datasource.js`: reading pane, in-app PDF reader and
  previews, rail widgets, and embedded data loading. There are no
  swappable style packs or inactive pack directories.

## Run without modifying the checked-in demo

Requires Python 3.9+ and uv. JavaScript regression checks require modern Node.

```sh
uv sync
cp -R webapp /tmp/reach-preview
uv run reach examples/transformers -o /tmp/reach-preview --serve 8734
```

Use a different unused scratch directory if that path already exists. The
default demo is Transformers. Replace the input with the sibling
`../reach-machine-learning` for a dense graph. Do not overwrite local generated
ML data just to make `git status` look clean.

`--serve` may add `--watch`: the project is recompiled on every quiet
change (offline, no network fetches) and each rebuild is announced to
connected browser tabs, which reload and land where the reader stood
(the URL hash already mirrors the view). Add `--host 0.0.0.0` to serve
the graph to a tablet or other device on the local network; the MCP
`reach_serve` tool accepts the same `host` option. The same server
answers the `/~session/*` bridge the `reach_viewer_*` MCP tools speak
to; on static hosting the webapp probes once and the whole channel
sleeps, so deployed sites are untouched.

Compiling re-stamps the output's import map and stylesheet with content hashes.
When updating an existing compiled site, copy the current webapp sources first,
then compile the project's content into that copy. Compilation into an empty
output directory alone is not a substitute for copying viewer assets.

## Checks

```sh
uv run python -m unittest discover -s tests
node --test tests/test_webapp_performance.mjs
git diff --check
```

Open the served app with `?selftest=1`; its JSON result is in
`#selftest-result`. Cover both Chromium and WebKit, and both a small example and
an expanded dense project. Some checks may legitimately skip when a project
lacks the required structure; inspect the reasons rather than hiding failures.
Browser automation belongs in the separate local `reach-tools` workspace.

For performance work, distinguish cold loading/indexing, cached interaction,
camera frame time, and browser rendering. A short JavaScript handler can still
produce a slow Safari frame. Do not remove connections or change dash spacing
to make a benchmark look better.

## Publishing

`.github/workflows/pages.yml` copies current viewer assets, compiles
`examples/transformers`, and deploys the docs and demo. The encyclopedia has its
own deployment workflow. Neither should depend on somebody's local generated
ML files. The marketing site deploys through the personal site's main branch,
using its `scripts/sync-reach-site.sh`; it is not a submodule.

No credentials, company-provider profiles, exported sessions, or SSH keys belong
in these repositories. Use fresh provider sign-in or OpenCode's explicit auth
export/import over a private channel when moving to another machine.
