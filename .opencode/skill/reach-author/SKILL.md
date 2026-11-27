---
name: reach-author
description: Use when creating or extending a research project in the reach protocol (the `_reach/` folder structure) — working through a topic, summarizing a research field, or running research so it compiles cleanly into the reach knowledge graph. Covers node, literature, experiment and claim conventions, the implicit rules the compiler cannot check (titles, abstracts, bib hygiene), and the conformance-verification loop.
---

# Authoring a reach research project

A reach project is a folder tree. The compiler (`uv run reach
<project> -o <webapp>`) turns it into a traversable graph; the
folder tree IS the research structure. Every convention below
exists because something in the graph reads it — break one and a
piece of the app goes blind, not the whole build.

The authoritative specs live in the repo: `FORMAT.md` (the
concise public spec) and `SPEC-NOTES.md` (the decision log —
D1…D25 — which is the authority on *why*).

## The shape (memorize this)

```
<project>/
  GOAL.md        project charter — history, operating rules.
                 Shown via ★ in the app. NOT a node.
  _reach/        THE entry folder: everything of the graph lives
    .meta       the root node — what the ROOT says: the broad
                 question / research goal, a few sentences.
    <family>/    one folder per big research field ("family").
      .meta      every node has one (see below)
      _literature/  the works relevant AT THIS LEVEL
      _experiments/ the agent's own work for THIS node
      _claims/      what THIS node can now claim
      <subfield>/  recursion: the SAME kind of node again,
                   nested arbitrarily deep
```

Organize by research structure, never by document kind. A
hypothesis folder holds its record, tests and experiments
together. A folder "experiments" holding all experiments hides
exactly the structure the graph exists to show. Material shared
across families belongs in its own branch, connected by typed
cross-edges.

`.gitkeep`-only folders are scaffold, invisible. Content makes
nodes.

## `.meta` — the one file every node carries

Front matter (machine) + body (human), one file:

```markdown
---
id: coarse-gluing-invariants
origin: novel
status: probing
---
# Coarse gluing invariants
Two to five sentences: what this field/question is, and —
optionally — how it sits against the root goal. High-level, the
domain's own language.
```

- **First `# heading` = the display title.** It is what the
  graph shows on the node. Precise and human — it may differ
  freely from the folder slug. Keep it under ~60 characters:
  the node must stay readable on the ring.
- **The body is the abstract.** It is what shows on hover and
  opens the detail view. A node without a body is invisible in
  substance — always write it, a few sentences are enough.
- **Folder names are slugs, not names**: `kebab-case`, short,
  stable, human-meaningful (`coarse-separation-baseline`, not
  `exp-029` and not `h019-flat-expansion-spline-normal-form` —
  slugs are identities; make them recognizable).
- `id` (front matter) is the stable, project-unique handle —
  it survives renames; `.edges` refer to it as `@id`.
- Merge order: convention < `node.json` < `.meta` front matter
  < `GRAPH.json`.

## The two enums

**`status`** — the agent's live workflow state, one of exactly:

`scouting · probing · registered · in-flight · landed · closed
· parked · superseded · user-gated · dormant`

All nuance lives in the prose. Unknown values warn at crawl.

**`origin`** — where the research comes from:

- `established` — a pre-existing field the agent works within.
  Takes only the live context states: `scouting · probing ·
  dormant`.
- `novel` — a line the agent itself opened, with evidence.
  The only place claim-states (`registered · in-flight ·
  landed · closed`) may appear.

**The working rule:** the agent never works *inside* an
established node. However incremental the own contribution, it
always opens a NEW sub-node (`origin: novel`) nested under the
established context, with the prior works in its `_literature`
and the build-on relations in `.edges`.

## `.edges` — declared relations (no symlinks, ever)

A JSON list inside any node folder:

```json
[{"to": "@exp-coarse-separation", "type": "tested-by", "note": ""}]
```

- Targets: `"@id"` (recommended; may be written before the
  target exists — the edge stays dormant until the id appears)
  or an entry-relative path.
- Family overlaps live in `GRAPH.json` `edges` (same shape,
  plus `from`).
- Vocabulary: `records · tested-by · informs · answers · asks ·
  amends · contradicts · supersedes · reuses · limits · follows
  · same-family`.
- `type` (work level only): `hypothesis · test · experiment ·
  finding · idea · open-question · limitation · note · record ·
  tool`. Research nodes carry NO `type` — their kind is derived
  from the structure.

