# Structure specification — running log

Agreed decisions, in order. (This log is the authority for how a
project is structured; FORMAT.md is the concise public spec.)

## D1 — Project root (2026-11-24)

- `<project>/GOAL.md` — the project charter. Project-level context;
  shown via ★; **not** a graph node.
- `<project>/GRAPH.json` — optional project-level index (metadata +
  typed cross-edges; paths are entry-folder-relative).
- `<project>/research/` — **THE entry folder**: the single folder
  the graph lives in. Everything next to it (git, meta, tools,
  logs) is project context, not part of the graph.

## D2 — The root node (2026-11-24, revised: uniform META.md)

- The root is not special in file terms: the entry folder
  `research/` carries **the same `META.md`** every node carries.
  Its content is what the ROOT says: a broad question or a
  research goal. First heading = the node's title; the whole file
  = its content.
- The entry folder is looked up as `research/` (fallback: the
  unique child folder carrying a `META.md`).

## D3 — Level 1: the big research fields ("families") (2026-11-24)

- The first differentiation under the root is one folder per **big
  research field** (discipline-family), e.g. computational
  geometry, information theory, algebraic topology, …
- Root → family edges are purely structural (folder tree). Nothing
  to specify there.
- **Distinctness rule:** families are mutually distinct. None is a
  subfamily of another — if one were, it would simply have been a
  subfolder of that family. Hence at the family level there is
  nothing to connect yet; no family↔family hierarchy edges are
  assumed or needed.
- Overlaps between families are expressed lower down, on the nodes
  that actually overlap, via typed cross-edges (that is why we
  draw a graph).

## D4 — Level 2 (in specification — worked example: algebraic-topology)

- The next level inside a family is its **research directions /
  subproblems** (the lines of attack the family was opened
  for), then the hypotheses/probes, then their artifacts
  (pre-registration, executor, results) as the probe node's files.
- Closed and refuted directions stay visible as nodes with an
  honest status (negative results are results).

## D5 — Node titles and descriptions (2026-11-24)

- Folder names are NOT display titles (`algebraic-topology` is a
  slug, not a name). Every node folder carries a **description
  file — `META.md`** — whose **first heading is the node's
  display title** (free-form, e.g. "# Algebraic Topology — Sheaf
  Theory") and whose **body is the node's description** (markdown;
  links allowed). The webapp shows that file as the node's content.
- Machine-readable metadata (`node.json`) stays separate and
  optional (type, status, short summary, doc override).
- A folder with no content besides `.gitkeep` is scaffold, not a
  node; adding its `META.md` makes it a node.

## D6 — Node kinds, reserved folders, literature (2026-11-24)

- Every node carries a **registered structural kind** (`root`,
  `direction`, `literature`, …). Kinds are registered in one place:
  the crawler registers concrete `Node` subclasses (`@register`),
  the webapp has a parallel presentation registry
  (`core/kinds.js`). The graph data carries `kind`; coloring,
  filtering and views consume the registry later — nothing is
  hard-coded per project.
- **Reserved folders** are framework-named and marked by a leading
  underscore (`_literature`). They are not research directions;
  each reserved name has one registered meaning.
- **`_literature/`** (inside any node folder) holds the background
  literature for that node. Every `.md` inside becomes one
  **literature node** automatically: title = first heading, body =
  notes/abstract/link. No declaration needed.
- Links in a node's `META.md` that point at another node (a
  relative path) become typed **`cites`** edges — the META
  description is part of the graph, not decoration.
