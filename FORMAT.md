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
  _reach/      THE ENTRY FOLDER — the single folder the graph lives
               in (looked up as reach/). Everything beside it
               (git, meta, tools, logs) is project context.
    .meta    REQUIRED. The root node's description file —
               same file name as every node: what the ROOT says (a
               broad question / research goal) is its description.
               First `# heading` = title; whole file = content.
    <family>/  THE FIRST FAN-OUT: one folder per big research
               field the work falls under (each with its own
               .meta: title + description).
      ...      Then research structure, nested arbitrarily deep:
               subdirections → hypotheses → tests, experiments,
               results — grouped by what they investigate, not by
               what kind of document they are.
```

The entry folder is looked up as `_reach/` (else: the unique child
folder carrying a `.meta`).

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
- **`.meta`** (in any node folder) — the node's description file:
  **front matter** (machine: `id`/`title`/`status`/`source`/`hide`)
  followed by the body — a **short high-level abstract** whose
  **first heading is the display title** (folder names are slugs,
  not names); markdown, links allowed. For experiments the body is
  exactly two paragraphs: what was **tested**, then the
  **results** in short. The webapp shows this file as the node's
  content.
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
  (default: `.meta`, else the first `.md`). `hide: true`
  suppresses the tree edge to it.
- **Declared file-nodes** (optional): in `GRAPH.json`, a `nodes`
  entry keyed by a *file* path makes that file a node of its own
  (for flat record collections); its parent is the containing
  folder. The whole file text is its content.
- Every file of every folder stays listed on its node — nothing is
  dropped by metadata.

## Node kinds

Every node carries a registered structural `kind` (`root`,
`direction`, `literature`, …). Kinds are registered once —
concrete `Node` subclasses in the crawler (`@register`), and a
presentation registry in the webapp (`core/kinds.js`). Coloring,
filtering and alternate views read the kind registry instead of
hard-coding per project.

## Reserved folders

A folder whose name begins with `_` is **framework-named**, not a
research direction. Each reserved name has one registered meaning:

- **`_literature/`** — the background literature for its containing
  node, **BibTeX-first**: `references.bib` is the database (one
  standard entry per work); each entry automatically becomes a
  **literature node** (title = entry title). An optional sibling
  `<key>.md` holds your notes (becomes the node's content; first
  paragraph = the node's descriptor), an optional `<key>.pdf` rides
  along in the file list — otherwise the PDF is retrieved from the
  entry's `url` (arXiv pdf links derived automatically). Without a
  note, the public **abstract is crawled** (arXiv API, cached in
  `.cache/`). Each entry may carry `references = {key, …}` — keys
  of other works it builds on; the crawler draws `cites` edges
  between works that are both present — keys resolve project-wide,
  so papers can cite across topics. Adding a paper to the graph
  = adding an entry.
- **`_claims/`** — the formalized outcomes of the containing
  node's research: **one subfolder = one claim node** (kind
  `claim`). Its `.meta` body IS the claim statement (frozen at
  registration); front matter carries `id`/`title`/`status`/
  `summary`/`source` — **no type** (a claim is the wrap-up of a
  finished leaf; hypotheses and ideas are research nodes —
  atomic leaves that run their own experiments; verified leaves
  wrap into claims). A claim's **parts**: findings (the
  empirics), the formalization, the proof (`proof.md`), and its
  limitations; machine verifications (Lean sources in `_code/`)
  ride along as artifacts, machine corroboration in `_output/`.
  The claim's `.edges` declare its evidence (`tested-by` → the
  experiments that support it). **Open questions belong to
  research nodes, never to claims.**
- **`_experiments/`** — the agent's OWN progress for its containing
  node: the layer where new work happens. **One subfolder = one
  experiment node** (kind `experiment`) with a canonical layout —
  `.meta` (identity + short result statement), `GOAL.md` (frozen
  goal formulation), `CONTEXT.md` (what is known going in),
  `LOG.md` (dated log of tests/results), `_code/` (executables),
  `_output/` (the output DATA — any format, several files when
  big; a single `OUTPUT.md` when output is one small text; the
  interpretation lives in the .md layer, not in the data); unused
  slots don't exist; extra files ride along. All slots attach to
  the node's data and are presented by the viewer; relations of
  the containing node go in the node's own `.edges`, not here.
  An experiment folder containing its own `_experiments/` is a
  **group**: shared `_code/` at group level, its sub-experiments
  are the instantiations.

## Edges

- **`contains`** — automatic: parent → child, one per tree relation.
- **`.meta` front matter** (optional, for agent-written structure):
  a node may declare machine metadata at the top of its `.meta`:
  ```markdown
  ---
  id: coarse-gluing-invariants
  type: direction
  status: registered-unfired
  ---
  # Coarse gluing invariants
  …prose…
  ```
  `id` is the node's **stable, project-unique handle** — it does
  not change when folders are renamed. Merge order: convention <
  `node.json` < `.meta` front matter < `GRAPH.json`.
- **`.edges`** (optional, inside any node folder): the node's
  declared relations — a JSON list of
  `{"to": "<target>", "type": "...", "note": "..."}`.
  This is how dependencies on other families / nodes are expressed
  (no symbolic links): each entry becomes a typed graph edge.
  Target addressing: **`"@id"`** — stable reference (recommended;
  survives renames; may be written before the target exists — the
  edge stays dormant, warned, until the target declares that id) —
  or an entry-relative path as a quick local reference.
- **`GRAPH.json` `edges`** — same shape, plus `from`. This is where
  family overlaps live.
- Edge endpoints must exist (folder or declared file-node); the
  crawler reports dangling edges instead of guessing.
- **`cites`** — automatic: the bib `references` fields of
  `_literature` entries (work → work, keys resolving project-wide).
  Prose never makes edges — a referenced related work must be
  materialized in `_literature/` (containment binds it to its
  node); declared relations beyond that go through `.edges`
  (works are addressable by their `@bibkey` uid).

### Suggested edge vocabulary

`records` · `tested-by` · `informs` · `answers` · `asks` · `amends` ·
`contradicts` · `supersedes` · `reuses` · `limits` · `follows` ·
`same-family` · `also-in`

Types are free strings — the crawler passes any word through —
but a fixed list keeps the graph's semantics consistent. Every
edge lives in its **source's** `.edges` and reads
**source → type → target**:

- `informs` — the target shaped the source; knowledge flow.
  *seq2seq-alignment → attention*: attention was born from it.
- `supersedes` — the target replaced the source.
  *transformers → recurrent-networks*.
- `reuses` — the source borrows the target's technique.
- `follows` — the source directly extends the target; lineage,
  gentler than `supersedes`.
- `answers` — the target answers the question this node poses.
- `asks` — the source raises the question the target addresses.
- `amends` — the target corrects or improves the source.
- `contradicts` — the target's finding conflicts with the
  source's claim.
- `limits` — the source bounds the target's applicability:
  this is where it stops working.
- `records` — an artifact (record file, experiment output)
  documents the target.
- `tested-by` — the target provides the experiment or evidence
  testing this claim.
- `same-family` — kinship without a claim: the two belong to
  one lineage.
- `also-in` — the ONE inversion: reads *target is also in
  source*. The edge lives in the additional parent's `.edges`:
  the parent that wants the child declares it, and the child's
  folder never needs to know (see below).

### A node with several homes

A topic that belongs under several parents keeps ONE home in the
folder tree — its main parent — and declares the additional
memberships from each other parent's `.edges`:

```json
[{"to": "@transformers", "type": "also-in",
  "note": "a core NLP architecture, not just an architecture"}]
