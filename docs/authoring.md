# Authoring a reach project

*The human guide to writing a project reach can render. `FORMAT.md`
is the concise specification; this page is the long walk through
it — how to think, how to write, and how the compile answers back.
The agent version of this page is the `reach-author` skill: the
same protocol, written as instructions.*

reach turns a folder tree into the picture of a topic. You write
plain markdown — a folder per topic, a small `.meta` file per
folder saying what the topic is — and reach compiles the tree into
an interactive graph: rings of subfields, the papers behind them,
and the cross-references that make the topic a web and not a tree.
The structure is self-similar — every subtopic is a complete
branch again, the same shape all the way down — because that is
what a research field is, and the structure is the part of a field
a human can hold when the field itself grows faster than anyone
can read it. Nothing is hardcoded about your field: the format is
the same for splines, for Roman history, for whatever you are
structuring.

The loop is one line:

```sh
uv run reach <project> -o webapp     # compile
uv run reach <project> -o webapp --serve   # compile + open (:8734)
```

The compile prints **warnings**, and the warnings are the deal:
they tell you exactly what the graph could not use. An empty
warning list is a finished project.

---

## The shape of a project

```
my-topic/
  GOAL.md          the charter: what this project is about, in
                   your own words. Project context — not a node.
  _reach/          THE entry folder. Everything reach renders
                   lives inside it; everything beside it is yours.
    .meta          the root node: the broad question itself.
    <family>/      one folder per big subfield of the topic.
      .meta
      _literature/
      <subtopic>/
        .meta
        ...
```

- **The project is the folder tree.** You never register anything:
  a folder *is* a node the moment it carries a `.meta`. Without
  one it does not exist — and neither does anything under it,
  which is deliberate: an uncurated branch stays out of the
  picture until you curate it.
- **Organize by topic, not by document kind.** A "summaries"
  folder next to a "notes" folder hides exactly the structure the
  graph draws. Everything about a topic lives in its topic folder.
- **Depth is meaning.** Each ring is one level of specificity;
  branches may be as deep or shallow as the field needs.

## `.meta` — the node's whole voice

One file per folder, and the protocol is small enough to hold in
your head:

```markdown
---
id: coarse-gluing-invariants
---
# Coarse gluing invariants

Two sentences or two pages — whatever the topic needs. What the
field is, what is known, what it connects to. Full markdown:
headings, links, tables, math.
```

- **Front matter carries exactly two keys**: `id` — the node's
  stable, project-unique handle — and the optional `hide: true`.
  Any other key warns at compile; there is nothing else to say in
  front matter.
- **The first `#` line is the display title.** Always. There is no
  way to override it, and a node whose `.meta` has no `#` line
  warns loudly at compile — that warning means *the node has no
  name in the picture*.
- **The text under the heading is the summary.** One sentence or a
  whole document, with headings and everything a `.md` may carry.
  This is what the webapp shows on hover, in the pane, and what
  the agent tools return as the node's content.

### Folder names are slugs

`coarse-separation-baseline`, not `Coarse Separation Baseline`,
not `exp-029`. The folder name is the machine identity (it forms
the node's path); the `#` heading is the human meaning. Rename a
folder and the `id` keeps every cross-reference alive.

## `_literature/` — the papers behind a node

Any node folder may carry a `_literature/` subfolder, and inside
it `references.bib` is the database: one standard BibTeX entry per
work, and **each entry automatically becomes a node** in the
graph.

```bibtex
@article{schori-1976-infinite-loop,
  title   = {Infinite loop spaces},
  author  = {Schori, R.},
  year    = {1976},
  journal = {Annals of Mathematics},
  url     = {https://arxiv.org/abs/...}
}
```

- Take entries from official sources (publisher export, arXiv,
  DBLP, Zotero) and keep them complete: `author`, `title`, `year`
  always; venue and a `url` or `doi` where public.
- Make the **bib key meaningful** — it is the paper's permanent,
  project-wide id: `schori-1976-infinite-loop`, not `schori76b`.
- Optional `<key>.md`: your note on the work. Its first `#` line
  is the paper node's title in the graph; the note becomes its
  content.
- Optional `<key>.pdf`: attaches locally. Without it, reach
  fetches the pdf from the entry's `url` when it can (arXiv
  links are derived automatically).
