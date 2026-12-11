# The `reach` project format (v4)

A research project is a **folder tree**. The framework turns it into
an interactive graph: **folders are nodes**, the tree gives the
skeleton, and small **index files** add what a plain tree cannot
express: stable handles, visibility, and cross-links between nodes
that live in different branches.

Research content routinely belongs to several fields at once. That
is not a problem; it is the reason we draw a graph. The tree gives
each node **one home**, and typed **cross-edges** express the
overlaps.

The long-form authoring walkthrough lives in `docs/authoring.md`
(humans) and the `reach-author` skill (agents); the webapp's
reading guide in `docs/webapp.md`.

## The project layout

```
<project>/
  GOAL.md      OPTIONAL. The project charter: the binding goal
               document, history, operating rules. Project-level
               context; shown via ★ in the webapp; NOT a node.
  GRAPH.json   OPTIONAL. Project-level index: metadata and typed
               edges. Paths are relative to the entry folder
               ("." = the entry folder itself).
  _reach/      THE ENTRY FOLDER: the single folder the graph lives
               in (looked up as reach/). Everything beside it
               (git, meta, tools, logs) is project context.
    .meta    REQUIRED. The root node's description file, with the
               same file name as every node: what the ROOT says (a
               broad question / research goal) is its description.
               First `# heading` = title; whole file = content.
    <family>/  THE FIRST FAN-OUT: one folder per big research
               field the topic falls under (each with its own
               .meta: title + description).
      ...      Then topic structure, nested arbitrarily deep:
               subfields and their subtopics, grouped by what
               they investigate, not by what kind of document
               they are.
```

The entry folder is looked up as `_reach/` (else: the unique child
folder carrying a `.meta`).

**Organize by topic structure, not by document kind.** A topic
folder holds everything about it together. A folder "summaries"
holding all summaries plus a folder "notes" holding all notes
(a document-kind layout) hides exactly the structure the graph is
meant to show. Material shared across families belongs in its own
branch, connected by typed cross-edges.

## Nodes

- **The folder law: a folder is a node by its `.meta` alone.** No
  `.meta`, no node, and the crawler does not descend into it: a
  `.meta`-less folder's whole subtree stays out of the graph until
  the chain is curated. (Reserved folders are the one exception.
  `_literature/` and `_videos/` stand by convention, not by
  `.meta`: each is an attribute of its parent, registered from the
  parent's own content.) A node's id is its path from the entry folder. A folder
  containing subfolders is a *direction*; a leaf folder is an
  *atomic unit*. Depth is meaning, not kind, so branches may be
  unequally deep.
- **`.meta`** (in any node folder) holds everything the node says:
  - **front matter**: machine metadata, with exactly two keys.
    `id` is the node's **stable, project-unique handle**; it does
    not change when folders are renamed. `hide` is optional and
    defaults to false; `hide: true` suppresses the tree edge to the
    node. Any other key warns at crawl: everything else belongs in
    the body.
  - **the body**: markdown, the whole story. The **first `#` line
    is the display title**, always; no override exists (folder
    names are slugs, not names). A node whose document carries
    none is broken, and the crawl says so loudly. The text after
    it **is the summary**: one sentence, a paragraph, or a full
    document with headings and links, whatever the topic needs.
    The webapp shows this file as the node's content.
- **`node.json`** (optional machine metadata, with the same two
  keys as the front matter, as JSON):
  ```json
  { "doc": "record.md", "hide": false }
  ```
  `doc` overrides which file is inlined as the node's content
  (default: `.meta`, else the first `.md`).
- **Declared file-nodes** (optional): in `GRAPH.json`, a `nodes`
  entry keyed by a *file* path makes that file a node of its own
  (for flat record collections); its parent is the containing
  folder. The whole file text is its content.
- Every file of every folder stays listed on its node. Metadata
  never drops a file.

## Node kinds