```

The webapp draws these as the faint dashed links (the node itself
appears once, under its main parent), the pane lists them among the
node's connections, and

```sh
uv run reach <project> --tree
```

prints the whole graph as a tree with every declared membership
merged in — the node shows up under each additional parent as
`name*`, meaning *contents live elsewhere, but it belongs here
too*. Use the tree view when deciding where a new node's home
should be.

### Suggested node types

`family` · `direction` · `hypothesis` · `test` · `experiment` ·
`proven` · `idea` · `open-question` · `limitation` · `note` ·
`record` · `tool` · `finding`

### Prose carries domain; structure carries process

The working texts (`.meta` abstracts, `.summary`, experiment
descriptions) speak **only the domain's language** — what was
asked, found, and what it means. Everything procedural (file
locations, experiment IDs, provenance, ledger labels) lives in the
structure: reserved folders, node kinds, statuses, `.edges`, and
front-matter machine keys (`source:`). Prose never says "see
`.summary`" or "run in `_experiments/`" — the convention already
knows.

### Statuses (a defined set — not free text)

`status` is the **agent's live workflow state on the node** — how
an ongoing programme is observed. It is one of these; all nuance
lives in the description prose. Unknown statuses warn at crawl.

| status | meaning |
|---|---|
| `scouting` | being scoped; no registered claims yet |
| `probing` | probes in flight |
| `registered` | preregistration frozen; awaiting a run |
| `in-flight` | a run is executing right now |
| `landed` | results landed and adjudicated |
| `closed` | finished — negative or positive; content frozen |
| `parked` | deliberately not pursued; findings preserved |
| `superseded` | replaced by another node |
| `user-gated` | waiting on the user's decision |
| `dormant` | alive on mandate but no active work |

### Node origin (a defined two-element set)

`origin` says where the research comes from:

- **`established`** — a pre-existing research field the agent works
  within (the family `algebraic-topology`, sheaf theory);
- **`novel`** — a line of research the agent itself opened, backed
  by its scan/novelty evidence (e.g. the subfield
  `coarse-gluing-invariants`).

Novelty is stored (it stays for the node's whole life). The
**frontier** is derived, never stored: agent-created directions
that are leaves and have a live status — `model.frontierNodes()`.

**The working rule:** the agent never makes progress *inside* an
established node — its own work, however incremental on a
pre-existing question, is always a **new `novel` sub-node** nested
under the established context (with the prior works in its
`_literature` and the build-on relations in `.edges`). Claim
statuses (`registered`/`in-flight`/`landed`/`closed`) therefore
only ever appear on `novel` nodes; established nodes carry only
the live context states (`scouting`/`probing`/`dormant`).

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
4. A project with only `research/.meta` still renders (one node).
5. An EMPTY folder (nothing but `.gitkeep` inside) is scaffold, not
   a node — it appears in the graph when content fills it.
