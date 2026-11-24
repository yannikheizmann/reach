# Structure specification — running log

Agreed decisions, in order. (This log is the authority for how a
project is structured; FORMAT.md is the concise public spec.)

## D1 — Project root (2026-11-24; revised 2026-11-24: project named reach)

- The project/framework is named **reach** ("stop re-searching —
  reach for the results in front of you").
- `<project>/GOAL.md` — the project charter. Project-level context;
  shown via ★; **not** a graph node.
- `<project>/GRAPH.json` — optional project-level index (metadata +
  typed cross-edges; paths are entry-folder-relative).
- `<project>/_reach/` — **THE entry folder** (reserved name): the
  single folder the graph lives in. Everything next to it (git,
  meta, tools, logs) is project context, not part of the graph.
- Python side is a uv-managed package (`src/reach`, command
  `uv run reach …`); stdlib-only dependencies.

## D2 — The root node (2026-11-24, revised: uniform .meta)

- The root is not special in file terms: the entry folder
  `research/` carries **the same `.meta`** every node carries.
  Its content is what the ROOT says: a broad question or a
  research goal. First heading = the node's title; the whole file
  = its content.
- The entry folder is looked up as `_reach/` (fallback: the
  unique child folder carrying a `.meta`).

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
  file — `.meta`** — whose **first heading is the node's
  display title** (free-form, e.g. "# Algebraic Topology — Sheaf
  Theory") and whose **body is the node's description** (markdown;
  links allowed). The webapp shows that file as the node's content.
- Machine-readable metadata (`node.json`) stays separate and
  optional (type, status, short summary, doc override).
- A folder with no content besides `.gitkeep` is scaffold, not a
  node; adding its `.meta` makes it a node.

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
- Links in a node's `.meta` that point at another node (a
  relative path) become typed **`cites`** edges — the META
  description is part of the graph, not decoration.

## D7 — Literature: BibTeX-first (2026-11-24)

- `_literature/references.bib` is **canonical**: one standard
  BibTeX entry per work (any entry type; standard fields). Tools
  (Zotero, BibDesk, pandoc) read it natively; bib keys are the
  works' permanent identifiers.
- **One literature node per bib entry**, automatically: title from
  the entry's `title`, year shown as the node's summary line.
- A sibling **`<key>.md`** note becomes that node's content
  (your abstract/why-it-matters notes); without a note the node's
  content is the formatted entry. **`<key>.pdf`** attachments ride
  along in the node's file list — optional, so non-public works are
  as easy to register as public ones (`doi`/`url` fields carry the
  public pointer when there is one).
- **Citation relations** come from each entry's custom
  `references = {key1, key2}` field, listing the keys of works it
  builds on. Keys resolve **project-wide** — a paper in one topic's
  `_literature` may cite a paper in another topic's. The crawler
  draws typed `cites` edges **only between works that are both
  present** — adding a relevant paper does not drag its whole
  reference list into the graph.
- A research node's `.meta` links `[Author, year](./_literature/<key>.md)`
  resolve to the work's node (`cites` edge), so the research side
  stays connected to the literature side.

## D8 — Literature descriptors and the PDF (2026-11-24)

- **PDF retrieval**: the PDF is retrieved from the entry's `url`
  (for arXiv, the pdf link is derived from the abs link
  automatically). When no public copy exists, drop a
  **`<key>.pdf`** (same name as the bib key) into `_literature/` —
  it rides along in the node's file list.
- **Descriptors (the small text under the title)**:
  1. With a `<key>.md` note: the node's **title and description
     come from the note** — first heading = title, first paragraph
     of the body = the descriptor; the whole note is the content.
  2. Without a note: the **public abstract is crawled** — arXiv
     entries via the arXiv API (cached under
     `_literature/.cache/<key>.txt`; later crawls are offline;
     DOI/Crossref is the next candidate). The node's content then
     shows authors · year · links (paper page, derived PDF) · the
     abstract · the bibtex entry.
- Network fetches are fail-soft: unreachable/rate-limited (~arXiv
  throttles per IP) → a warning, and the node keeps its bib
  metadata; the next successful crawl fills the permanent cache.

## D10 — Stable identity for agent-written structure (2026-11-24)

