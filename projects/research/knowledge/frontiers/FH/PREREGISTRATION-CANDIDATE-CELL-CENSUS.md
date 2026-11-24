# PREREGISTRATION-CANDIDATE-CELL-CENSUS — realized cell count as a stratum-predicted cost invariant over the extended 8,821-net denominator (the cost key κ_c)

**Status: NOT-YET-FIRED DRAFT (λ125 creative lane, 2026-11-21 late
night). PROVISIONAL (§28). No H-number / λ-number assigned — the
orchestrator adjudicates promotion. Nothing in this file is a
FINDING; the novelty section is SCAN-GRADE ONLY.** Lane report:
audits/lambda125-creative-candidates/report.md §C-3.

## 1. The object (precise definition + scope)

The **cost key**:

  **κ_c(N) := (class(N), c(N))**

where **c(N)** := the number of cells of N's ON-BOX wall arrangement
restricted to the census box (all stored on-box wall lines of the
frozen census record, functional and non-functional alike —
geometric cells of the line arrangement, exact arithmetic,
incremental insertion with Zaslavsky deletion–restriction counting;
≤ ~12 lines/net at this architecture), and **class(N)** := the
λ114 coincidence-profile class (the declared T/M two-level atlas
coding, frozen). Three claims:

1. **The class→c concentration law:** the parameter-side stratum
   atlas PREDICTS the realized arrangement size (and hence the
   compiled-structure query cost class) WITHOUT building the
   region representation — a compile-decision rule for the
   S-structure (§27 leg ii: the boundary theory of when exactness
   is cheap, made predictive).
2. **The universe-scale reading of the c\* = 6 boundary datum:**
   the distribution of c over the extended 8,821-net denominator —
   what fraction of the universe lives in the measured S-wins
   regime (c ≥ c\*).
3. **The degenerate-class ordering:** degenerate machinery-risk
   strata have systematically smaller c (fewer live walls ⇒ fewer
   cells) than the fully-live generic stratum.

**Scope:** ALL 8,821 clean built nets (the λ121 extended
denominator; the frozen λ105/λ121 census records are the substrate
— per-net wall lines are stored, cell counts are NOT, first-hand
verified this lane). Exact arithmetic; 2D; descriptive for any cost
application; NO trained-scale claim (§27). If the CANON-EVAL probe
(C-1) fires first, κ_c gains its ops_SC1 column by the same join
(cross-instrument composition, registered here as a declared
optional column — no new bars on it in this probe).

## 2. Mechanism intuition (grounded in frozen data — no hand-waving)

- **λ115 (adjudicated):** the compiled S-structure is strict
  cheapest on 28/28 primary nets; S 15.12 mean-of-means exact
  ops/query vs D = 24.0 (D = 7w+10) vs L 60.44; **boundary datum
  c\* = c\*_D = 6 cells** — S beat both alternatives universally on
  the entire probed range 6–16 realized cells; the win's mechanism
  is arrangement coarseness (6–16 realized cells vs capacity up
  to 128 at w ≤ 5) and GROWS with width (~2.6× at w=5). What was
  NOT measured: how coarse the universe is — the c-distribution
  over the extended denominator is the missing column.
- **λ121 (adjudicated):** the census is complete on ALL 8,821
  clean built nets at 0.573× cost (1,067/1,067 rescued, 100%
  single-mechanism box_exceeds, byte-deterministic) — the
  denominator exists, frozen, with per-net exact wall lines.
- **λ114/H026 (adjudicated, λ116 §29 PASSED):** the class atlas
  already PREDICTS machinery behavior (build-fails 31×
  concentrated in P2A/GLUE, 140/140; census-incompleteness
  5.8×/5.2× on P2A/P2B; flat-richness decomposing 0.832 →
  mechanistic structural zeros by type). The natural next join:
  do the SAME classes predict the realized arrangement size?
  Both directions have live mechanisms: the CE-B parallelism-class
  structure (every census-architecture wall normal in one of four
  classes) and duplicate/dead structure make coarse arrangements
  plausible; but cell counts also depend on line positions, not
  just directions — whether c is class-predictable or
  net-idiosyncratic is GENUINELY OPEN, which is why both-way bars
  are frozen below.

## 3. The seed probe (CPU-minutes; both-way bars frozen)

**L1 — calibration (seconds, kill-bar):** implement the exact cell
counter (incremental arrangement insertion on the census box;
parallel/coincident lines merged per the census's own line
deduplication semantics) and validate it against the FROZEN λ115
n_cells for all 40 λ115 nets (frozen values include 6/7/10/…;
first-hand read this lane from results-pointloc.json). Expected
definitional subtlety: λ115's n_cells may be COMPUTATION-level
cells (piece-merged) while this counter is geometric — the
calibration MEASURES the definitional gap; both definitions are
then pinned and all bars below are evaluated on the GEOMETRIC
definition (c_geo), with the calibration join reported alongside.
If the gap is not cleanly explained by piece-merging, the probe
DESCALES to c_geo-only and says so (falsifier F1).

**L2 — the c-census (minutes):** run the counter over all 8,821
clean nets' frozen wall records (pure join + exact geometry; no
net rebuilds; ~ms/net → ≤ 5 min at nice 19). Output: the per-net
c column, joined to the λ114 class coding and the λ105/λ121 census
strata.

