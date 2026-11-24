# The `research-visualization` project format (v2)

A research project is a **folder tree**. The framework turns it into
an interactive graph: **folders are nodes**, the tree gives the
skeleton, and small **index files** add everything a plain tree
cannot express — types, statuses, plain-language summaries, and
cross-links between nodes that live in different branches.

Research content routinely belongs to several fields at once. That
is not a problem — it is the reason we draw a graph: the tree gives
each node **one home**, and typed **cross-edges** express the
overlaps.

## The project layout

```
<project>/
  GOAL.md      OPTIONAL. The project charter — the binding goal
               document, history, operating rules. Project-level
               context; shown via ★ in the webapp; NOT a node.
  GRAPH.json   OPTIONAL. Project-level index: metadata and typed
               edges. Paths are relative to the entry folder
               ("." = the entry folder itself).
  research/    THE ENTRY FOLDER — the single folder the graph lives
               in. Looked up by its ROOT.md file (any name works;
               "research" is the convention). Everything beside it
               (git, meta, tools, logs) is project context.
    ROOT.md    REQUIRED. What the ROOT NODE says: the broad
               question or research goal everything traces back to.
               Plain markdown: the first `# heading` (or first
               line) becomes the root node's title; the whole file
               is its content.
    <family>/  THE FIRST FAN-OUT: one folder per big research
               field the work falls under.
      ...      Then research structure, nested arbitrarily deep:
               subdirections → hypotheses → tests, experiments,
               results — grouped by what they investigate, not by
               what kind of document they are.
```

The entry folder is *discovered*, not configured: the crawler looks
for the child folder of the project root that contains a `ROOT.md`
file (preferring `research/`).

**Organize by research structure, not by document kind.** A
hypothesis folder holds its record, its test/audit units, and its
experiments together. A folder "hypotheses" holding all hypotheses
plus a folder "experiments" holding all experiments (a document-kind
layout) hides exactly the structure the graph is meant to show.
Material shared across families (corpora, standard instruments)
belongs in its own branch, connected by typed cross-edges.

## Nodes

- Every **subfolder** of the entry folder is a node; its path from
  the entry folder is its id. A folder containing subfolders is a
  *direction*; a leaf folder is an *atomic unit*. Depth is meaning,
  not kind — branches may be unequally deep.
- **`META.md`** (in any node folder) — the node's description
  file (its metadata: title + description). Its **first heading is the display title**
  (free-form, e.g. `# Algebraic Topology — Sheaf Theory` — folder
  names are slugs, not names) and its body is the description
  (markdown; links allowed). The webapp shows this file as the
  node's content.
- **`node.json`** (optional, machine metadata):
  ```json
  {
    "type": "hypothesis",
    "title": "Exact input-symmetry discovery",
    "status": "landed: X fired by the letter, diagnosed benign",
    "summary": "One plain-language sentence.",
    "doc": "record.md"
  }
  ```
  `doc` overrides which file is inlined as the node's content
  (default: `META.md`, else the first `.md`). `hide: true`
  suppresses the tree edge to it.
- **Declared file-nodes** (optional): in `GRAPH.json`, a `nodes`
  entry keyed by a *file* path makes that file a node of its own
  (for flat record collections); its parent is the containing
  folder. The whole file text is its content.
- Every file of every folder stays listed on its node — nothing is
  dropped by metadata.

## Edges

- **`contains`** — automatic: parent → child, one per tree relation.
- **`edges.json`** (optional, inside any folder): a list of
  `{"to": "<entry-relative path>", "type": "...", "note": "..."}` —
  cross-edges FROM this folder's node.
- **`GRAPH.json` `edges`** — same shape, plus `from`. This is where
  family overlaps live.
- Edge endpoints must exist (folder or declared file-node); the
  crawler reports dangling edges instead of guessing.

### Suggested edge vocabulary

`records` · `tested-by` · `informs` · `answers` · `asks` · `amends` ·
`contradicts` · `supersedes` · `reuses` · `limits` · `follows` ·
`same-family`

### Suggested node types

`family` · `direction` · `hypothesis` · `test` · `experiment` ·
`proven` · `idea` · `open-question` · `limitation` · `note` ·
`record` · `tool` · `finding`

### Suggested statuses (free text; the webapp colorizes known stems)

`registered` (not yet run) · `in-flight` · `landed clean` ·
`landed: W/K fires` · `landed: X fires (diagnosed …)` · `parked` ·
`superseded` · `user-gated`

## GRAPH.json (project root)

```json
{
  "meta": {
    "title": "Optional project title override",
    "subtitle": "Optional subtitle",
    "ignore": ["logs", "tools"],
    "startCollapsed": ["a-family/a-heavy-branch"]
  },
  "nodes": {
    "computational-geometry/some-hypothesis": { "type": "hypothesis" },
    "records/H040.md": { "type": "record", "title": "H040 — …" }
  },
  "edges": [
    {"from": "records/H040.md", "to": "computational-geometry/some-hypothesis",
     "type": "records", "note": ""}
  ]
}
```

`meta.startCollapsed` — entry-relative folder paths whose subtrees
the webapp starts folded (double-click, or any navigation into
them, expands). Optional; use it when a branch holds so many leaf
nodes that the opening view would be noisy.

## Crawler output

`crawler.py <project> -o <webapp-dir>` walks the entry folder and
writes `webapp/data/graph.json` (the document) and
`webapp/data/graph-data.js` (the same document embedded as
JavaScript, so the app also works from `file://`). Node ids are
entry-relative paths; "." is the root node.

## Design rules

1. The tree gives each node ONE home; overlaps are cross-edges.
2. Index files are strictly additive — they refine, never replace
   content; every file stays reachable on its node.
3. The crawler reports dangling edges instead of guessing.
4. A project with only `research/ROOT.md` still renders (one node).
5. An EMPTY folder (nothing but `.gitkeep` inside) is scaffold, not
   a node — it appears in the graph when content fills it.
