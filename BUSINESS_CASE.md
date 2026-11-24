# Reach — Business Case Analysis

**Codename:** Reach
**Prepared for:** Yannik Heizmann (solo technical founder)
**Date:** 24 November 2026
**Status:** Foundational analysis · Pre-commitment
**Evidence base:** Public company disclosures, funding databases, primary product documentation, and 2025–2026 industry reporting. All claims are source-annotated (§14). Figures from commercial market-research firms are flagged where their quality is uncertain.

---

## 1. Executive summary

You have independently arrived at a piece of the research-automation stack that is currently vacant: a **standard, machine-parseable representation of an ongoing research programme** — goals, directions, hypotheses, tests, evidence, open questions, and their provenance — plus a viewer that makes that state human-reviewable.

That position is genuinely unclaimed. The 2024–2026 wave produced:

- **Reading/synthesis tools** (Elicit, Consensus, Undermind, SciSpace) that search and summarize *published* literature；
- **Flashcard-style deep-research agents** (OpenAI, Gemini, Claude Research, Perplexity) that answer questions with *ephemeral, one-shot reports*；
- **Autonomous discovery systems** (FutureHouse/Edison, Google Co-Scientist, Sakana, AlphaEvolve) that are closed, domain-verticalized, and expensive；
- **Open-source research harnesses** (Karpathy's `autoresearch`, Sakana Agentic Scientist, and ad-hoc OpenCode/Claude setups like your own `research/` run) that produce *source trees and logs no one can navigate*；
- **Citation-graph visualizers** (Connected Papers, Litmaps, ResearchRabbit) that map the *global literature*, not *your project's epistemic state*.

What nobody has built is the layer between the agent and the human: a durable, structured, reviewable **system of record for agent-run research**, harness-agnostic by design, that a researcher can open after two unattended weeks and *trust, audit, and share*. Your `research-visualization/` format — folder tree as the graph skeleton, `.meta`/`node.json`/`edges.json` as typed metadata, `GOAL.md` as charter, typed cross-edges between branches — is a credible first draft of exactly that artifact.

**The strategic conclusion, stated early:** the defensible business is not "a visualization library" (that is a feature) and not "another AI research assistant" (that market has raised hundreds of millions and is crowded). The defensible business is the **format plus the review-and-sharing layer for autonomous research** — the position analogous to what Git held for source code: a neutral artifact standard that any harness can write, and that humans and organizations need for review, trust, and collaboration.

Three hard risks temper this, and they are addressed in full in §9–§11:

1. **Absorption risk** — frontier labs (OpenAI, Google) could ship their own research-container format, closing the ecosystem.
2. **Willingness-to-pay risk** — academics pay poorly and only for essentials; the money in this market sits with pharma, corporate R&D, and consulting, exactly where Elicit has already pivoted away from academia.
3. **Cold-start risk** — a format has value only when agents and humans both adopt it; adoption must be earned through single-player utility and one-harness excellence first, not through standard-setting alone.

**Recommended next step is not to build the business yet.** It is to (a) dogfood to completion on your own two-week NN-research run, (b) make one harness (an OpenCode/Claude Code setup) emit the format automatically, and (c) run the 90-day validation plan in §13. The expected cost of that validation is weeks of nights-and-weekends work, not capital.

---

## 2. What you have today (asset inventory)

Assessed against what a company would need, not as code review.

### 2.1 The format (`research-visualization/FORMAT.md`, v2)

- Folder tree = graph skeleton; folders are nodes; depth carries meaning (directions → sub-directions → hypotheses → tests/experiments).
- `.meta` files: human-readable title + description per node.
- `node.json`: machine metadata — `type` (hypothesis/test/proven/limitation/open-question…), `status`, one-line summary, content pointer.
- Typed cross-edges between nodes in different branches — the feature that makes it a *graph*, not a wiki.
- `GOAL.md` as project charter, always one click away.
- Explicit normative guidance baked into the spec ("organize by research structure, not by document kind") — this is rare and valuable; most such formats die because they under-specify intent.

### 2.2 The crawler

Folder → `graph.json`/`graph-data.js`; runs with **zero third-party Python dependencies**; optional live-re-crawl server.

### 2.3 The viewer

Offline webapp (cytoscape.js, marked.js, both vendor-committed); search, type filters, neighborhood view, markdown detail panel, status legend, style packs.

### 2.4 The reference dataset

`research/` — a real two-week autonomous OpenCode research programme into alternative representations of neural networks, organized into hypotheses, experiments, audits, verification logs, and a full charter. This is simultaneously your dogfood case, your demo material, and (once cleaned) a genuinely interesting public artifact.

**Honest gaps:** no agent-write integration yet (everything is read-side; agents don't update the graph as they work); no provenance layer (who/what asserted a claim, with what evidence — vital for the "review what the agent added" use case); no diff/versioning semantics ("what changed since I last looked" — the single most important review feature and currently absent); no diff/merge for parallel agent runs; single-user local story only; no sharing/publishing path.

These are the right gaps to have before deciding anything — they map one-to-one onto the phases in §13.

---

## 3. The thesis, decomposed

**Thesis:** As research agents run longer and produce more, the binding constraint moves from *generating* research artifacts to *navigating, verifying, and handing them over*. Whoever owns the artifact standard owns a choke point.

That decomposes into four claims, each independently falsifiable:

1. **Long-running agent research is becoming normal, at consumer scale.** Karpathy's `autoresearch` (March 2026) made the "keep-or-revert research loop" a reproducible weekend project [12]; OpenAI reports its internal median researcher now spends ~$2,400/day of agent-compute and agents complete 46% of 2–4-hour research tasks unattended (23% eight months earlier) [13]; ICML 2026 organizers called "autoresearch" the dominant theme of the conference [14].
2. **Human review is the bottleneck.** Same OpenAI report: humans still supply "nearly all of the ideas" and succeed-rates are wildly uneven by task type (79% monitoring vs 29% environment-building) [13]. At ICML 2026, presenters argued verification, not generation, is the binding constraint of the research loop [14]. The publishing system is visibly breaking under AI-generated volume — arXiv now caps individual submissions [15], IEEE Access alone fields ~60,000 papers/year against a strained reviewer pool [16], and Nature-published AI-scientist systems openly ship ~80% validated findings (FutureHouse's own estimate for Kosmos) [17]. More research output means exponentially more need for a *reviewable state*.
3. **Current tools produce snapshots, not state.** Deep-research products return one report and are done; even their vendors describe themselves as "question-answering" [1][4]. Literature mappers graph published papers, not an active research programme. Autonomous-science systems (Robin, Kosmos, Co-Scientist) tie state to proprietary pipelines.
4. **A neutral format is the only artifact type that cannot be competently owned by a model vendor.** OpenAI and Google are structurally disincentivized to build an open interchange standard — their incentives are to raise lock-in on their own APIs. This is the same dynamic that let Git (not GitHub) become the substrate of software.

Claim 4 is the strategic load-bearing wall and is discussed critically in §7.2.

---

## 4. Market context

### 4.1 Sizing (with caveats)

No public figure isolates "tools for agent-run research." Published numbers are proxies and should be treated as directional, not load-bearing:

| Market | Size / trajectory | Source quality |
|---|---|---|
| AI for scientific discovery | $4.7B (2025) → $34.2B (2035), 21.9% CAGR | Commercial report; [18] — treat as directional |
| Research information management (systems of record for R&D) | $1.8–2.8B (2025) → $3.9–6.1B (2034), ~9% CAGR | Two commercial reports disagree on base year [19][20]; signal: this category is ~$2-3B today |
| LIMS (lab-informatics adjacency) | $2.5B (2024) → $3.7B (2029), 8% CAGR | Frost & Sullivan [21] |
| Benchling (single comparable for "system of record for research") | ~$210M ARR (2024), ~$175K average ACV, ~1,200 customers | Sacra estimate [22] — best single datapoint on what "research as a system of record" can be worth per customer |
| AI research assistant logos | Elicit ~400K MAU, 2023 revenue ~$1M, $31M raised, $100M valuation (Feb 2025) [1]; Consensus raised $30M May 2026, 2.5M MAU [2]; Litmaps 900K+ registered researchers [3] | Primary disclos. |

**Interpretation.** Two anchor points to hold in mind simultaneously:

- **The consumer/individual-researcher end is small per user.** Elicit's Pro tier is $49/mo, Scale $229/user/mo annual ($588/$2,748) [1], Consensus sits near $10–20/mo [2], Undermind $16/mo [5]. MAU in the hundreds of thousands converts to low-to-mid single-digit millions in revenue — a category that supports a good company but not a momentum-scale venture off academic users alone.
- **The institutional end is large per seat.** Elicit is openly signaling $200K+ ACV enterprise accounts [1]; Benchling is the existence proof that research systems of record can carry ~$200M ARR at ~$175K ACV [22]; FutureHouse reports inbound from VP/C-level at 6 of the top 10 pharma companies for its research agents [17].

Reach's monetizable market is therefore **not** "researchers" as a mass. It is (a) AI-native research groups and labs running agents today (the category that did not exist two years ago), and (b) within 2–3 years, any organization whose R&D function runs semi-autonomous agents and needs audit-safety. Academia is the distribution channel, not the revenue line.

### 4.2 Demand signals (2025–2026)

- **Harms of no standard are visible.** Every serious lab running agents today improvises: Obsidian, wikis, ad-hoc folder conventions (your `research/` is literally the strongest design such a convention has produced — and it took you inventing a format), git repos full of prose nobody can diff mentally.
- **Verification/review is a named pain, publicly.** ICML 2026 orals debated "whether to automate peer review before we can evaluate it" [14]; Science reports reviewers being asked to check AI-submitted work they can no longer assess at scale [23]; arXiv and bioRxiv openly discuss "slop deluge" moderation collapse [15].
- **The agent side is hungry for a scratchpad.** Karpathy's design documents show the loop's weak point is the human-programmable boundary and the ledger (`results.tsv`) — a flat, single-metric log [12]. The moment research loops go multi-metric and multi-agent, TSV stops working and a graph starts being the right artifact.
- **Sharing is already being demanded upstream of productization.** FutureHouse's commercial spinout (Edison Scientific) exists because rate-limit demand outran capacity [17]; Elicit's shift from academic tooling to "evidence-backed decision infrastructure" for pharma/consulting/government confirms institutional pull [1].

None of these is proof of demand for *Reach specifically*. Together they indicate the pain surface is real, recently created, and growing.

---

## 5. Competitive landscape

Six clustered categories. The analysis that matters is not "who exists" but **what state each cluster leaves behind** — that is where Reach sits.

### 5.1 Cluster A — Literature Q&A / synthesis (adjacent, crowded, well-funded)

Elicit [1], Consensus [2], Undermind [5], SciSpace, Paperguide, NotebookLM, Scite.

- **What they own:** searching and summarizing *published* work. Elicit indexes 138M+ papers, handles systematic reviews, has an API/MCP surface; Consensus runs a "consensus meter" over its index; Undermind optimizes for recall on hard questions.
- **Funding strength:** Elicit $31M; Consensus $30M (May 2026).
- **What is left on the table:** none of them model *your* ongoing programme as a durable object. They consume literature, they do not accumulate project state. Elicit's own positioning ("evidence-backed decisions") explicitly frames it as a decision-support read layer, not a system of record.

### 5.2 Cluster B — Deep-research agents (frontier, growing fast, strategically feared)

OpenAI Deep Research, Gemini Deep Research (both app-level and the Interactions API `deep-research-preview-04-2026` / Deep Research Max), Claude Research, Perplexity [6][7].

- **What they own:** one-shot, cited, long-form reports; minutes-to-hours runtimes; now exposed as APIs ($1–$7/task for Gemini's agents).
- **Where the category is going:** "effort tiers are the new product" — the dedicated deep-research model is fading into *agent sessions with a dial* [7]. This is important: the unit of AI research output is moving from "a document" to "a session with history, context, and tool calls," which makes the *container* question (where does the state live?) more important and more open-ended.
- **Threat / opportunity:** These vendors could append "and produce a shareable research map" to their products — the biggest autoresearch-style feature gap they could close in a quarter. Reach's defense is neutrality and format ownership, not feature parity (developed in §7.2).

### 5.3 Cluster C — Autonomous discovery systems (Frontier labs + startups)

FutureHouse (PaperQA2, Falcon, Owl, Phoenix agents → **Robin**, published in Nature, May 2026 [17]); Edison Scientific (its commercial spinout, launched Nov 2025) with **Kosmos** ("six months of research in a day," ~80% self-estimate of finding accuracy); Google DeepMind **Co-Scientist** (multi-agent hypothesis ranking via tournament; tested across 100+ institutions; published May 2026) [8]; Sakana AI (AI Scientist 2024 → **Agentic Scientist**, Oct 2026, open-source scaffold; co-produced an ALIFE 2026 oral paper) [9]; AlphaEvolve (DeepMind, algorithmic discoveries) [14].

- **What they own:** full-pipeline hypothesis → experiment → analysis loops, deeply integrated into their own labs.
- **What they do NOT own:** a general container for *someone else's* research programme. These are closed, verticalized, and built around the operator's specific lab workflows — FutureHouse for wet-lab biology, Google for frontier science partners. They compete with Reach only at the level of "autopilot research" ambitions; they do not compete at the level of "the artifact layer."

### 5.4 Cluster D — Open-source research loops (your home turf)

Karpathy's `autoresearch` [12]; Sakana Agentic Scientist [9]; third-party AutoResearch frameworks [24]; bespoke OpenCode/Claude Code setups (yours). All open, all designed around a single loop, all produce **code + logs + prose nobody designed a viewer for**.

- **Implication:** this is the integration surface. A format that one or two of these harnesses can natively read/write, with zero setup, becomes the de facto standard for everyone downstream. OpenCode itself, being harness-agnostic and plugin-rich [25], is a natural first target.

### 5.5 Cluster E — Literature mapping / visualization (visually closest to you, functionally different)

Connected Papers, Litmaps (900K+ researchers, owns ResearchRabbit), ResearchRabbit, Inciteful, Citation Gecko [3][10].

- **What they draw:** graphs of **published papers**, positioned by citation/co-citation, with alerts for new publications.
- **What Reach draws that they cannot:** your **own project's epistemic state** — internal hypotheses, tests, evidence, provenance, what the agent claimed vs what was verified, cross-branch dependencies — including nodes that are *not papers at all* (experiments, math derivations, negative results, audits). These tools would need a new data model, not a feature, to add that. Litmaps and ResearchRabbit were built for literature review as a reading problem; Reach's graph is a *research-project planning-and-review* problem. Overlap in pixels, not in product.

### 5.6 Cluster F — Systems of record (the long-term adjacency)

Benchling (wet-lab ELN, "system of record for experiments," ~$210M ARR [22]); Zotero/Readwise-type reference managers; Obsidian/Notion for notes; arXiv/OSF for publication. All are systems of record for *some slice* of research. None is designed around agent-written state, hypothesis-graphs, or provenance for autonomous work. This cluster is where Reach eventually competes if it works — and the closest templates for its business model (see §10).

### 5.7 Summary table

| Cluster | Examples | Owns | Owns "my research programme's state"? | Owns review/provenance? | Threat to Reach |
|---|---|---|---|---|---|
| A Lit Q&A | Elicit, Consensus, Undermind, SciSpace | Search/summarize published lit | ✗ | Partial (citations) | Low–Med |
| B Deep Research | OpenAI, Gemini, Claude, Perplexity | One-shot cited reports | ✗ (ephemeral) | ✗ | **High** (absorption) |
| C Auto-Science | FutureHouse/Edison, Google Co-Scientist, Sakana | Full loops, own pipelines | Proprietary, verticalized | Internal only | Low (complementary) |
| D Open Loops | autoresearch, Agentic Scientist, OpenCode setups | Execution harness | ✗ (ad-hoc files) | ✗ | None — **partner surface** |
| E Lit Mapping | Connected Papers, Litmaps, ResearchRabbit | Global citation maps | ✗ | ✗ | Med (visual confusion) |
| F Sys. of Record | Benchling, Zotero, Obsidian, arXiv | Specific slices of research lore | Partial (per-slice) | Partial | Med (long-term) |

---

## 6. Gap analysis — the position Reach would occupy

Synthesizing §4 and §5, there are three things true simultaneously in late 2026 that together define an opening:

1. **Agents now produce structured, multi-week research output in the wild** (§4.2), across at least four independent open harnesses (§5.4), not counting proprietary systems that could use the same artifact internally.
2. **Nobody is standardizing that artifact.** The binding-constraint conversation in the field (verification, review, "slop," provenance [14][15][23]) is happening *around* the need for such an artifact, openly, without an obvious owner. Git-like windows are rare and they close.
3. **The incumbent AI-tools money is not pointed at it.** Cluster A is busy fighting for Q&A Escalation on the consumer; Cluster B is busy building effort dials and API-parity; Cluster C is busy with wet-lab validated pipelines. The "container for agent-run research projects" is a strategically unattractive target for anyone whose revenue comes from model consumption.

**One-line positioning, for the record:** *Reach is the neutral, open artifact standard and review layer for autonomous research — the Git + GitHub of agent-run research programmes.*

To be precise about where the value can concentrate, it is worth naming the four things this position would eventually need to own:

- **The format** (the Git): open spec, versioned, machine-writable, human-readable. Your FORMAT.md v2 is a candidate first draft, not yet a BCP-grade standard.
- **The harness integration** (the plumbing): agents write directly into the graph; re-crawl becomes "commit" (not "snapshot"); diffs over nodes/edges become first-class.
- **The review surface** (the GitHub): hosted, shareable, with review states (proposed / verified / rejected / superseded), provenance on every claim, and diff-against-last-visit. This is where user value and willingness-to-pay concentrate.
- **The sharing network** (the network effect layer): public research programmes as first-class links, browsable by researchers and citable by others. This is the part that compounds.

---

## 7. Critical assessment (the part that should cut)

### 7.1 Where the thesis is strong

- **The wedge is narrow and non-obvious to incumbents.** "Make deep research output a *folder-based graph* rather than a report" is not a feature any of Clusters A–C has an incentive to adopt first, for the same structural reason GitHub didn't build git: their revenue is tied to keeping users inside their own surfaces, not to making their artifacts portable.
- **Dogfooding is real.** Your two-week NN-research run is not a demo asset; it is a *reference case* demonstrating both the format and the workflow. Most claimed "standards" launch as abstract specs and die; yours launches as an existing, working research artifact. Publishing research/ together with the framework is the strongest single GTM move available to you (§13).
- **The format-first move has precedent and precedent protection.** Markdown, git, and OpenAPI all survived as open standards *because* the reference implementations were open and utilized by parties with no incentive to fork them.
- **B2B tail is real if it materializes.** Benchling-like economics do eventually exist for whoever is the system of record. If Reach becomes that for AI-run computational research, the ceiling is a category, not a tool.

### 7.2 Where the thesis is fragile — and the honest versions of each

1. **Absorption risk is your #1 strategic risk, and it is real.** Gemini's Deep Research already produces Canvas documents; NotebookLM maps sources interactively; Claude Projects and OpenAI Canvas are one feature-away from "research-programme container." The concrete counter-case you must be able to answer is *not* "they could copy you" (they could) but "**why would they want the artifact to be open and portable** — as opposed to lockable inside their ecosystem?" Your only durable answer is neutrality: a host that is not also an agent vendor can accept output from any harness. You will be wrong sometimes and should expect periods where a frontier lab ships a partial clone to applause. Plan for this by making the open spec the *defining* deliverable, not the viewer.
2. **Academic willingness-to-pay is close to zero for tools, and mostly structural.** Cluster A's history confirms it: Elicit priced academics low and is spending its capital escaping toward enterprise; Consensus is consumer-flavored; SciSpace pivoted. Reach should not build a business case on "researchers pay." It should build one on "organizations running agents require audit trails," which is where Benchling-shaped economics live. The individual academic user is a distribution and legitimacy asset, not a revenue line.
3. **Format cold start.** A standard nobody uses is a liability. There are two ways this resolves and both are expensive: (a) Reach wins hearts by single-player utility (the viewer, the spec, the reference project), (b) Reach fails to generalize beyond "pretty tree of my own notes," which is the low-resolution impression of what skeptics will say. The mitigation is not marketing; it is **being adopted by two open harnesses as their default graph output** (§5.4, §13). OpenCode is one; Karpathy's `autoresearch` result ledger is the other plausible one.
4. **Trust/provenance has to be earned, not claimed.** With 57% of 2025's published papers showing LLM fingerprints [16] and reviewers openly distrusting AI-assisted work [15][23], "agent says this is proven" is worth nothing. Reach's provenance layer must let a human *re-derive* a claim: what evidence, what experiment, what audit, where the raw artifact lives, which model/assertion steps, what a skeptical reader would check first. That is a product commitment, not a marketing line.
5. **Solo-founder + no GTM experience is a real constraint** — not on the thesis but on the path. The mitigation in §13 is designed to produce decision points instead of a company, so that if validation fails the cost is weeks, not years.
6. **The "visualization is a feature" trap.** Rather than have this stated by an investor, it is stated here: a graph viewer alone is worth maybe an open-source project and a Small Patreon, not a company. The business lives **entirely** in (a) format standardization, (b) harness write-integration, (c) hosted review/sharing, (d) enterprise audit. Any time spent polishing visualization beyond what dogfooding demands before those four exist is time spent on a feature, not a company.

---

## 8. Business model & monetization (with benchmarks)

Open-core is the only model consistent with the "neutral format" strategy. Revenue lives at the hosted/hosted-collaboration layer, not the core framework.

### 8.1 Model

**Free / open (core):**
- Open spec (FORMAT.md v3 with provenance & diff semantics) — MIT/CC-BY.
- Open-source crawler + viewer.
- Local, private use, forever free. No artificial limits.
- This is raw distribution and the legitimacy precondition for the format ever standardizing.

**Paid (hosted), per-seat SaaS:**
- Private/hosted research programme graphs.
- Review surface: diff-since-last-visit, comment threads on nodes, review state, structured sign-offs.
- Integrations (hooks into OpenCode, Claude Code, Gemini, Karpathy-style loops; GitHub-style "Connect a harness").
- Publishing/share links with granular access control (lab-internal, public, citable).

**Enterprise (2+ years out, only if seascale proves):**
- Provenance-signing and audit exports for regulated research functions (FDA/GxP adjacency is real in pharma, which is where FutureHouse saw 6-of-10 top-10-pharma inbound [17]).
- SSO, RBAC, on-prem/VPC deployment.
- This is where Benchling-style ACVs ($100K+) become possible [22].

**Structural (much later):** experiment/execution infrastructure (compute brokering, or first-class storage of experiment artifacts under the graph), shared-public-graph "research commons," possibly usage-based pricing on agent-time bookkeeping. Not on the critical path.

### 8.2 Pricing anchors (real, 2026)

| Comparable | Price point | Takeaway |
|---|---|---|
| Elicit Pro | $49/user/mo, Scale $229/user/mo (annual) [1] | Individual researcher ceiling is real but small |
| Consensus Pro | ~$10–20/mo [2] | Consumer research tooling; not a model to copy |
| Undermind Pro | $16/mo annual [5] | Solo-product pricing sits near $15–50 |
| Benchling (enterprise sys. of record) | ~$175K average ACV [22] | What "system of record" is worth per org, at maturity |
| Elicit enterprise signals | $200K+ ACV [1] | The ceiling exists at a smaller scale than Benchling |

**A pre-mortem on monetization that names both failure modes:** (a) launching paid seats before there is anything to pay for (the "system of record" must contain an irreplaceable state before a seat is billable); (b) building paid features for academics who will not pay. The discipline for the next 12 months: **charge only for hosted collaboration and review, never for the artifact itself, and do not ask academics for money.**

---

## 9. Go-to-market, calibrated to a solo technical founder

### 9.1 The wedge (single-player first)

The wedge is *not* "an AI research company." It is: **you already run two-week autonomous research programmes.** Make the loop visible for that, in public.

Phase 0 (now – ~week 4):
- Stabilize the format (provenance fields reshaped as needed; keep the core unchanged).
- Finish the two-week NN-research run, *inside the format, dogfooded honestly* — including errors, dead ends, and rejected hypotheses. The honest version is the asset.
- Publish three things together: the format spec, the framework, the reference research project. One cohesive artifact — a "reference programme."

Phase 1 (end of Phase 0 + ~6–8 weeks):
- **Harness write-integration is the whole product.** Build an OpenCode plugin/MCP server that lets a research agent *append to* the graph: new hypothesis node, new experiment node, result attaches to evidence, edge to provenance. From the agent's perspective this is just "an MCP tool / a set of file conventions." From the reviewer's perspective, this is the moment a graph becomes live.
- Also target Karpathy-style `autoresearch` users with a result-ledger → graph adapter, because the loop's `results.tsv` [12] is exactly the "flat file that stops scaling" story.

Phase 2 (validation, ~8–12 weeks):
- Put one real research programme live in public-read mode, with a shareable page.
- Distribution channels in order of plausibility: Hacker News (format/framework posts do well when paired with an interesting artifact), X's AI-research community, EleutherAI/agent-builder Discords, ICML/workshop-adjacent channels once there is a paper-shaped thing to show.
- Instrument retention but do not yet *push* product: measure whether anyone other than you returns to the graph.

### 9.2 Validation gates (kill-or-continue criteria)

Explicit, cheap, falsifiable. Each is designed so failure validly closes the idea rather than producing a founder's sunk-cost narrative:

1. **Dogfood gate (week ~4):** after the two-week agent run, can you answer "what changed, what's unverified, what should I look at first?" in under 5 minutes using only the graph? If not, the format is not the answer yet.
2. **Integration gate (~week 10):** one open harness (OpenCode or an `autoresearch`-style loop) writes the format natively, without you hand-holding it during the run.
3. **Stranger gate (~week 12):** ≥3 people not known to you have published or forked a research programme in the format, or ≥1 open harness has a PR adapting its output to the spec. (Counts must be organic, not prompted.)
4. **WTP signal (optional, ~week 16):** ≥1 organization or lab has *asked* to pay for hosting, private sharing, or enterprise features. Do not build paid features to elicit this; wait for inbound.

Proceeding to hosted SaaS work, or any startup formalization, should require at least gates 1–3 passing. If gate 3 passes strongly, this becomes a plausible seed-stage company and your institutional path (YC-style accelerator, or direct angel) becomes time-efficient; if only 1–2 pass, the framework remains valuable as open-source infrastructure with a modest community — a good outcome, not the one this document is written around.

---

## 10. Financial sketch (scenario table, deliberately un-glamorous)

Illustrative, for the founder's own eye, not a pitch. Assumes solo, bootstrap-first, US/EU remote.

| Phase | Time | Headcount | Investment | ARR trajectory | Goal |
|---|---|---|---|---|---|
| Validation (dogfood + integration + strangers) | 4–5 months | 1 | ~$0 (nights/weekends) | $0 | Gates 1–3 |
| Open-core host (hosted, share links, review) | months 5–10 | 1–2 | ~$15–30K (infra, possibly first angel or indie-fund-scale) | $0–3K | Prove retention on a real object |
| Seat pricing (labs, AI-native groups) | months 10–18 | 2–3 | $50–150K (angel) | $5–30K | ≥1 paying org; kill-or-fund decision |
| Enterprise audit/provenance (if ocean proves) | month 18+ | 3–6 | Seed ($1–2M) | $40K–200K | Second founder-class hire; category narrative |

**Bear case:** format stays a well-liked open-source project; no second harness adopts; no org money. Outcome: your own research benefits, community goodwill, ~zero financial loss.
**Base case:** two-harness adoption, public graph becomes known, seats sell to AI-native labs; a small real business or an acqui-able asset.
**Bull case:** enterprise audit demand materializes as agents pour into regulated research functions; Reach is the neutral layer they all need. This is the Benchling-shaped path and is the only case that justifies venture scale — and it is also the case most likely to be intercepted by Cluster B within 24 months, so it is not the case to bank on.

---

## 11. Brand — naming "Reach" into position

(Provided because you asked for it and it is cheap to get right; the strategy above does not depend on it.)

- **Reach signals** the right verbs for the product's actual job: reach the whole research field, reaching a conclusion, reaching (out to) collaborators.
- **Domain:** `reach.science`, `reach.so`, `reach.dev`, `reachgraph.com` are all plausibly available and beat name-forcing a .com.
- **Positioning line candidates, all usable copy rather than slogans:**
  - *The Git + GitHub of autonomous research.* (analyst framing; too loaded for a homepage)
  - *Every research programme deserves a graph.* (community-framing; understated)
  - *Bring AI research you can actually read back.* (review-framing; most customer-accurate)
  - *Where agents leave what they know.* (format-framing; the artifact story)
- Naming pitfall to avoid: do not build the brand around "visualization" — visualization is the feature that gets you in the door; **the memory of programmes** (their graphs, over time) is the brand.

---

## 12. What should change in the framework, given this analysis

Three design recommendations emerge from the market evidence, listed in priority order. They are structural, not cosmetic.

1. **Provenance as a first-class edge type.** Every claim-node should be able to point *backward* to evidence — experiment outputs, literature, citations, model/tool calls, human sign-offs. This answers both the integrity problem [15][23] and the enterprise audit case (§8.1). Without this field, the format is a note-taking structure; with it, the format is an audit artifact.
2. **Diff/version semantics at the graph level, not the file level.** "What changed since I looked at this graph last Tuesday" is the single most important feature for the review use case (§3, claim 2), and it is the one incumbent tools genuinely cannot match without inventing your data model. This should be designed into the spec (edge and node versioning) *before* the viewer polishes anything else.
3. **Harness-writer ergonomics.** Treat "the agent writes the graph" as the primary write path, and the human as the reviewer, from v3 onward. Concretely: the spec should define a minimal, append-only agent-write surface (a one-file batch operation or an MCP-exposed function) that adds nodes/edges without requiring the agent to understand the full schema. Every other spec change is downstream of this one, because adoption runs through harnesses (§13).

Out of scope for v3, explicitly, because it would slow the validation loop: permissions, RBAC, multi-tenant, commenting, compute integration. These are host features, not format features, and the format should stay minimal and boring.

---

## 13. Open questions for the founder

1. **What is the wedge domain?** The NN-representation programme is mathematically deep but will read as niche to agents-and-harness communities. Is there a second reference programme you can run in parallel that is closer to what early adopters care about (ML harness research, agent-behaviour benchmarks, etc.) without diluting the point?
2. **Which harness gets first-class treatment?** OpenCode is flexible and is already what you use; Karpathy's `autoresearch` has the audience you cannot buy. An adapter for both is cheap; being *the* graph of one of them is a decision.
3. **How open is "open"?** If the format is open but the host is proprietary, is that enough neutrality to survive a GitHub-shaped competitor? (Compare: GitHub built a $7B+ business on a 100% open standard. The precedent is reassuring, not complete.)
4. **Publish the research project, or keep it private?** Openness is a distribution asset and a reputation asset; it is not free (you will be reviewed by strangers). Recommended: yes, but do a provenance cleanup pass first.
5. **Do you want to found a company, or build the standard?** The validation plan in §9.2 is designed so both are honest outcomes. The single decision you should make in advance is *the cost ceiling* — if the answer to this question is "the standard, not the company," that should turn Phase 2 into community work rather than SaaS work.
6. **What is your personal tolerance ladder?** Specifically: are you willing to spend 12–18 months on this *before knowing* whether the enterprise tail (§8.1) is real? If not, the plan's phase order is wrong for you and the cheaper "publish the format, see what happens" path is the honest one.

---

## 14. Sources

Primary access date: 24 November 2026. Where numbers are self-disclosed by companies, they are treated as marketing-adjacent and marked "(self-disclosed)".

1. Elicit — Series A announcement ($22M at $100M, Feb 2025; 400K MAU, self-disclosed); ToolGPA company page (funding, pricing $12–$229/user/mo annual); Caplight/Dealroom profiles (revenue $1–10M range). elicit.com/blog/series-a; toolgpa.com/tools/elicit/company
2. Consensus — $30M raise (May 2026, 2.5M MAU self-disclosed); wetheflywheel.com/en/comparisons/elicit-vs-consensus-vs-undermind
3. Litmaps — litmaps.com (900K+ researchers, self-disclosed)
4. Taskade AI-research comparison table — taskade.com/blog/ai-research-assistants
5. Undermind — pricing; wetheflywheel.com and casrai.org guides
6. Google Gemini Deep Research — gemini.google/overview/deep-research; Google AI Studio, `deep-research-preview-04-2026` / Deep Research Max, Interactions API pricing, aistudio.google.com/docs/deep-research
7. Glasp, "Deep Research Tools" (effort-tier shift; Perplexity Sonar deep-research decommissioning); glasp.co/articles/deep-research-tools-compared
8. Google DeepMind — Co-Scientist announcement, deepmind.google/blog/co-scientist (multi-agent, 100+ institutions, published May 2026)
9. Sakana AI — The Agentic Scientist, pub.sakana.ai/agentic-scientist (Oct 2026, open-source, ALIFE 2026 oral paper)
10. HKUST LibGuides citation-mapping tool comparison (Connected Papers/Litmaps/ResearchRabbit capabilities); libguides.hkust.edu.hk
11. — (reserved)
12. Karpathy, `autoresearch` — github.com/karpathy/autoresearch (loop design; `program.md`; `results.tsv`); Fortune-reported outcomes (700 experiments/2 days, −11% training time) and Shopify's engineering writeup (shopify.engineering/autoresearch)
13. OpenAI — *Research acceleration: the jagged frontier* (Nov 18, 2026): 46% unattended success on 2–4h tasks (up from 23% in March), humans supply ideas, $2,400/day median agent spend, category-level unevenness (79% monitoring vs 29% environments). openai.com/index/research-acceleration-jagged-frontier; coverage at thenextweb.com and ppc.land
14. AGI House — *The Autoresearch Loop: A Research Brief* (July 16, 2026; ICML 2026 dominant theme; AlphaEvolve, Godlazha/Gödel Machine, Karpathy's 630-line reference; verification-as-binding-constraint). blog.agihouse.org/posts/autoresearch-research-brief
15. Times Higher Education — *How can research platforms deal with the 'slop' deluge?* (Nov 3, 2026; arXiv caps individual submissions; openRxiv moderation concerns). timeshighereducation.com
16. IEEE Spectrum — *I Used AI to Fake a Scientific Paper* (Oct 27, 2026; 57% of 2025 articles with LLM fingerprints; IEEE Access ~60K submissions/year; reviewer-invitation volume +50% since 2018). spectrum.ieee.org
17. FutureHouse / Edison Scientific — Announcing Edison Scientific (Nov 2025; "6 of top 10 pharma" inbound); Demonstrating end-to-end scientific discovery with Robin (Nature, May 2026); Announcing Kosmos (80% estimate of finding accuracy, self-disclosed). futurehouse.org
18. Market.us — AI for Scientific Discovery market ($4.7B → $34.2B, 21.9% CAGR). market.us/report/ai-for-scientific-discovery-market
19. MarketIntelo — Research Information Management market ($1.8B → $3.9B, 9.2% CAGR). marketintelo.com/report/research-information-management-market
20. Dataintelo — RIM market ($2.8B → $6.1B, 9.1% CAGR; inconsistent with [19]). dataintelo.com/report/research-information-management-market
21. Frost & Sullivan — LIMS market ($2.5B → $3.7B, 8.0% CAGR). store.frost.com
22. Sacra — Benchling company research (~$210M ARR, ~$175K ACV, ~1,200 customers). sacra.com/research/benchling-github-of-biotech
23. Science (AAAS) — *Can AI help solve the peer-review crisis?* (Sept 2026); *AI in scientific publishing* (July 2026). science.org
24. EvoMap Research — AutoResearch analysis (Django-repair case; evidence-loop framing). evomap.ai/research/autoresearch-evidence-loop
25. OpenCode — product documentation; agent/skill/MCP surface, session model. opencode.ai

---

## 15. Bottom line

The market is real and moving, the position is open, and the risks are concentrated and nameable rather than diffuse. What separates this from a standard "interesting AI-adjacent idea" is one thing: **if it does not work as a business, it still works as the missing infrastructure for the way you personally want to do research** — with the low-cost bootstrap structure reflecting that asymmetry (upside is uncapped, downside is a hobby).

The next quarter should therefore be spent inside the loop you already understand, not inside a pitch deck: finish the NN programme in the format, make one harness emit the format natively, ship three public artifacts together (spec, framework, reference programme), and let strangers' behavior — not your conviction — tell you whether this becomes a company.
