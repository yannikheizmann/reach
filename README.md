# reach

**Stop re-searching — reach for the results in front of you.**

`reach` turns a folder-structured research project into an
interactive, locally-run graph you can traverse and question —
**without hardcoding anything about the project**. The folder tree
*is* the research structure; a research agent can write it as it
works, and the viewer makes the whole programme reviewable.

```
the project format          the framework
(folder tree + .meta  ───►  crawler ───►  graph.json / graph-data.js
 + .edges index files)                     │
                                          ▼
                                    the webapp
                          (kernel + swappable style packs)
```

## What it does

- The project has **one entry folder** — `reach/` — looked up by
  its `.meta` file, which says what the root node says: the broad
  question or research goal. `GOAL.md` beside it is the project
  charter (★ in the app), not a node.
- The **first fan-out** is one folder per big research field
  (family); inside, research structure, nested arbitrarily deep —
  a *sub-research field is the same kind of node again* (recursion):
  `.meta`, its own `_literature/`, its own subfields.
- **`.meta`** (one file per node): front matter with the stable,
  project-unique `id` + machine metadata; below it the display
  title (first heading) and description (markdown). Folder names
  are slugs, not names.
- **`.edges`** (optional, per node): declared relations to other
  nodes — `"@stable-id"` or a local path. No symbolic links; moves
  are free, renames are caught by `tools/ids.py watch`.
- **`_literature/`** (reserved folder): BibTeX-first background
  literature — `references.bib` is the database; one node per
  entry; `<key>.md` notes, `<key>.pdf` attachments, public
  abstracts crawled; `references = {…}` fields draw citation edges
  project-wide.
- Links in `.meta` that resolve to nodes become typed `cites`
  edges. Overlaps between families are cross-edges — that is why
  we draw a graph.

## Quickstart

```sh
uv sync                              # set up the environment

# crawl a project and serve the viewer (:8734)
uv run reach projects/NN -o webapp --serve

# or crawl without serving, then open the file
uv run reach projects/NN -o webapp
open webapp/index.html               # data is embedded — file:// works

# node-identity maintenance:
uv run python tools/ids.py projects/NN          # report drift/dormant
uv run python tools/ids.py projects/NN watch    # live move/rename audit
```

No third-party Python dependencies (stdlib only; `uv` manages the
environment and the `reach` command). Vendor JS is committed
(cytoscape.js, marked.js — both MIT), so the viewer runs fully
offline.
## The webapp architecture (interfaces first)

The visualization layer is a **plugin system**, not an app:

- `kernel/contracts.js` — the interface definitions
  (`DataSource`, `Renderer`, `Layouter`, `DetailPanel`, `Theme`,
  `Widget`), validated at registration time.
- `kernel/registry.js` + `kernel/app.js` — a small kernel that
  resolves modules by *kind*, owns the state and the event bus,
  and knows nothing about any project, renderer, or theme.
- `core/model.js` — the enforced graph structure: the parsed
  GraphData document (schema-validated) plus the query API
  (hierarchy, adjacency, neighborhoods, search). All modules see
  the graph through this interface only.
- `stylepacks/classic/` — **one** style pack implementing every
  contract: cytoscape canvas renderer, dark theme, markdown
  detail panel, search/type-filter/goal/legend widgets.

Restyling the app = implementing the contracts differently and
selecting them in `webapp/config.js` (one line per interface).
The kernel and the core model never change.

Headless smoke suite: open `index.html?selftest=1` — the kernel
runs an end-to-end check suite (model, layout state, selection,
detail panel, collapsed-subtree navigation, search) and prints
a JSON report into the DOM (`#selftest-result`), e.g. for CI:

```sh
uv run reach projects/NN -o webapp --serve &
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --virtual-time-budget=25000 \
  --dump-dom http://127.0.0.1:8734/index.html?selftest=1
```

## Layout

```
src/reach/            # the crawler (project folder → graph data) + CLI
FORMAT.md             # the project-format specification (the core)
webapp/
  index.html          # mount shell only
  config.js           # the ONLY file naming concrete modules
  kernel/             # contracts, registry, app (no styling)
  core/model.js       # the enforced structure + query API
  stylepacks/classic/ # the shipped implementation (one style)
  vendor/             # cytoscape.min.js, marked.min.js (MIT)
projects/NN/          # example: a real research programme (in format)
tools/                # node-id maintenance (tools/ids.py)
```

## License

MIT.