Every node carries a registered structural `kind` (`root`,
`direction`, `literature`, `video`, `note`, …). Kinds are registered once:
as concrete `Node` subclasses in the crawler (`@register`), and in
a presentation registry in the webapp (`core/kinds.js`). Coloring,
filtering and alternate views read the kind registry instead of
hard-coding per project.

## Reserved folders

A folder whose name begins with `_` is **framework-named**, not a
topic direction. Each reserved name has one registered meaning:

- **`_literature/`** holds the background literature for its
  containing node, **BibTeX-first**: `references.bib` is the
  database (one standard entry per work), and each entry
  automatically becomes a **literature node** (title = entry
  title). An optional sibling `<key>.md` holds your notes (it
  becomes the node's content; its first paragraph is the node's
  descriptor). An optional `<key>.pdf` rides along in the file
  list; otherwise the PDF is retrieved from the entry's `url`
  (arXiv pdf links are derived automatically). Without a note, the
  public **abstract is crawled** (arXiv API, cached in `.cache/`).
  Each entry may carry `references = {key, …}`, the keys of other
  works it builds on. The crawler draws `cites` edges between works
  that are both present, and keys resolve project-wide, so papers
  can cite across topics. Adding a paper to the graph means adding
  an entry.
- **`_videos/`** holds curated videos for its containing node:
  `videos.json` is the database (a JSON list, one object per
  recording), and each entry automatically becomes a **video
  node**. Entry fields: `key` (the recording's project-wide id,
  required), and the optional `title`, `url` (the source; YouTube
  and Vimeo play embedded in the pane, any other `url` links
  out), `speaker`, `year`, `duration`. An optional sibling
  `<key>.md` holds the note (its body is the video's summary; its
  first heading is dropped). An optional local `<key>.mp4`,
  `<key>.webm` or `<key>.m4v` is copied into the build and plays
  in the built-in player. For a YouTube entry, whatever the
  curator leaves out is filled from the video's public card
  (fetched once, cached in `.cache/`): an absent `speaker`
  becomes the channel's name, an absent `title` the video's own,
  and without a note the video's description becomes the summary.
  An explicit field always wins over the crawled one. Adding a
  video to the graph means adding an entry.

