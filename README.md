<p align="center">
  <img src="docs/assets/reach-chip.svg" alt="reach" width="300">
</p>

<p align="center"><b>Stop re-searching — reach for knowledge.</b></p>

<p align="center">
  <a href="LICENSE"><img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <a href="https://yannikheizmann.github.io/reach/"><img alt="guides" src="https://img.shields.io/badge/guides-online-DA8C8C?style=flat-square&labelColor=2A0000"></a>
  <img alt="python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-DA8C8C?style=flat-square&labelColor=2A0000">
</p>

## The mission

AI lets research fields grow exponentially. What has not kept up
is a person's ability to understand them thoroughly: the
knowledge accumulates as long text — the form machines read
easily, and humans read poorly. A student entering a field today
faces more papers, notes, and threads of work than anyone can
read; the days go to *re-searching* — running the same queries
again, skimming the same lists again, tedium while the field
moves on.

That is backwards. Research should be *reaching*: grasping the
knowledge once, and keeping it in view.

reach gives knowledge the structure that makes that possible.
Every research field is topics within topics — each subtopic a
complete branch again, the same shape all the way down. Written
down once as plain markdown folders — by you, or by an agent
summarizing the field — reach compiles the tree into the form
humans actually parse: a graph of the field, its topics, its
literature, and the overlaps between them. Navigable at a glance,
honest to what is known, alive as it grows.

## What reach is

`reach` turns a folder-structured research project into an
interactive, locally-run graph you can traverse and question —
**without hardcoding anything about the project**. You (or an
agent writing for you) summarize a topic in `.md` files; reach
turns the accumulating folder tree into the overview — the
structure and its literature, visualized.

```
the project format          the framework
(folder tree + .meta  ───►  crawler ───►  graph.json / graph-data.js
 + .edges index files)                     │
                                          ▼
                                    the webapp
                          (kernel + swappable style packs)
```

## Documentation

- **[Writing a project](docs/authoring.md)** — the human guide:
  how to structure a topic into folders, write the `.meta` files,
  keep the literature, declare the cross-references, and read the
  compile's warnings. The same protocol as agent instructions
  lives in the `reach-author` skill.
- **[Reading the graph](docs/webapp.md)** — the webapp guide:
  what every part of the picture means, where to click, how
  search, worlds, the pane and the deep links work.
- **`FORMAT.md`** — the concise specification of the project
  format, for reference.

## What it does

- The project has **one entry folder** — `_reach/` — looked up by
  its `.meta` file, which says what the root node says: the broad
  question or research goal. `GOAL.md` beside it is the project
  charter — context for authors and agents, not a node.
- **A folder is a node by its `.meta` alone** — no `.meta`, no
  node, and the subtree under it stays out of the graph until
  curated.
- The **first fan-out** is one folder per big research field
  (family); inside, topic structure, nested arbitrarily deep —
  a *subfield is the same kind of node again* (recursion):
  `.meta`, its own `_literature/`, its own subtopics.
- **`.meta`** (one file per node): front matter with the stable,
  project-unique `id` (plus optional `hide`) — nothing else;
  below it the body, where the first `#` line is the display
  title and the text after it is the summary. Folder names are
  slugs, not names.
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

## The agent side (MCP tools + authoring skill)

`reach-mcp` is an MCP server (JSON-RPC over stdio, stdlib only)
that puts the compiler in an agent's hands, so an agent working
on a project can keep verifying its own conformance:

```sh
uv run reach-mcp --list-tools   # the overview of every tool
uv run reach-mcp                # serve MCP on stdio
```

**Conformance** (keep a project compiling clean):
`reach_check` (the real compile plus the soft-rule lint — display
titles, node abstracts, slug hygiene, prose-vs-structure, BibTeX
completeness), `reach_literature_pdfs` (per entry: pdf attached /
fetchable from the bib entry / manual drop needed),
`reach_graph_overview` (families, node census, declared
cross-edges, dangling edges).

**Traversal** (walk the graph, retrieve knowledge — the agent's
side of the webapp; answers carry the resolved graph: stable ids,
typed edges, fetched abstracts):
`reach_search` (find nodes by title, id, or body, with context
excerpts), `reach_node` (one node's whole page — its document,
children, relations, files), `reach_tree` (a bounded subtree as an
indented outline), `reach_neighbors` (every relation touching a
node, both directions). Plus `reach_tools_overview` — the
registry, answerable live. Adding a tool = one module in
`src/reach/mcp/tools/` with `@register` plus one import —
`tools/list` and the overviews pick it up automatically.

Agents authoring a reach project follow the skill at
`.opencode/skill/reach-author/SKILL.md` (the operative form of
`FORMAT.md`, including the conventions the compiler cannot
check).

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
  detail panel, search/goal/legend widgets.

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
src/reach/            # crawler + CLI; mcp/ = the agent's tool server
FORMAT.md             # the project-format specification (the core)
webapp/
  index.html          # mount shell only
  config.js           # the ONLY file naming concrete modules
  kernel/             # contracts, registry, app (no styling)
  core/model.js       # the enforced structure + query API
  stylepacks/classic/ # the shipped implementation (one style)
  vendor/             # cytoscape.min.js, marked.min.js (MIT)
projects/            # your projects live here (gitignored); a
                     # project is a folder tree with .meta files
tools/                # node-id maintenance (tools/ids.py)
```

## License

MIT.