**L3 — the strata analysis (seconds):** per-class c distributions;
declared-coding ANOVA R² of c on class; the degenerate-vs-generic
median comparison; the descriptive c ≥ c\* fraction.

**Bars (frozen BEFORE any run):**
- **BAR-CLASS-PREDICT:** ANOVA R² of c on the declared class coding
  ≥ 0.50 AND every degenerate machinery-risk class
  (P2A/P2B/GLUE/KINK) median c ≤ fully-live-generic median c (the
  predicted ordering holds class-wide).
- **BAR-CLASS-SCATTER:** R² < 0.10 (c is net-idiosyncratic; the
  stratum atlas does NOT predict realized compute structure; the
  compile-decision rule dies — an honest registered negative).
- Middle outcomes (e.g. R² ∈ [0.10, 0.50), or ordering failing
  while R² holds): the registered third branch — the legs are
  reported SEPARATELY (R² leg and ordering leg never averaged);
  a flat-rich class at extreme c in both directions kills the
  ordering leg alone (falsifier F2).
- Descriptive (NO bar, frozen as descriptive): the universe
  fraction with c ≥ c\* = 6 (the S-wins domain at denominator
  scale) — expected high but measured, and it anchors any future
  "when-is-exactness-cheap" statement at universe scale.

**Falsifiers (named):** F1 — calibration mismatch with no clean
  definitional pin (descale to c_geo, reported, never silently
  re-scoped); F2 — a class whose internal c spread breaks the
  ordering while the R² leg survives (legs die independently);
  F3 — any counter disagreement with a hand-checked arrangement
  (red/green control nets: the λ115 n_cells cases + at least two
  constructed degenerate arrangements, e.g. a parallel-class
  arrangement with known count) — abort before any bar is read.

**Cost (honest):** L1 seconds; L2 ≤ ~5 CPU-minutes; L3 seconds.
**Total ≤ 10 CPU-minutes. No new builds; no new pinned stream; the
λ105/λ121 records are read-only substrate.**

## 4. Novelty pre-scan (SCAN-GRADE ONLY — PROVISIONAL; first-hand §29 gate owed before any FINDING-level claim)

Queries (2026-11-21 late night): "counting linear regions of a
fixed ReLU network exact algorithm Serra"; "number of linear
regions determined by weight degeneracy coincident hyperplanes
network". Nearest 3 works:

1. **Serra–Tjandraatmadja–Ramalingam, "Bounding and Counting
   Linear Regions of Deep Neural Networks" (ICML 2018)** — exact
   per-net region counting via a MILP one-tree formulation
   (already credited in-house as LEO-adjacent and in the
   region-counting survey context). Delta: they count per net for
   aggregate figures on trained MNIST configs; NO degeneracy-class
   join, NO universe census, NO predictability bars, NO cost/compile
   application. (Also relevant and credited: 2403.00860, exact
   parallel enumeration — same delta.)
2. **arXiv:2505.16716, "The Computational Complexity of Counting
   Linear Regions in ReLU Neural Networks" (2025)** — the
   definitions/#P-hardness survey (already engaged by λ116's H026
   gate). Delta: hardness of counting; no cohort census, no
   class-conditional statistics.
3. **Hanin–Rolnick 2019 and the arrangement-bounds literature
   (Montúfar 2013; Serra et al. 2018 bounds; Zaslavsky-based
   maxout bounds, e.g. 2104.08135)** — region counts as
   architecture/initialization aggregates and extrema; not
   per-net class-conditional exact censuses on a frozen universe,
   and never joined to a compiled-evaluation cost datum (c\* = 6).

**Verdict (scan-grade): SCOPED-NOVEL at measurement level** (the
join and its prediction bars are the delta; the counting itself is
classical + credited machinery, and on ≤ ~12 lines in 2D it is
trivial). Trap risk LOW-MEDIUM: the region-counting genre is
well-known and correctly credited; the residual trap is the
"realized vs activation-pattern cells" definitional family
(2505.16716's six definitions) — the probe pins its own geometric
definition and calibrates against λ115's frozen cells exactly to
avoid that swamp.

## 5. Dependency check (machinery + queue screen)

- Frozen substrates: λ105/λ121 census records (per-net exact wall
  lines + strata fields — first-hand verified this lane);
  λ114 class atlas coding; λ115 frozen n_cells (calibration
  targets) + the c\* = 6 boundary datum.
- New code: the exact geometric cell counter only (classical
  arrangement counting, ≤ ~12 lines; validated against frozen
  targets + red/green controls BEFORE any bar is read). No new
  builds, no pinned streams, no stateful builders.
- Queue screen: the queued chirotope count (CE-B follow-on)
  counts realizable arrangement TYPES (a different object);
  nothing queued measures per-net cell counts or the class→c
  join; H026's registered follow-ons are the certification-depth
  repair (discharged by λ121) and the composition rider — not
  this. NOT gated on exp-042, λ123, or the exp-039 integrity
  sweep (the census records are independent of the keys file).
- Untouchables honored: read-only on all frozen records; no
  exp-042, no λ123 contact.
