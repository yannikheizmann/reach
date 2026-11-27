---
name: reach-author
description: Use when structuring a topic or research field as a reach project (the `_reach/` folder protocol) so it compiles into the reach graph webapp — explaining a topic, summarizing a research field, or running research within the same structure. Covers the layout, node (`.meta`), literature, relation and prose conventions, the optional research-workflow layer (statuses, experiments, claims), and the verification loop against the compiler and the reach_check MCP tool.
---

# The reach project protocol

reach represents a topic as a **folder tree**. The compiler
(`uv run reach <project> -o <webapp>`) renders the tree into an
interactive graph webapp. The tree is the entire research
structure: an agent writes it as it works, and the webapp lets
a human understand and debug the topic.

Every convention below is functional — part of the webapp reads
it. A node's title is truncated in the view; the `.meta` body
is what appears on hover; a dangling edge renders as a loose
end. The conventions therefore optimize for the rendered graph
a human navigates.

Reference documents in the repo: `FORMAT.md` is the concise
public spec; `SPEC-NOTES.md` is the decision log (the authority
on intent).

## Layout

```
<project>/
  GOAL.md        project charter — history, operating rules.
                 Shown via ★ in the webapp. Not a node.
  _reach/        the entry folder (reserved name): the graph
                 lives here; everything next to it is project
                 context, not graph.
    .meta        the root node: the topic / the broad
                 question, a few sentences.
    <family>/    one folder per major field of the topic
      .meta      every node folder carries one (see below)
      _literature/  works relevant at this node's level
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
  several parents keeps ONE home — its main parent's folder —
  and each other parent declares
  `{"to": "@id", "type": "also-in"}` in its `.edges`: the node
  appears once in the graph (under its home), faintly linked to
  its other parents, which the pane lists as typed connections.
- Before placing a new node — or whenever the merged structure
  is unclear — run `uv run reach <project> --tree`: the whole
  graph as one tree, with every declared edge merged in
  (`name*` = the node's contents live elsewhere, but it belongs
  here too). Never duplicate a folder to express a second home.
- Folders containing only `.gitkeep` are scaffold and
  invisible; a node exists when its folder carries content.
- Literature granularity follows depth: survey-grade works at
  family level, the defining specific papers at subfield
  level.

## `.meta` — node metadata and description

Every node folder carries a `.meta`: front matter (machine
metadata) followed by markdown (the human description):

```markdown
---
id: coarse-gluing-invariants
---
# Coarse gluing invariants
Two to five sentences: what this field/question is, and
optionally how it relates to the root topic.
```

- The first `# heading` is the **display title** — the string
  the webapp shows on the node. Keep it precise and under ~60
  characters; longer titles are truncated in the view. The
  title may differ from the folder name.
- The body below the heading is the **abstract** — what shows
  on hover and opens the detail view. Write it for every node;
  a node without a body renders without content.
- **Folder names are slugs**: `kebab-case`, short, stable,
  human-meaningful (`coarse-separation-baseline`, not
  `exp-029` and not `h019-flat-expansion-spline-normal-form`).
  The slug is the identity; the title is the human meaning.
- `id` (front matter) is a stable, project-unique handle that
  survives renames; `.edges` refer to it as `@id`.
- `.meta` stays thin (a few sentences). An optional `.summary`
  per node carries the extensive synthesis. Results are never
  copied upward — the viewer aggregates by traversal.

## `_literature/` — the literature bundle

`references.bib` is the canonical database; one standard entry
per work; each entry automatically becomes a literature node.

- The bundle must cover the field the node represents: collect
  the defining works and the surveys of that level. The
  rendered graph shows the collection as the field — gaps are
  not visible to the reader.
- Entries come from official sources (publisher export,
  arXiv, DBLP, Zotero) and are checked for completeness:
  `author`, `title`, `year` always; for public works also the
  venue (`journal`/`booktitle`/`howpublished`) and a `url` or
  `doi`.
- Bib keys are the works' permanent, project-wide ids; make
  them meaningful (`kahlert-chua-2025-jump-sheaf`), not
  `smith2004b`.
- `<key>.md` — optional note: first heading = title, first
  paragraph = the descriptor shown under it; the whole note is
  the node's content. Without a note, the public abstract is
  fetched (arXiv API, cached in `.cache/`; the cache is
  framework-owned — do not edit).
