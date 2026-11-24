# The `research-visualization` project format (v2)

A research project is a **folder tree**. The framework turns it into an
interactive graph: **folders are nodes**, the tree gives the skeleton,
and small **index files** add everything a plain tree cannot express —
types, statuses, plain-language summaries, and cross-links between
nodes that live in different branches.

Nothing else is required: an existing repo can be visualized as-is
(folder names become node titles, every file stays reachable). Index
files are strictly additive — they refine, they never replace content.

## The project layout (v2): the entry folder and `ROOT.md`

```
<project-root>/
  GOAL.md      REQUIRED. The project charter — the binding goal
               document. Project-level context; shown via ★ in the
               webapp. NOT itself a graph node in v2.
  GRAPH.json   OPTIONAL. Project-level index (paths are relative to
               the entry folder; "." = the entry folder).
  research/    THE ENTRY FOLDER — the single folder the graph lives
               in. Everything next to it (git, meta, tools, logs)
               is project context, not part of the graph.
    ROOT.md      REQUIRED (marks the entry folder). Says what the
               ROOT NODE says: a broad question or a research goal.
               Plain text or markdown; the first `# heading` (or
               first line) becomes the root node's title, the whole
               file is its content. Not listed as a file.
    <strand>/  The big research topics — one folder per strand,
               nested arbitrarily deep: strand → subproblem →
               hypothesis → its tests and experiments.
```

The entry folder is *discovered*, not configured: the crawler looks
for the child folder of the project root that contains a `ROOT.md`
file. That folder becomes the graph's root node — so the root
node's meaning comes from the project itself, not from a filename
convention.

**Organize by research structure, not by document kind.** The tree
inside the entry folder should mirror how the research actually
connects: a strand holds its subproblems; a subproblem holds its
hypotheses; a hypothesis folder holds its record, its test/audit
units, and its experiments together. Grouping all hypotheses into
one folder and all experiments into another (a document-kind
layout) hides exactly the structure the graph is meant to show.
Material shared across strands (corpora, standard instruments)
belongs in its own branch, connected by typed cross-edges.

### v1 projects (backward compatible)

Projects with no `ROOT.md` anywhere keep the v1 behavior: the
project root itself is the graph, and `GOAL.md` doubles as the
root node's content. New projects should use the v2 layout.

## Nodes

- Every **subfolder** of the entry folder is a node (its path from
  the entry folder is its id).
  A folder containing subfolders is a *direction*; a leaf folder is an
  *atomic unit*. Both are just nodes — depth is meaning, not kind.
- The crawler may also declare **file-nodes** via `GRAPH.json` — for
  flat collections of records that live as files (e.g. one file per
  hypothesis). A file-node's id is the file's path.

## Node metadata (three ways, later wins)

1. **Convention (always on):** title = folder name; the node's *content*
   is its `README.md` if present, else the first `.md` file inside it,
   else nothing (the file list is always shown).
2. **`node.json`** (optional, inside any folder):
   ```json
   {
     "type": "hypothesis",
     "title": "Exact input-symmetry discovery",
     "status": "landed: X fired by the letter, diagnosed benign",
     "summary": "One plain-language sentence.",
     "doc": "skeleton.md"
   }
   ```
   `doc` names the file inside the folder whose text should be inlined
   as this node's content. `type` and `status` are free strings, but
   see the suggested vocabularies below.
3. **`GRAPH.json`** at the project root (optional) — a project-level
   index. Handy for restructured/legacy repos: metadata and edges for
   many nodes in one place, no per-folder files needed.

```json
{
  "meta": {
    "title": "Optional project title override",
    "subtitle": "Optional subtitle",
    "ignore": ["logs", "oversight"],
    "startCollapsed": ["audits", "experiments"]
  },
  "nodes": {
    "audits/h040-input-symmetry-discovery": {
      "type": "test",
      "status": "landed: X-S40 fired, diagnosed benign",
      "summary": "...",
      "doc": "skeleton.md",
      "hide": false
    },
    "hypotheses/H040-exact-input-symmetry-discovery.md": {
      "type": "hypothesis",
      "title": "H040 — exact input-symmetry discovery",
      "status": "P1 landed + adjudicated"
    }
  },
  "edges": [
    {"from": "hypotheses/H040-...md", "to": "audits/h040-...",
     "type": "tested-by", "note": "P1 run of record"}
  ]
}
```

Keys of `nodes` are project-root-relative paths — folders or files.
Entries for folders merge with (and override) any `node.json`.

`meta.startCollapsed` — root-relative folder paths whose subtrees
the webapp starts folded (double-click, or any navigation into
them, expands). Optional; use it when a branch holds so many
leaf nodes that the opening view would be noisy.

## Edges

- **`contains`** — automatic, parent → child, one per tree relation.
- **`edges.json`** (optional, inside any folder): a list of
  `{"to": "<root-relative path>", "type": "...", "note": "..."}`.
- **`GRAPH.json` `edges`** — same shape, plus `from`.
- Edge endpoints must exist (folder or declared file-node); the
  crawler reports dangling edges instead of guessing.

### Suggested edge vocabulary

`records` · `tested-by` · `informs` · `answers` · `asks` · `amends` ·
`contradicts` · `supersedes` · `reuses` · `limits` · `follows` ·
`same-family`

### Suggested node types

`direction` · `hypothesis` · `test` · `experiment` · `proven` ·
`idea` · `open-question` · `limitation` · `note` · `record` · `tool` ·
`finding`

### Suggested statuses (free text, the webapp colorizes known stems)

`registered` (not yet run) · `in-flight` · `landed clean` ·
`landed: W fires` · `landed: K fires` · `landed: X fired, diagnosed
benign` · `held / user-gated` · `superseded`

## Crawler output

`python3 crawler.py <project-root> -o <webapp-dir>` writes:

- `graph.json` — the full graph, machine-readable;
- `graph-data.js` — the same graph as `window.GRAPH_DATA = {...}`
  so the webapp runs by **double-clicking `index.html`** (no server,
  no build step; a `--serve` convenience flag exists for live edits).

Each node carries: id, title, type, status, summary, depth, parent,
file list, and the inlined text of its content doc. Each edge carries:
from, to, type, note, and origin (`tree` or `index`).

## Design rules

- **Additive only.** The framework reads; it never rewrites your
  project. Index files are ignored if absent; a project with only a
  `GOAL.md` still renders.
- **No information dropped.** Every file of a folder is listed on its
  node; the chosen content doc is inlined in full.
- **Generic.** Nothing is hardcoded to any one research project.
