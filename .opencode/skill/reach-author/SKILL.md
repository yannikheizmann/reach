---
name: reach-author
description: Use when structuring a topic or research field as a reach project (the `_reach/` folder protocol) so it compiles into the reach graph webapp, whether explaining a topic or summarizing a research field as folders of markdown the app visualizes. Covers the layout, the node file (`.meta`), literature, relations, prose conventions, and the verification loop against the compiler and the reach_check MCP tool.
---

# The reach project protocol

reach represents a topic as a **folder tree**. The compiler
(`uv run reach <project> -o <webapp>`) renders the tree into an
interactive graph webapp. The tree is the whole topic structure,
written by the user or by an agent summarizing a field, and the
webapp lets a human read it.

Every convention below is functional: some part of the webapp
reads it. A node's title is truncated in the view; the `.meta`
body is what appears on hover; a dangling edge renders as a loose
end. The conventions therefore optimize for the rendered graph a
human navigates.

Reference document in the repo: `FORMAT.md` is the concise
public spec (the authority on the protocol).

## Layout

```
<project>/
  GOAL.md        project charter: history, operating rules.
                 Shown via ★ in the webapp. Not a node.
  _reach/        the entry folder (reserved name): the graph
                 lives here; everything next to it is project
                 context, not graph.
    .meta        the root node: the topic / the broad
                 question, a few sentences.
    <family>/    one folder per major field of the topic
      .meta      every node folder carries one (see below)
      _literature/  works relevant at this node's level
      _videos/      curated recordings for this node
      _notes/       read-only GoodNotes attachments, optionally
                    nested in folders
      <subfield>/   recursion: the same node kind again,
                     nested arbitrarily deep
```

- The first fan-out splits the topic into major, mutually
  distinct fields ("families"). Each level below is more
  specific than its parent.
- Organize by research structure, not by document kind: a
  hypothesis folder holds its record, tests and experiments
  together. A folder holding all experiments of every
  hypothesis removes exactly the structure the graph renders.
- Material shared across families goes in its own branch,
  connected by typed cross-edges. A topic that belongs under
  several parents keeps ONE home, its main parent's folder, and
  each other parent declares
  `{"to": "@id", "type": "also-in"}` in its `.edges`. The node
  appears once in the graph (under its home), faintly linked to
  its other parents, which the pane lists as typed connections.
- Before placing a new node, or whenever the merged structure
  is unclear, run `uv run reach <project> --tree`. It prints the
  whole graph as one tree, with every declared edge merged in
  (`name*` = the node's contents live elsewhere, but it belongs
  here too). Never duplicate a folder to express a second home.
- Folders containing only `.gitkeep` are scaffold and
  invisible; a node exists when its folder carries content.
- Literature granularity follows depth: survey-grade works at
  family level, the defining specific papers at subfield
  level.

## The `.meta` file

Every node folder carries a `.meta`: front matter (machine
metadata, exactly `id` and the optional `hide`) followed by
markdown (the node's whole content):

```markdown
---
id: coarse-gluing-invariants
---
# Coarse gluing invariants
What this field/question is: a few sentences, a paragraph, or
a full document with headings and links, whatever the topic
needs.
```

- The first `# line` is the **display title**, always; no
  override exists. A node without one is broken, and the compile
  warns loudly. Keep it precise and under ~60 characters;
  longer titles are truncated in the view. The title may differ
  from the folder name.
- The text below the heading **is the summary**: what shows on
  hover and opens the detail view. It may be one sentence or a
  whole document; there is no separate summary file or key.
  Write it for every node; a node without a body renders
  without content.
- **Folder names are slugs**: `kebab-case`, short, stable,
  human-meaningful (`coarse-separation-baseline`, not
  `exp-029` and not `h019-flat-expansion-spline-normal-form`).
  The slug is the identity; the title is the human meaning.
- `id` (front matter) is a stable, project-unique handle that
  survives renames; `.edges` refer to it as `@id`. Any other
  front-matter key warns at compile; everything else belongs
  in the body.
- `hide: true` (optional, default false) suppresses the tree
  edge to the node.

## `_literature/`: the literature bundle

`references.bib` is the canonical database: one standard entry
per work, and each entry automatically becomes a literature node.

- The bundle must cover the field the node represents: collect
  the defining works and the surveys of that level. The
  rendered graph shows the collection as the field, so gaps are
  not visible to the reader.
- Entries come from official sources (publisher export,
  arXiv, DBLP, Zotero) and are checked for completeness:
  `author`, `title`, `year` always; for public works also the
  venue (`journal`/`booktitle`/`howpublished`) and a `url` or
  `doi`.
- Bib keys are the works' permanent, project-wide ids; make
  them meaningful (`kahlert-chua-2025-jump-sheaf`), not
  `smith2004b`.
- `<key>.md` is an optional note: its first heading is the
  title, its first paragraph the descriptor shown under it, and
  the whole note is the node's content. Without a note, the
  public abstract is fetched (arXiv API, cached in `.cache/`;
  the cache is framework-owned, so do not edit it).
- `<key>.pdf` is an optional attachment, listed in the node's
  files. Without it, the PDF is fetched from the entry's
  `url` (arXiv pdf links are derived automatically). If no
  public copy exists, place the pdf manually.
- Each entry may carry `references = {key, …}`, the keys of
  works it builds on. Keys resolve project-wide; edges are
  drawn only between works both present.
- Every work mentioned in prose is materialized as an entry;
  prose does not create edges.

## `_videos/`: the videos bundle

`videos.json` is the canonical database: a JSON list, one object
per recording, and each entry automatically becomes a video node.

- Curate what the node teaches: the recordings a reader should
  watch at this level, in watch order.
- Entry fields: `key` (the recording's permanent, project-wide
  id, meaningful like `sanderson-2016-vectors`), `title`, `url`
  (the source; YouTube and Vimeo links play embedded in the
  pane, any other `url` shows as a link out), and the optional
  display fields `speaker`, `year`, `duration`.
- `<key>.md` is an optional note: its body is the video's
  summary, and its first heading is dropped (the entry's
  `title` already names the recording).
- `<key>.mp4`, `<key>.webm` or `<key>.m4v` is an optional local
  attachment; it is copied into the build and plays in the
  built-in player. Follow the source's license and keep the
  attribution in the note.
- A topic may carry `_videos/` and `_literature/` side by side;
  each opens as its own page. Videos are optional per topic.

## `_notes/`: GoodNotes attachments

`_notes/` holds read-only notebooks for the containing node.

- Put `<key>.goodnotes` there. A sibling `<key>.pdf` exported from
  GoodNotes is shown as the notebook's PDF preview; a sibling
  `<key>.md` is the notebook's summary (first heading dropped, the
  rest rendered as Markdown and included in search).