The folder tree will be written by research agents working live, so
references must survive renames and reorganization.

- **One file per node**: `.meta` carries the machine metadata and
  the human description together. It may start with a *front
  matter* block:
  ```markdown
  ---
  id: coarse-gluing-invariants
  type: direction
  status: registered-unfired
  ---
  # Coarse gluing invariants
  …prose description…
  ```
  Front matter keys: `id` (stable handle), `type`, `status`,
  `summary`, `title` — they fill the node's metadata; the block is
  stripped from the displayed content.
- **`id` is the stable, project-unique name of a node** — it does
  not change when folders are renamed or moved. The crawler builds
  the project-wide id→node index; duplicates warn.
- **`.edges` targets have two address forms**:
  - `"@id"` — stable reference (recommended for agents; survives
    renames; may be written *before* the target exists — the edge
    stays dormant, warned, until the target declares that id);
  - entry-relative path — a quick local reference.
- Literature already has the same mechanism: bib keys are the
  project-wide stable ids of literature nodes.
- `node.json` remains supported (merge order: convention <
  node.json < `.meta` front matter < GRAPH.json).

## D9 — Recursion: sub-research fields; the relations file (2026-11-24)

- **Recursion**: a sub-research field is the SAME thing as a family
  node — a folder with its `.meta`, which may contain its own
  `_literature/`, its own sub-research fields (arbitrarily deep),
  and (to be specified) its work. Depth is meaning, not kind.
- **Cross-node relations are declared, not linked**: no symbolic
  links. Each node folder may carry a **`.edges`** file — a JSON
  list of typed outgoing relations:
  `{"to": "<entry-relative path>", "type": "...", "note": "..."}`
  This is how dependencies on other families (and anything else
  outside the folder) are expressed. The crawler turns each entry
  into a typed graph edge. (Replaces the old `edges.json` name for
  uniformity with `.meta`)
- Deferred idea (noted, not specified): automatically sorting a
  topic's literature into a tree-like structure — identifying broad
  papers vs papers that belong to subfields.

## D11 — Machine metadata discipline (2026-11-24)

- **`status` is an enum, not free text**: `scouting · probing ·
  registered · in-flight · landed · closed · parked · superseded ·
  user-gated · dormant`. One per node; every nuance (what fired,
  which bar, the outcome) lives in the description prose. Unknown
  statuses warn at crawl. (The webapp's status coloring maps this
  set.)
- **`type` is dropped at research-node level.** A research field's
  identity is its registered KIND (`direction`), assigned by
  convention — writing `type: direction` duplicated that. `type`
  stays reserved for the WORK level (hypothesis / test /
  experiment / finding), where a node's semantic class is not
  derivable from its folder.
- Front matter keys at research-node level: `id`, `title`,
  `status`, `source` (+ `hide`) — **no `summary` key**: the summary
  is the text underneath the front matter. `node.json` remains
  supported.

## D12 — `_experiments/`: the agent's progress layer (2026-11-24)

- New reserved folder beside `_literature/`: **`_experiments/`** —
  where the agent's own work lives (the point where research stops
  being summarized literature and becomes the agent's own
  progress).
- **One subfolder = one experiment node** (kind `experiment`):
  `.meta` front matter (id/title/status/summary) + description
  text; preregistrations, code, run outputs and results ride along
  as the node's files.
- The reserved folder itself is a collection node (kind
  `experiment`); its children are never walked as directions.
- Applied to the algebraic-topology subfields: exp-029
  (terminal-sheaf census, landed), exp-030 (wall-carrier
  out-of-sample, landed), exp-040 (confinement closed form,
  landed), fe-p3-gluing-separation (registered, unfired).

## D19 — Experiment groups: shared code, instantiated children (2026-11-24)

- **Recursion again**: an experiment folder that itself contains
  `_experiments/` is a **GROUP**. Its sub-experiments are the
  instantiations; the crawler registers them recursively (nested
  contains edges, depth increments).
- **Shared `_code/` lives at the group level** — one codebase,
  no duplication. Sub-experiments do not carry their own `_code/`;
  what distinguishes an instantiation is its configuration and its
  own `_output/` (and its `.meta`: which instantiation it ran,
  what came out). If a child needs extra code, the group's code
  is the place; a genuinely divergent codebase means the child
  should be its own experiment outside the group.