- **`_notes/`** holds the reader's own pages for the containing
  node. A note is a `<key>.pdf` or `<key>.png/.jpg/.jpeg/.webp`
  page, or a `<key>.excalidraw` scene (the canvas's own document,
  close to Excalidraw's format; an optional `page` object says
  the sheet's size, A3 when absent). An optional `<key>.md` is the
  transcription: the node's text, and what the search reads. An
  optional `notes.json` list may add titles and dates
  (`{"key": "...", "title": "...", "date": "..."}`); a file's
  date is used when none is given. Dropping a file into the
  folder is adding a note; no index is required. The build copies
  each page into `data/notes/`.

## Edges

- **`contains`** is automatic: parent → child, one per tree
  relation.
- **`.meta` front matter** (optional machine metadata): a node may
  declare machine metadata at the top of its `.meta`:
  ```markdown
  ---
  id: coarse-gluing-invariants
  ---
  # Coarse gluing invariants
  …prose…
  ```
  `id` is the node's **stable, project-unique handle**; it does not
  change when folders are renamed. Merge order: convention <
  `node.json` < `.meta` front matter < `GRAPH.json`.
- **`.edges`** (optional, inside any node folder) holds the node's
  declared relations as a JSON list of
  `{"to": "<target>", "type": "...", "note": "..."}`.
  This is how dependencies on other families or nodes are expressed
  (there are no symbolic links): each entry becomes a typed graph
  edge. Targets are addressed by **`"@id"`**, the stable reference
  (recommended: it survives renames, and it may be written before
  the target exists, in which case the edge stays dormant and warns
  until the target declares that id), or by an entry-relative path
  as a quick local reference.
- **`GRAPH.json` `edges`** use the same shape, plus `from`. This is
  where family overlaps live.
- Edge endpoints must exist (a folder or a declared file-node); the
  crawler reports dangling edges instead of guessing.
- **`cites`** is automatic: it comes from the bib `references`
  fields of `_literature` entries (work → work, keys resolving
  project-wide). Prose never makes edges. A referenced related work
  must be materialized in `_literature/` (containment binds it to
  its node); declared relations beyond that go through `.edges`
  (works are addressable by their `@bibkey` uid).

### Suggested edge vocabulary

`informs` · `answers` · `asks` · `amends` · `contradicts` ·
`supersedes` · `reuses` · `limits` · `follows` · `same-family` ·
`also-in`

Types are free strings, and the crawler passes any word through,
but a fixed list keeps the graph's semantics consistent. Every edge
lives in its **source's** `.edges` and reads
**source → type → target**:

- `informs`: the target shaped the source; knowledge flow.
  *seq2seq-alignment → attention*: attention was born from it.
- `supersedes`: the target replaced the source.
  *transformers → recurrent-networks*.
- `reuses`: the source borrows the target's technique.
- `follows`: the source directly extends the target; lineage,
  gentler than `supersedes`.
- `answers`: the target answers the question this node poses.
- `asks`: the source raises the question the target addresses.
- `amends`: the target corrects or improves the source.
- `contradicts`: the target's findings conflict with the source's.
- `limits`: the source bounds the target's applicability, marking
  where it stops working.
- `same-family`: kinship; the two belong to one lineage.
- `also-in`: the ONE inversion, read as *target is also in
  source*. The edge lives in the additional parent's `.edges`: the
  parent that wants the child declares it, and the child's folder
  never needs to know (see below).

### A node with several homes

A topic that belongs under several parents keeps ONE home in the
folder tree, under its main parent, and declares the additional
memberships from each other parent's `.edges`:

```json
[{"to": "@transformers", "type": "also-in",
  "note": "a core NLP architecture, not just an architecture"}]
```

The webapp draws these as faint dashed links (the node itself
appears once, under its main parent), the pane lists them among the
node's connections, and

```sh
uv run reach <project> --tree
```

prints the whole graph as a tree with every declared membership
merged in. The node shows up under each additional parent as
`name*`, meaning *its contents live elsewhere, but it belongs here
too*. Use the tree view when deciding where a new node's home
should be.

### Prose carries domain; structure carries process

The working texts (`.meta` bodies) speak **only the domain's
language**: what the topic is, what is known, and what it means.
Everything procedural (file locations, handles, visibility) lives
in the structure: reserved folders, node kinds, `.edges`, and the
front matter (`id`, `hide`). Prose never talks protocol, because
the convention already knows.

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
    "computational-geometry/some-hypothesis": { "doc": "notes.md" },
    "records/H040.md": {}
  },
  "edges": [
    {"from": "records/H040.md", "to": "computational-geometry/some-hypothesis",
     "type": "informs", "note": ""}
  ]
}
```

`meta.startCollapsed` lists entry-relative folder paths whose
subtrees the webapp starts folded (a double-click, or any navigation
into them, expands them). It is optional; use it when a branch holds
so many leaf nodes that the opening view would be noisy.

## Crawler output

`crawler.py <project> -o <webapp-dir>` walks the entry folder and
writes `webapp/data/graph.json` (the document) and
`webapp/data/graph-data.js` (the same document embedded as
JavaScript, so the app also works from `file://`). Node ids are
entry-relative paths; "." is the root node.

## Design rules

1. The tree gives each node ONE home; overlaps are cross-edges.
2. Index files are strictly additive: they refine, never replace
   content, and every file stays reachable on its node.
3. The crawler reports dangling edges instead of guessing.
4. A project with only an entry folder carrying `.meta` still
   renders (one node).
5. A folder without `.meta` is not part of the graph, whether empty
   or not; it appears when its chain is curated.
