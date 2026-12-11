# Authoring a project

This guide describes how to write a project that reach can compile.
[FORMAT.md](https://github.com/yannikheizmann/reach/blob/main/FORMAT.md)
is the concise specification. Agents follow the same rules through
the `reach-author` skill.

A project is a folder tree of plain Markdown: one folder per topic,
each with a `.meta` file that describes it. reach compiles the tree
into a graph of rings, where each ring is one level more specific.
The format makes no assumptions about the subject.

## Compiling

```sh
uv run reach my-topic -o webapp
```

The compile writes the graph into `webapp/` and prints warnings for
everything it could not use. A project with no warnings is complete.

To open the result in a browser, add `--serve`; the graph is then
served at `http://127.0.0.1:8734`. To print the graph as an indented
outline instead, add `--tree`.

## Project structure

<video src="assets/demo/clips/structure.mp4" poster="assets/demo/clips/structure.png" autoplay loop muted playsinline aria-label="The rail lists the example project as an outline; expanding Architectures and Transformers and selecting Attention."></video>

The rail on the left lists the topics of the example project,
[`examples/deep-learning`](https://github.com/yannikheizmann/reach/tree/main/examples/deep-learning),
in the same nesting as its folders.

- `_reach/` is the entry folder. Its `.meta` describes the root
  node: the broad question of the project. Everything the graph
  shows lives inside `_reach/`.
- `GOAL.md` next to it is the project charter. It gives context to
  authors and agents and is not drawn.
- A folder is a node only if it contains a `.meta` file. A folder
  without one is ignored, together with everything below it.
- The first level below `_reach/` holds the main subfields, called
  families. Each family can nest topics to any depth.
- Organize by topic, not by document type. All material about a
  topic belongs in that topic's folder.

## The .meta file

This is `attention/.meta` from the example project:

```markdown
---
id: attention
---
# Attention

Attention computes a weighted average of values, with weights given by how well each key matches a query: $\mathrm{Attention}(Q,K,V) = \mathrm{softmax}(QK^\top/\sqrt{d})\,V$. It was introduced to let a translation model look back at the relevant source words instead of compressing the sentence into one vector.
```

The webapp shows it like this:

<video src="assets/demo/clips/meta.mp4" poster="assets/demo/clips/meta.png" autoplay loop muted playsinline aria-label="Selecting Architectures, Transformers and Attention; the pane shows Attention's title and its summary with the typeset formula."></video>

- The front matter holds exactly two keys: `id`, the node's stable
  and project-unique handle, and the optional `hide: true`. Any
  other key produces a warning.
- The first `#` line is the node's title. A `.meta` without one
  produces a warning, and the node has no name in the graph.
- Everything below the title is the summary. It can be a sentence or
  a full document with headings, links, tables and math. The webapp
  shows it on hover and in the pane; the MCP tools return it as the
  node's content.

### Folder names

Folder names are slugs: `coarse-separation-baseline`, not
`Coarse Separation Baseline`. The folder name forms the node's path;
the `#` line is its display title. When a folder is renamed, its
`id` keeps every reference to it intact.

## Literature

A node folder may contain a `_literature/` folder. Its
`references.bib` holds one BibTeX entry per work, and each entry
becomes a paper node.

```bibtex
@article{schori-1976-infinite-loop,
  title   = {Infinite loop spaces},
  author  = {Schori, R.},
  year    = {1976},
  journal = {Annals of Mathematics},
  url     = {https://arxiv.org/abs/...}
}
```

- Take entries from official sources such as publisher exports,
  arXiv, DBLP or Zotero. Include `author`, `title` and `year`, and a
  venue and a `url` or `doi` where available.
- Use a descriptive key, such as `schori-1976-infinite-loop`. The
  key is the paper's id across the project.
- `<key>.md` is an optional note on the work. Its first `#` line
  becomes the paper's title in the graph.
- `<key>.pdf` attaches a local PDF. Without one, reach fetches the
  PDF from the entry's `url` where possible.
- Without a note, reach fetches the public abstract and caches it in
  `.cache/`. Do not edit the cache.
- A `references = {other-key, ...}` field lists works the entry
  builds on. When both are in the project, reach draws a `cites`
  relation between them.

Place surveys that define a family at the family level, and specific
papers at the topic they belong to.

A topic's literature opens as a graph of its papers, grouped by
topic, with citations drawn between them. A paper's page shows the
entry's title, authors and abstract, and the PDF when one is
available:

<video src="assets/demo/clips/literature.mp4" poster="assets/demo/clips/literature.png" autoplay loop muted playsinline aria-label="Convolutional Networks' literature graph: papers grouped by topic with citations between them; clicking U-Net opens its page with authors, abstract and PDF."></video>

## Videos

A node folder may contain a `_videos/` folder. Its `videos.json`
holds one entry per recording, and each entry becomes a video node.

```json
[
  {
    "key": "sanderson-2016-vectors",
    "title": "Vectors | Chapter 1, Essence of linear algebra",
    "url": "https://www.youtube.com/watch?v=fNk_zzaMoSs",
    "speaker": "Grant Sanderson",
    "year": 2016
  }
]
```

- Use a descriptive key. The key is the video's id across the
  project.
- `url` is the source. YouTube and Vimeo links play inside the
  pane through the platform's own player; any other `url` shows as
  a link to the source.
- `<key>.mp4`, `<key>.webm` or `<key>.m4v` attaches a local video.
  reach copies it into the build, and the built-in player plays it,
  offline where the build is offline.
- `<key>.md` is an optional note. Its body becomes the video's
  summary; its first `#` line only names the file and is dropped.
- `speaker`, `year` and `duration` are optional display fields.
- Follow the source's license. Keep the attribution in the note, as
  [`examples/linear-algebra`](https://github.com/yannikheizmann/reach/tree/main/examples/linear-algebra)
  does for its local film.

Place a curation with the topic it teaches, as you would place
literature; a topic may carry both `_literature/` and `_videos/`.
A topic's videos open as its watchlist, and each row leads to the
video's own page with the player, the speaker and the note. Videos
are optional per topic, exactly as literature is.

<video src="assets/demo/clips/videos.mp4" poster="assets/demo/clips/videos.png" autoplay loop muted playsinline aria-label="Backpropagation's videos as a graph: three recordings on a ring, two of them under their speaker's bracket; clicking one opens its page with the speaker, the note and the embedded player."></video>

## Notes

Notes hold the reader's own pages beside a topic: handwritten
pages photographed on a tablet, exports from a note app, or
scenes drawn in reach itself.

- `_notes/` is the reserved folder. A page is `<key>.pdf` or
  `<key>.png/.jpg/.webp`; a scene is `<key>.excalidraw`. An
  optional `<key>.md` carries the transcription, which is the
  page's searchable text.
- Write no index at all and every file still registers as a
  page. `notes.json` adds titles and dates when a file name is
  not enough.
- Everything that exports PDF imports unchanged, so a GoodNotes
  or Notability notebook arrives page by page (multi-page exports
  open in the in-app reader). Pages arrive through the folder
  and the agent tools: drop the file into `_notes/`, or hand it
  to `reach_note_import`. The webapp shows the shelf and the
  pages; it does not create content yet. A page photographed on
  a tablet reaches the folder the same way (share it into the
  project, or have an agent file it); the serve becomes
  network-reachable with `--host 0.0.0.0` when a tool posts from
  another device.
- A scene opens as an A3 page: the sheet with its drawing,
  fitted to the pane, pannable and zoomable. The document is
  Excalidraw's element JSON (with an optional page size; A3
  until another is asked for), so a scene round-trips through
  that format, and an agent draws into it with
  `reach_note_draw`.
- Agents work the same pages: `reach_notes` lists them,
  `reach_note_import` files one with a transcription,
  `reach_note_new` and `reach_note_draw` make and fill a scene,
  and `reach_note_page` returns a page as an image for a model
  that can see.

Notes are the reader's material, not the project's argument: a
page never carries an edge and never grades the project. Its
transcription joins the search like any other text.

## Relations

Each node has one place in the tree. Relations to nodes in other
branches are declared in an `.edges` file in the node's folder:

```json
[{"to": "@seq2seq-alignment", "type": "informs",
  "note": "attention was introduced as an alignment fix for seq2seq"}]
```

- `@id` refers to a node's stable id, so the relation survives
  renames. A target that does not exist yet stays dormant and
  produces a warning until it appears. A relative path also works.
- A relation is stored in its source's `.edges` and reads
  *source → type → target*.

Selecting a node shows its relations as arcs:

<video src="assets/demo/clips/relations.mp4" poster="assets/demo/clips/relations.png" autoplay loop muted playsinline aria-label="Selecting Convolutional Networks shows arcs to the topics that declare relations to it, such as Deep Q-Networks."></video>

| Type | Meaning |
|---|---|
| `informs` | the target shaped the source |
| `follows` | the source directly extends the target |
| `supersedes` | the target replaced the source |
| `reuses` | the source borrows the target's technique |
| `answers` | the target answers the question the source poses |
| `asks` | the source raises the question the target addresses |
| `amends` | the target corrects or improves the source |
| `contradicts` | the target's findings conflict with the source's |
| `limits` | the source bounds where the target applies |
| `same-family` | both belong to one lineage |
| `also-in` | the target also belongs under the source (see below) |

A topic that belongs under several parents keeps one folder under
its main parent. Each other parent declares it with `also-in`:

```json
[{"to": "@transformers", "type": "also-in",
  "note": "the defining NLP architecture"}]
```

The graph shows the node once, linked to its other parents.
`--tree` lists it under each parent, marked `name*`.

## GRAPH.json

An optional file at the project root for settings that concern the
whole project:

```json
{
  "meta": {
    "title": "Optional project title override",
    "subtitle": "Optional subtitle",
    "ignore": ["logs", "scratch"],
    "startCollapsed": ["a-family/a-heavy-branch"]
  },
  "nodes": {
    "records/H040.md": {}
  },
  "edges": [
    {"from": "records/H040.md", "to": "@h019", "type": "informs"}
  ]
}
```

- `meta.startCollapsed` lists folders, relative to `_reach/`, whose
  subtrees start folded in the webapp.
- A `nodes` entry keyed by a file path makes that file a node of its
  own, for collections of `.md` files without a folder each.
- `edges` uses the `.edges` format plus a `from` field.

## Warnings

Each warning names its node and the fix. The most common:

| Warning | Fix |
|---|---|
| `no display title` | add a `#` line to the `.meta` |
| `.meta front matter carries status, title` | remove every key except `id` and `hide` |
| `id drift: <path> declares id "x"` | the folder name and the `id` have diverged; align them |
| `dangling: <edge>` | the target `@id` does not exist yet |

`tools/ids.py` reports id drift and dormant relation targets:

```sh
uv run python tools/ids.py my-topic
```

With `watch` as a second argument, it reports moves and renames
while you work.

## Writing node bodies

The body describes the subject in its own terms. It does not
describe the project format, list folders, or point to `.edges`;
the graph already shows the structure. A good body states:

- what the topic is, in its first sentence;
- what is established and what is open;
- how it relates to its neighbors.

A reader who knows nothing about the topic should understand the
node from its body alone.
