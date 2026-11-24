# research-visualization

Turn a folder-structured research project into an interactive,
locally-run graph you can traverse and question — **without
hardcoding anything about the project**.

```
the project format          the framework
(folder tree + index  ───►  crawler ───►  graph.json / graph-data.js
 files, GOAL.md)                           │
                                          ▼
                                    the webapp
                          (kernel + swappable style packs)
```

## What it does

- Every **folder** in your project becomes a **node**; the tree is
  the hierarchy (directions → sub-ideas → atomic units, nested
  arbitrarily deep; depths may differ per branch).
- The root **`GOAL.md`** is the project's charter, one click away
  from anywhere in the graph.
- Small **index files** (`GRAPH.json`, per-folder `node.json` /
  `edges.json`) supply what a tree cannot: node types
  (hypothesis / test / proven / open-question / limitation / …),
  statuses, plain-language summaries, and **cross-edges** between
  nodes in different branches.
- The **webapp** renders the graph with search, type filters,
  collapse/expand of subtrees, a local (neighborhood) view, a
  markdown detail panel per node, and a status legend.

## Quickstart

```sh
# 1. crawl a project (any folder with a GOAL.md; index files optional)
python3 crawler.py projects/research -o webapp

# 2. view it — either just open the file:
open webapp/index.html          # works: data is embedded as JS

# 2b. or serve (nicer URLs, live re-crawl while you edit):
python3 crawler.py projects/research -o webapp --serve   # :8734
```

No build step. No third-party Python packages. Vendor JS is
committed (cytoscape.js, marked.js — both MIT), so it runs fully
offline.

## The project format

See **[FORMAT.md](FORMAT.md)** — the enforced structure is the
core of this framework. Summary (v2 layout):

```
my-research/
  GOAL.md            # required: the project charter (★ in the app)
  GRAPH.json         # optional: nodes{path: metadata}, edges[...]
  research/          # THE entry folder — the graph lives in here
    META.md          # required: the root node's description (a broad
                     #   question or research goal; first # = title)
    family-a/        # the first fan-out: big research FIELDS
      META.md        #   every node folder: first # = display title,
                     #   body = description (markdown)
      subproblem/    #   then research structure, nested arbitrarily
        hypothesis/  #   deep: direction -> hypothesis -> its record,
          META.md    #   tests and experiments together
          ...        #   (node.json/edges.json optional: machine
                     #   metadata and typed cross-links)
```

Organize the tree by **research structure, not document kind** —
that grouping is exactly what the graph is meant to reveal.
Everything is additive: a project with only a `GOAL.md` and a
`research/META.md` still renders; index files refine, they never
replace content; every file of every folder stays listed on its
node. Every node folder — the root included — carries a `META.md`
with its display title and description.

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
python3 crawler.py projects/research -o webapp --serve &
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --virtual-time-budget=25000 \
  --dump-dom http://127.0.0.1:8734/index.html?selftest=1
```

## Layout

```
crawler.py            # project folder → graph data (stdlib only)
FORMAT.md             # the project-format specification (the core)
webapp/
  index.html          # mount shell only
  config.js           # the ONLY file naming concrete modules
  kernel/             # contracts, registry, app (no styling)
  core/model.js       # the enforced structure + query API
  stylepacks/classic/ # the shipped implementation (one style)
  vendor/             # cytoscape.min.js, marked.min.js (MIT)
projects/research/    # example: a real research programme
tools/                # project-specific index generators
```

## License

MIT.