- A group node is still an experiment node (same kind, same
  canonical slots); "group" is derived from structure — it HAS
  sub-experiments — not declared.
- Use cases: one executor, several universes/runs; a ladder of
  rungs sharing the instrument; a bake-off grid with one scoring
  harness.

## D18 — Experiment canonical layout (2026-11-24; revised: the experiment .meta body)

An experiment folder tells its own story by structure — the
process slots are named by convention, so no prose describes them:

```
_experiments/<slug>/
├── .meta      # identity front matter (id/title/status/source) +
│              #   ¶1 what this experiment TESTED (high-level) +
│              #   ¶2 the RESULTS in short
├── GOAL.md    # the frozen goal formulation (pre-registered before
│              #   any run; dated appended layers only)
├── CONTEXT.md # what is known going in — the line's context, prior
│              #   art anchors; frozen at start
├── LOG.md     # the dated log of tests/results — gates, halts,
│              #   fixes, machine values, adjudication
├── _code/     # executables: executor, scripts, configs
└── _output/   # the output DATA — any format; several files when
               #   big (a single OUTPUT.md is fine when small)

- All six slots attach to the node's data (`.meta`, `goalDoc`,
  `contextDoc`, `logDoc` + the file inventory); the viewer presents
  them as sections — the location in the graph plus the folder
  layout says everything process-related, and the texts stay pure
  domain (D16).
- Output semantics: `_output/` holds the DATA produced by the run
  (each experiment's own format — nothing standardized); the
  ANALYSIS/interpretation/setting-in-context is a `.md` at best
  (.meta ¶2 short, LOG.md the dated narrative). Output schemas
  belong to the experiment's own tooling, never to the framework.
- Unused slots simply don't exist (an un-run probe has no LOG.md).
- Extra artifacts are allowed; they ride along in the file list.
- **Front matter of experiments**: `id`, `title`, `status`
  (the run lifecycle: registered/in-flight/landed, plus
  closed/parked/superseded/user-gated/dormant as applicable),
  `source`. **No `origin`** (experiments are inherently the
  agent's own work) and **no `summary` key** — the summary is the
  text underneath, in two paragraphs: tested → results.

## D13 — Origin and the frontier (2026-11-24)

- **`status` semantics, clarified**: status is the AGENT'S LIVE
  WORKFLOW STATE on a node — that is what makes an ongoing
  programme observable live. It is not the field's academic
  standing. Established fields the agent passes through use the
  same live states (scouting/probing/dormant) and only earn
  claim-states (registered/landed/closed) for the agent's own work
  within them, when that work concludes.
- **Second axis — `origin`** (a defined two-element set like
  status, declared in front matter):
  - `established` — a pre-existing research field the agent works
    within (e.g. the algebraic-topology family, sheaf theory);
  - `novel` — a line of research the agent itself opened (with the
    scan/novelty evidence to back it — e.g. the
    coarse-gluing-invariants subfield: scan-cleared SCOPED-NOVEL;
    the DISCIPLINE it lives in stays `established` at the family
    level).
- **Novelty is stored; the frontier is derived.** A fixed
  FrontierNode class would churn (today's frontier is tomorrow's
  landed). So:
  - novelty = `origin: novel` — a property for the node's whole
    life (the agent's opened territory, even after it lands or
    closes);
  - frontier = DERIVED: `origin novel ∧ direction/experiment ∧
    leaf (no subfield children) ∧ status ∈ {scouting, probing,
    registered, in-flight}` — `model.frontierNodes()` in the
    webapp.
- Redundant front-matter `type:` on research nodes is dropped by
  the crawler (kind covers it).

## D16 — Structure carries process; prose carries domain (2026-11-24)

The convention that keeps the tree agent-writable and readable:

- **Process language lives in the structure**: where things are
  (reserved folders), what kind a node is, its status/origin, its
  relations (.edges), its provenance (front-matter `source:`).
  Prose NEVER references them — no "see `.summary`", no "in
  `_experiments/`", no file lists, no experiment-ID pointers in
  descriptions. By convention, the summary is at `.summary` and
  the experiments are at `_experiments/` — saying so is noise.
- **Domain language lives in the prose**: the abstract, the field
  synthesis, and experiment descriptions speak the discipline's
  own terms — what was asked, what was found, what it means. Not
  "exp46 delta 1.0 fc0 proved X" but the domain statement itself;
  the machine-level facts (IDs, parameters, ledgers) ride in the
  front matter (`source:`) and in the attached artifacts, not in
  the text.
- **Nothing is lost**: information displaced from prose (legacy
  paths, label-reuse history, provenance) moves into front-matter
  machine keys — drawn out of the domain text, kept in the graph.
- Future conventional/structural files follow the same split:
  every new reserved location removes another category of
  process-language from the prose.

## D17 — A novel field's literature lives with it (2026-11-24; revised same day: references materialize, prose never makes edges)

- Literature granularity follows depth (D15): a research node's
  own `_literature/` holds the works RELEVANT AT ITS LEVEL — at
  families, the broad/survey layer; at subfields, the specific
  works that define the line's slot. A novel subfield's nearest
  works are part of what the field *is*: its novelty is claimed
  against them.
- **ALL citation references materialize in `_literature/`.** A
  related work mentioned in a synthesis or description is not a
  pointer — it is ADDED to the node's `references.bib` as an entry
  (with its note). The bib key is the work's stable, project-unique
  uid.
- **Prose never makes edges.** Links in `.meta`/`.summary` are
  reading conveniences only (they point the reader at the work's
  node). The relations live in the structure:
  - node ↔ its works = **containment** (the `_literature/` tree);
  - work ↔ work = the bib **`references`** fields (drawn
    project-wide as `cites` edges);
  - any other relation = declared **`.edges`** (which may address
    works by their `@bibkey` uid).
- Applied: coarse-gluing-invariants/_literature holds the 12
  nearest works of its claim (from the novelty scan), each as one
  node whose note carries the scan's exact delta; the subfield's
  `.summary` cites them as reading hyperlinks — every one of them
  materialized in `_literature/`.

## D23 — The formal layer is self-contained (2026-11-24)

- The outside-facing, cleaned-up files of a research node or
  experiment (`.meta`, `.summary`, claim statements, `.context`)
  **do not reference structural nodes** — instruments, corpora,
  other folders, artifact files. Important information and
  reasoning steps are carried **in the text itself** (in
  `.summary` and friends), stated in domain terms.
- Consequence for shared material: instruments (machinery) and
  corpora are working-layer candidates — where they concretely
  live (plain files vs graph nodes) is item 3 of the open
  structural list and NOT resolved by this convention alone.

## D24 — Item 3 resolved: knowledge travels via edges; tools live outside the tree (2026-11-24)

- **Knowledge corpora** live in research nodes (their content,
  literature, knowledge material) and **travel via edges**: a
  child research node can use a corpus stored somewhere else when
  it is connected to it. The knowledge graph is the overview over
  topics, relations and experiments.
- **Tools, infrastructure, shared code** live OUTSIDE the research
  tree: a separate folder next to `_reach/` (e.g. `tools/`) —
  genuinely highly ordered and modular (one folder per tool,
  separately implemented atomic tools). The exact low-level code
  used to obtain results can sit outside the graph; each research
  node's formal layer gives the overview of HOW its tools are used
  to solve the task (domain terms, per D23) — the tool's
  whereabouts are structure, not prose.
- **Tools can be research themselves**: a tool that is the RESULT
  of a research line is a result of that research node — it lives
  in that node (working layer) and is used from there; it is not
  moved to the outside folder.

## D25 — Proofs and verification (2026-11-24; item 4 resolved)

- Domain-general: proofs come in field-appropriate forms (Lean for
  us; formal derivations, validation reports, replications
  elsewhere). **A proof is part of the claim node** — an artifact
  (`proof.md`, the Lean source, the report).
- **The act of verifying is a run** — and runs are experiment
  nodes (the general component): the Lean checker / replication /
  validation pipeline as an experiment (`_output/` = the
  certificate), connected to the claim by a declared edge.
- The claim's text states its proof status in domain words
  (proven / machine-verified / sketch); no new statuses.
- Deferred idea: a defined proof field enabling **re-verification
  of all proofs in the graph at once** (batch re-checking).

- **Knowledge corpora** live in research nodes (their content,
  literature, knowledge material) and **travel via edges**: a
  child research node can use a corpus stored somewhere else when
  it is connected to it. The knowledge graph is the overview over
  topics, relations and experiments.
- **Tools, infrastructure, shared code** live OUTSIDE the research
  tree: a separate folder next to `_reach/` (e.g. `tools/`) —
  genuinely highly ordered and modular (one folder per tool,
  separately implemented atomic tools). The exact low-level code
  used to obtain results can sit outside the graph; each research
  node's formal layer gives the overview of HOW its tools are used
  to solve the task (domain terms, per D23) — the tool's
  whereabouts are structure, not prose.
- **Tools can be research themselves**: a tool that is the RESULT
  of a research line is a result of that research node — it lives
  in that node (working layer) and is used from there; it is not
  moved to the outside folder.

## D22 — Resolutions of the open structural questions (2026-11-24)

1. **Open questions & limitations** — prose in the research
   node's `.summary` (no reserved folder, no extra kind).
2. **Consolidated "notes" (the NOTE/MF documents)** — no `note`
   kind. There are two layers of text in every node:
   - the **working layer**: arbitrary, arbitrarily-named `.md`
     files the agent creates wherever it works — detailed
     derivations, consolidated notes, memory. This is the DETAILED
     content of each research/experiment node.
   - the **formal layer**: the schema dot files (`.meta`,
     `.summary`, `.goal`, `.context`, `.log`, claim statements) —
     the cleaned-up, outside-facing versions drawn from the
     working layer.
   The `.summary` summarizes the working documents; it does not
   replace them. Nothing must be moved or renamed to fit a
   registry.

## D21 — Type is static; hypotheses and ideas are research nodes (2026-11-24)

- **`type` = what a node IS (static). `status` = where it is in
  its lifecycle (changes).** They are different axes and must not
  be mixed: "hypothesis" is not a status-like claim type.
- **A hypothesis is a RESEARCH NODE** — the atomic leaf a research
  line breaks down into (origin novel). It runs its experiments
  (its own `_experiments/`), and its status follows the research
  lifecycle: registered → in-flight → landed. An **idea** is the
  same thing at the scouting stage (pre-registration).
- **A claim is the wrap-up**: when a leaf's experiments land and
  the hypothesis is verified, the leaf WRAPS INTO A CLAIM — a
  finished, closed, ATOMIC point of knowledge, empirically gained.
  The claim's parts are **findings** (the empirics),
  **formalization**, **proof** (with Lean/machine verification as
  artifacts), and **limitations** — content and attachments, not
  types. Claims carry **no type** field (declaring one warns).
- **Open questions live at research-node level** (the parent that
  still has them) — never on a claim; a claim has no open
  questions. Their representation is prose: a section in the
  node's `.summary` (see D15) — no reserved folder, no separate
  node kind; the summary is where a field's standing open
  questions and its limitations are stated.
- Applied: coarse-separation-ladder moved out of `_claims/` — it
  is now the leaf research node `coarse-separation` with its
  experiment inside; the two landed claims dropped their `type`.
  Frontier derivation now yields exactly the atomic leaf being
  pursued.

- The third reserved folder inside a research node, completing the
  triad: **`_literature/`** (what existed before) ·
  **`_experiments/`** (what the agent ran) · **`_claims/`** (what
  the agent can now claim). The bubble: a frontier node whose
  experiments have run gets formalized into novel claims — ready
  to write a paper out of.
- **One subfolder = one claim node** (kind `claim`). Its `.meta`
  body IS THE CLAIM STATEMENT — formal, frozen at registration,
  with scope and provenance notes. Front matter: `id`, `title`,
  **`type`** (the work-level field, finally live here):
  `hypothesis` (registered before its test) · `finding`
  (experimentally established) · `open-question` · `limitation`;
  `status`, `summary`, `source`.
- **Supporting artifacts ride along**: `proof.md` (the
  mathematical argument), Lean/formal verification sources in
  `_code/`, machine corroboration in `_output/`.
- **Evidence is declared**: the claim's `.edges` point at the
  experiments that support it — `{"to": "@exp-…", "type":
  "tested-by"}`. Claim → experiment, never the reverse (an
  experiment does not own the claim; several claims may cite one
  experiment).
- Claim folders' own `.edges` load (like experiment folders').
## D20 — The claim layer: `_claims/` (2026-11-24; revised by D21)

- The third reserved folder inside a research node, completing the
  triad: **`_literature/`** (what existed before) ·
  **`_experiments/`** (what the agent ran) · **`_claims/`** (what
  the agent can now claim). The bubble: a frontier node whose
  experiments have run gets formalized into novel claims — ready
  to write a paper out of.
- **One subfolder = one claim node** (kind `claim`). Its `.meta`
  body IS THE CLAIM STATEMENT — formal, frozen at registration,
  with scope and provenance notes. Front matter: `id`, `title`,
  `status`, `summary`, `source` — **no type** (claims are the
  wrap-up of finished leaves; hypotheses and ideas are research
  nodes — see D21).
- **Supporting artifacts ride along**: `proof.md` (the
  mathematical argument), Lean/formal verification sources in
  `_code/`, machine corroboration in `_output/`; **findings,
  formalization and limitations** are the claim's parts (its
  statement + attachments).
- **Evidence is declared**: the claim's `.edges` point at the
  experiments that support it — `{"to": "@exp-…", "type":
  "tested-by"}`. Claim → experiment, never the reverse (an
  experiment does not own the claim; several claims may cite one
  experiment).
- Claim folders' own `.edges` load (like experiment folders').
- Applied: terminal-sheaf-softness (landed — evidence: exp-029),
  arrangement-confinement (landed — evidence: exp-030 + exp-040),
  coarse-separation-ladder — moved out of `_claims/`: it is the
  leaf research node `coarse-separation` (see D21) whose landing
  will wrap into a claim.

## D15 — Node documents (2026-11-24)

- **`.meta` is THIN**: the machine front matter (`id`, `origin`,
  `status`, `title`, `summary`, `hide`) + a short high-level
  abstract — a few sentences, optionally setting the node against
  the root goal. Nothing extensive lives here.
- **`.summary`** (optional, one file per node, markdown): the
  EXTENSIVE per-node synthesis — what the field provides,
  literature references (`./_literature/<key>.md`), ties to
  sibling fields — and, for research nodes, the node's standing
  **open questions and limitations** as prose sections. The
  crawler attaches it as the node's `summaryDoc`; the viewer shows
  it beside the node's content.
- **No upward propagation**: results stay where they were produced
  (the experiment node). A research node's documents never absorb
  lower levels' results — the viewer aggregates by traversal (and
  any future roll-up is computed on demand, never hand-copied
  upward). The family-level `.summary` stays at field level: it
  states what the discipline provides and *where the programme's
  lines live* — pointers, not results.
- **Literature granularity follows depth**: broad surveys at the
  top of the tree, specific papers deeper (guideline, not
  enforced).

## D14 — The agent never works inside an established node (2026-11-24)

- A research node is always either `established` (pre-existing
  territory: context, framing, literature) or `novel` (the
  agent's own line of research). Established nodes may sit on
  partial prior work and novel nodes may build on it — the
  "both" is expressed by the STRUCTURE, not by a third origin
  value: the novel sub-node nests under the established node it
  builds on, cites the established works in its `_literature`,
  and declares `reuses`/`informs` relations in `.edges`.
- **The convention: wherever the agent starts doing its own work —
  even precise incremental work on a pre-existing question — it
  opens a NEW sub research node (`origin: novel`).** It never
  claims an established node as its workspace. Example:
  coarse-gluing-invariants (novel line: computable coarse gluing
  invariants separating f-equal pairs) nests under the
  algebraic-topology family (established: sheaf theory), with
  Kahlert–Chua's jump sheaf as its literature and G3 upper anchor.
- **Claim statuses belong to novel nodes only.** Established nodes
  take only the live context states (scouting/probing/dormant) —
  `registered`/`in-flight`/`landed`/`closed` never appear on them,
  because the agent did not open them.
