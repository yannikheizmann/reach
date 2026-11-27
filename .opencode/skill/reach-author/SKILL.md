---
name: reach-author
description: Use when building a reach project that makes a topic or research field understandable for humans — explaining something, summarizing a research field, presenting existing knowledge as a traversable graph — and, secondarily, when running new research inside the same structure. The goal is a graph a human enjoys reading: complete literature, short precise node titles, an abstract on every node. Covers the general readability conventions, the verification loop, and the optional research-workflow layer (statuses, experiments, claims).
---

# Authoring a reach project — write it for the reader

The product is not the folder tree — it is the **graph a human
reads** in the webapp: nodes on a ring, abstracts on hover,
literature attached, claims wrapped. Every rule below serves
one question: *when a human opens this node, do they
understand the topic?*

Judge your work through the reader's eyes:

- A long node title is cut off — the reader skims past it.
- A node without an abstract shows nothing on hover — it is
  invisible in substance, whatever its folder contains.
- An incomplete `_literature/` misleads the reader into
  thinking the field is what those three entries say.
- Missing statuses are fine when you are presenting a field;
  missing substance never is.

The authoritative specs live in the repo: `FORMAT.md` (the
concise public spec) and `SPEC-NOTES.md` (the decision log —
D1… — which is the authority on *why*).

## The shape (memorize this)

```
<project>/
  GOAL.md        project charter — history, operating rules.
                 Shown via ★ in the app. NOT a node.
  _reach/        THE entry folder: everything of the graph lives
    .meta       the root node — what the ROOT says: the topic /
                 the broad question, a few sentences.
    <family>/    one folder per big research field ("family").
      .meta      every node has one (see below)
      _literature/  the works relevant AT THIS LEVEL
      <subfield>/  recursion: the SAME kind of node again,
                   nested arbitrarily deep
```

Organize by research structure, never by document kind: a
hypothesis folder holds its record, tests and experiments
together. A folder "experiments" holding all experiments hides
exactly the structure the graph exists to show. Material shared
across families belongs in its own branch, connected by typed
cross-edges. `.gitkeep`-only folders are scaffold, invisible —
content makes nodes.

**Granularity follows depth.** The first fan-out splits the
topic into big, mutually distinct fields; each level down is
more specific; the literature follows the same gradient —
survey-grade works at family level, the specific defining
papers at subfield level.

## `.meta` — the one file every node carries

Front matter (machine) + body (human), one file:

```markdown
---
id: coarse-gluing-invariants
---
# Coarse gluing invariants
Two to five sentences: what this field/question is, and —
optionally — how it sits against the root topic. High-level,
the domain's own language.
```

- **First `# heading` = the display title — what the graph
  shows on the node.** This is the single most visible string
  you write. Precise, human, and **short** (under ~60
  characters — the node cuts longer ones off). It may differ
  freely from the folder slug; it carries the human meaning,
  the slug carries the identity.
- **The body is the abstract — what shows on hover and opens
  the detail view.** Always write it. A few sentences suffice;
  a node without one is invisible in substance.
- **Folder names are slugs, not titles**: `kebab-case`, short,
  stable, human-meaningful (`coarse-separation-baseline`, not
  `exp-029` and not `h019-flat-expansion-spline-normal-form`).
- `id` (front matter) is the stable, project-unique handle —
  it survives renames; `.edges` refer to it as `@id`.
- `.meta` stays THIN. The extensive synthesis goes in
  `.summary` (optional, one per node); results never propagate
  upward — the viewer aggregates by traversal, never hand-copy.

## `_literature/` — completeness is the point

`references.bib` is the database; one standard entry per work;
each entry automatically becomes a literature node.

- **A field's `_literature/` must actually cover the field.**
  Collect the defining works and the surveys of the level you
  are representing — an incomplete collection is the single
  worst lie a knowledge graph can tell.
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
- Work-level `type` (inside experiments/claims only):
  `hypothesis · test · experiment · finding · idea ·
  open-question · limitation · note · record · tool`.

## Prose carries domain; structure carries process

The working texts (`.meta`, `.summary`) speak ONLY the domain's
own language. Process lives in the structure: reserved
folders, front matter, `.edges`. Prose never says "see
`.summary`", "in `_experiments/`", never lists files or IDs —
the convention already knows. A reader who understands the
topic should understand every sentence without knowing the
format; an agent who knows the format learns nothing from the
prose mentioning it.

## Workflow

1. **Charter**: write `GOAL.md`; `_reach/.meta` states the
   topic / broad question.
2. **Families**: one folder per big field, mutually distinct,
   each with `.meta` (title + abstract) and a survey-grade
   `_literature/`.
3. **Recurse**: subfields the same way, deeper = more specific;
   literature granularity follows.
4. **Relate**: `.edges` with `@id` targets; family overlaps in
   `GRAPH.json`.
5. **Verify** (below) — and read the graph like a reader who
   does not know the topic yet.

## Verify — the conformance loop

After every structural change, until zero findings:

```sh
uv run reach <project> -o webapp      # compile: ZERO warnings
uv run python tools/ids.py <project>  # id drift/dormant audit
```

`reach_check` (MCP) runs the same compile plus the readability
lint — titles, abstracts, slugs, prose hygiene, bib
completeness; `reach_literature_pdfs` reports per entry whether
the PDF is local, fetchable from the bib entry, or needs a
manual drop; `reach_graph_overview` summarizes the graph.
Prefer the MCP tools when you have tool access; the CLI
otherwise. Then open the webapp and READ the graph as the
reader: titles cut off? nodes crowding? missing abstracts?
dangling strands? a family whose literature is three entries
short of the field? **The graph is the review.**

## Doing new research (OPTIONAL layer — only for that task)

Everything above builds a complete representation of existing
knowledge. When — and only when — the task is to *run new
research* on top of that representation, the graph additionally
tracks the live process. Skip this section entirely for
presentation/explanation projects.

**`status`** — the live workflow state, one of exactly:
`scouting · probing · registered · in-flight · landed · closed
· parked · superseded · user-gated · dormant`.
All nuance lives in the prose. Unknown values warn at crawl.

**`origin`** — where research comes from:
`established` (a pre-existing field; takes only
`scouting · probing · dormant`) or `novel` (a line the agent
itself opened, with evidence; the only place claim-states
`registered · in-flight · landed · closed` may appear).

**The working rule:** never work *inside* an established node.
However incremental the own contribution, open a NEW sub-node
(`origin: novel`) nested under the established context, with
the prior works in its `_literature` and the build-on relations
in `.edges`. Then keep statuses live as work moves — closed
and refuted directions stay visible with honest statuses
(negative results are results).

**`_experiments/`** — one subfolder = one experiment:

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

**`_claims/`** — one subfolder = one claim. Its `.meta` body IS
the claim statement, formal, frozen at registration. Front
matter: `id`, `title`, `status` — **no `type`, no `origin`, no
open questions** (those live on the research node that still
has them). `proof.md` / Lean sources in `_code/` /
corroboration in `_output/` ride along. Evidence is declared:
the claim's `.edges` point at its experiments (`tested-by`).
Claim → experiment, never the reverse.

For such projects, pass `research=true` to `reach_check` — it
additionally audits status/origin discipline.