- Nested subfolders under `_notes/` become Notes pages of their own.
  A `.pdf` without a matching `.goodnotes` file is ignored.
- The shelf/list choice and file sorting are automatic; the author
  does not write notes in the project format. Do not create
  `.reachnotes` files.

## `.edges`: declared relations

A JSON list inside any node folder. Relations are declared,
never expressed as symlinks:

```json
[{"to": "@coarse-separation-baseline", "type": "follows", "note": ""}]
```

- Targets: `"@id"` (it may be written before the target exists;
  the edge stays dormant until the id appears) or an
  entry-relative path.
- Family overlaps live in `GRAPH.json` `edges` (same shape,
  plus `from`).
- Vocabulary: `informs · answers · asks · amends ·
  contradicts · supersedes · reuses · limits · follows ·
  same-family · also-in` (`also-in` declares an additional
  PARENT: the edge's source claims the target as its child, and
  the target keeps its one folder home).

## Prose and structure

Working texts (`.meta` bodies) contain only domain language.
Structural facts (locations, kinds, relations, visibility)
live in the structure: reserved folders, front matter,
`.edges`. Prose does not reference files, folders, or
conventions; the format already defines them.

## Workflow

1. **Charter**: write `GOAL.md`; the root `.meta` states the
   topic / broad question.
2. **Families**: one folder per major field, mutually distinct,
   each with `.meta` (title + abstract) and a survey-grade
   `_literature/`.
3. **Recurse**: subfields the same way, deeper = more specific;
   literature granularity follows depth.
4. **Relate**: `.edges` with `@id` targets; family overlaps in
   `GRAPH.json`.
5. **Verify** after every structural change (below).

## Verification

Compile, and expect zero warnings:

```sh
uv run reach <project> -o webapp
```

Audit id drift and dormant targets:

```sh
uv run python tools/ids.py <project>
```

MCP tools (prefer them when tool access exists):

Orientation and retrieval: walk the compiled graph instead of
grepping the tree. Every answer prints the paths and titles the
other tools accept.

- `reach_search`: find nodes by title, id, or body content;
  the entry point for every traversal.
- `reach_node`: one node's whole page: its document, children,
  relations, files. For papers: note or abstract + authors/
  venue/year.
- `reach_tree`: a node's subtree as an indented outline,
  depth-bounded.
- `reach_neighbors`: every declared and cites edge touching a
  node, both directions, with notes.

Use them before writing: search what exists, read the
neighborhood you are about to place a node in, and never
duplicate a node that already lives one branch over.

Conformance:

- `reach_check`: the same compile plus the readability lint:
  titles, abstracts, slugs, prose hygiene, BibTeX
  completeness.
- `reach_literature_pdfs`: per entry, whether the PDF is
  attached locally, fetchable from the bib entry, or needs
  manual placement.
- `reach_graph_overview`: families, node census, declared
  cross-edges, dangling edges, literature footprint.

Then inspect the rendered webapp (see docs/webapp.md for every
interaction): truncated titles, empty hover panes, dangling
strands, and incomplete literature bundles are all visible in
the rendering.