- No note? The public **abstract is fetched** (arXiv API, cached
  in `.cache/` — the cache is framework-owned, do not edit it).
- An entry may carry `references = {other-key, ...}` — the keys
  of works it builds on. When both ends are in the project, reach
  draws a `cites` edge, across topics if need be.

Literature granularity follows depth: the surveys that define a
family sit at family level; the specific defining papers sit at
the deep subtopic they belong to.

## `.edges` — declared relations

The tree gives each node one home; the interesting overlaps are
*declared*, as a small JSON file inside the node's folder:

```json
[{"to": "@seq2seq-alignment", "type": "informs",
  "note": "attention was born as seq2seq's alignment fix"}]
```

- **`"@id"` addresses the stable handle** — the edge survives any
  rename. You may even write an edge to an `@id` that does not
  exist yet: it stays dormant (and warns) until the target
  appears. A path also works as a quick local reference.
- Every edge lives in its **source's** `.edges` and reads
  *source → type → target*.
- The suggested vocabulary, kept small on purpose:

  | type | reads as |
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
  | `same-family` | kinship: one lineage |
  | `also-in` | the one inversion — see below |

- **A topic with several homes** keeps ONE folder (its main
  parent) and each other parent declares it:

  ```json
  [{"to": "@transformers", "type": "also-in",
    "note": "the defining NLP architecture, not just an architecture"}]
  ```

  In the graph the node appears once, faintly linked to its other
  parents; `reach --tree` shows it under each parent as `name*`.

## `GRAPH.json` — the project-level index

Optional, at the project root, for what belongs to the whole
project rather than one node:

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

- `meta.startCollapsed`: entry-relative folder paths whose subtrees
  the webapp opens folded — for branches so heavy they would
  crowd the first view. Navigation into them expands.
- A `nodes` entry keyed by a **file path** makes that file a node
  of its own — for flat `.md` collections that don't want a
  folder per item.
- `edges` is the same shape as `.edges` plus `from` — where family
  overlaps live.

## The compile is the gate

```sh
uv run reach my-topic -o webapp --tree   # the graph as a tree, memberships merged
uv run reach my-topic -o webapp          # compile; warnings are the to-do list
uv run reach my-topic -o webapp --serve  # compile + the viewer on :8734
```

The warnings name their node and their fix:

- `no display title — the first # line of .meta is the node's
  title; write one`
- `.meta front matter carries status, title — front matter is id
  and hide only` (delete the stray keys; the body is the voice)
- `id drift: <path> declares id "x" — folder name and id have
  diverged`
- `dangling: <edge>` (an `@id` that nothing declares yet)

Node identity maintenance: `uv run python tools/ids.py <project>`
reports id drift and dormant `@id` targets; `... watch` audits
moves and renames live while you work.

## What a good node body contains

The body is prose — the domain's language only. It never talks
protocol (no "see the `.edges` file", no folder listings); the
graph already knows the structure. What earns its place:

- what the topic *is*, in one opening breath;
- what is known / established, and what is open;
- how it relates to its neighbors, in words.

Aim for the hover card test: a reader who knows nothing should
get the point of the node from its body alone.

## A minimal complete example

```
reachable-sets/
  GOAL.md
  _reach/
    .meta                     "# Reachable sets — the topic
                              in one file: the broad question"
    metric-geometry/
      .meta                   "# Metric Geometry"
      _literature/
        references.bib
      coarse-embeddings/
        .meta                 "# Coarse Embeddings"
        .edges                [{"to": "@expander-graphs", ...}]
    graph-theory/
      .meta                   "# Graph Theory"
      expander-graphs/
        .meta                 "# Expander Graphs"
```

Compile it, open it, and every warning that remains is the next
thing to write.