- `<key>.pdf` — optional attachment, listed in the node's
  files. Without it, the PDF is fetched from the entry's
  `url` (arXiv pdf links are derived automatically). If no
  public copy exists, place the pdf manually.
- Each entry may carry `references = {key, …}` — the keys of
  works it builds on. Keys resolve project-wide; edges are
  drawn only between works both present.
- Every work mentioned in prose is materialized as an entry;
  prose does not create edges.

## `.edges` — declared relations

A JSON list inside any node folder. Relations are declared,
never expressed as symlinks:

```json
[{"to": "@exp-coarse-separation", "type": "tested-by", "note": ""}]
```

- Targets: `"@id"` (may be written before the target exists —
  the edge stays dormant until the id appears) or an
  entry-relative path.
- Family overlaps live in `GRAPH.json` `edges` (same shape,
  plus `from`).
- Vocabulary: `records · tested-by · informs · answers · asks ·
  amends · contradicts · supersedes · reuses · limits ·
  follows · same-family · also-in` (`also-in`: an additional
  PARENT — the edge's source claims the target as its child;
  the target keeps its one folder home).
- Work-level `type` (inside experiments/claims only):
  `hypothesis · test · experiment · finding · idea ·
  open-question · limitation · note · record · tool`.
  Research nodes carry no `type`; their kind is derived from
  the structure.

## Prose and structure

Working texts (`.meta`, `.summary`) contain only domain
language. Structural facts — locations, kinds, statuses,
relations, provenance — live in the structure: reserved
folders, front matter, `.edges`. Prose does not reference
files, folders, or conventions ("see `.summary`", "in
`_experiments/`", file lists, experiment-ID pointers); the
format already defines them.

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

```sh
uv run reach <project> -o webapp      # compile; ZERO warnings
uv run python tools/ids.py <project>  # id drift / dormant audit
```

MCP tools (prefer when tool access exists):

- `reach_check` — the same compile plus the readability lint:
  titles, abstracts, slugs, prose hygiene, BibTeX
  completeness. `research=true` additionally audits
  status/origin discipline.
- `reach_literature_pdfs` — per entry: PDF attached locally /
  fetchable from the bib entry / manual placement needed.
- `reach_graph_overview` — families, node/status census,
  frontier, dangling edges.

Then inspect the rendered webapp: truncated titles, empty
hover panes, dangling strands, and incomplete literature
bundles are all visible in the rendering.

## Research workflow (optional)

The above represents existing knowledge. When the task includes
*running new research* on top of that representation, the
graph additionally tracks the live process via the following
conventions. Field-representation projects omit this section
entirely.

**`status`** — the live workflow state, one of exactly:
`scouting · probing · registered · in-flight · landed · closed
· parked · superseded · user-gated · dormant`.
All nuance lives in the prose. Unknown values warn at crawl.

**`origin`** — where research comes from:
`established` (a pre-existing field; takes only `scouting ·
probing · dormant`) or `novel` (a line the agent itself opened,
with evidence; the only place claim-states `registered ·
in-flight · landed · closed` may appear).

**Working rule:** never work *inside* an established node.
However incremental the contribution, open a new sub-node
(`origin: novel`) nested under the established context, with
the prior works in its `_literature` and the build-on relations
in `.edges`. Keep statuses live as work moves; closed and
refuted directions stay in the tree with honest statuses
(negative results are results).

**`_experiments/`** — one subfolder per experiment:

```
.meta       ¶1 what was tested, ¶2 the results in short
GOAL.md     the frozen goal formulation (dated layers only)
CONTEXT.md  what is known going in — frozen at start
LOG.md      the dated log of tests/results, gates, adjudication
_code/      executables
_output/    the output data — several files when big; the
            interpretation lives in the .md layer, never here
```

Unused slots don't exist; extra files ride along. An experiment
folder containing its own `_experiments/` is a group: shared
`_code/` at group level, children are the instantiations.

**`_claims/`** — one subfolder per claim. Its `.meta` body is
the claim statement, formal, frozen at registration. Front
matter: `id`, `title`, `status` — no `type`, no `origin`, no
open questions (those live on the research node that still has
them). `proof.md` / Lean sources in `_code/` / corroboration
in `_output/` ride along. Evidence is declared: the claim's
`.edges` point at its experiments (`tested-by`); the reverse
direction is not used.