## `_literature/` — BibTeX-first

`references.bib` is the database; one standard entry per work;
each entry automatically becomes a literature node.

- **Bib hygiene:** entries come from official sources (the
  publisher's export, arXiv, DBLP, Zotero) and are checked for
  completeness: `author`, `title`, `year` always; for public
  works also the venue (`journal`/`booktitle`/`howpublished`)
  and a `url` or `doi`. **Bib keys are the works' permanent,
  project-wide ids** — make them meaningful
  (`kahlert-chua-2025-jump-sheaf`), never `smith2004b`.
- `<key>.md` — optional note: first heading = title, first
  paragraph = the descriptor shown under it; the whole note is
  the node's content. Without a note, the public abstract is
  crawled (arXiv API, cached in `.cache/` — never edit that
  folder).
- `<key>.pdf` — optional attachment, rides along in the file
  list. Without it, the PDF is fetched from the entry's `url`
  (arXiv pdf links derived automatically). No public copy?
  Drop the pdf manually.
- **Citations**: each entry may carry `references = {key, …}` —
  the keys of works it builds on. Keys resolve project-wide;
  edges are drawn only between works both present. **Every
  work mentioned in prose must be materialized as an entry** —
  prose never makes edges.
- Granularity follows depth: surveys at family level, the
  specific defining papers at subfield level.

## `_experiments/` — the agent's own work

One subfolder = one experiment, canonical layout:

```
.meta       ¶1 what was TESTED, ¶2 the RESULTS in short
GOAL.md     the frozen goal formulation (dated layers only)
CONTEXT.md  what is known going in — frozen at start
LOG.md      the dated log of tests/results, gates, adjudication
_code/      executables
_output/    the output DATA — several files when big; the
            interpretation lives in the .md layer, never here
```

Unused slots don't exist; extra files ride along. An experiment
folder containing its own `_experiments/` is a GROUP: shared
`_code/` at group level, children are the instantiations.

## `_claims/` — the wrap-up

One subfolder = one claim. Its `.meta` body IS the claim
statement, formal, frozen at registration. Front matter: `id`,
`title`, `status`, `source` — **no `type`, no `origin`, no open
questions** (those live on the research node that still has
them). `proof.md` / Lean sources in `_code/` / corroboration in
`_output/` ride along. Evidence is declared: the claim's
`.edges` point at its experiments (`tested-by`). Claim →
experiment, never the reverse.

## Prose carries domain; structure carries process

The working texts (`.meta`, `.summary`, experiment descriptions)
speak ONLY the domain's language. Process lives in the
structure: reserved folders, front matter, `.edges`. Prose
never says "see `.summary`", "in `_experiments/`", never lists
files or experiment IDs — the convention already knows. `.meta`
stays THIN; the extensive synthesis goes in `.summary`
(optional, one per node). Results never propagate upward — the
viewer aggregates by traversal; never hand-copy.

## Workflow

1. **Charter**: write `GOAL.md`; `_reach/.meta` states the
   broad question.
2. **Families**: one folder per big research field, mutually
   distinct. Each with `.meta` (title + abstract, `origin:
   established`, `status: scouting`) and a survey-grade
   `_literature/`.
3. **Recurse**: subfields the same way, deeper = more specific;
   literature granularity follows.
4. **Own work**: open a `novel` sub-node with `_experiments/`,
   pre-register (`GOAL.md`), run, log, land.
5. **Wrap**: landed leaves become `_claims/` with declared
   evidence.
6. **Relate**: `.edges` with `@id` targets; family overlaps in
   `GRAPH.json`.
7. **Keep it live**: statuses are the observable programme —
   update them as work moves; closed and refuted directions
   stay visible with honest statuses (negative results are
   results).

## Verify — the conformance loop

After every structural change, until zero findings:

```sh
uv run reach <project> -o webapp     # compile: ZERO warnings
uv run python tools/ids.py <project> # id drift/dormant audit
```

`reach_check` (MCP) runs the same compile plus the soft-rule
lint (titles, abstracts, slugs, bib completeness, prose
hygiene); `reach_literature_pdfs` reports per entry whether the
PDF is local, fetchable from the bib entry, or needs a manual
drop; `reach_graph_overview` summarizes the graph. Prefer the
MCP tools when you are an agent with tool access; the CLI
otherwise. Then open the webapp and READ the graph: titles cut,
nodes crowding, missing abstracts, dangling strands — the graph
is the review.
