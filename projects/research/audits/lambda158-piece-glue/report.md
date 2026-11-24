# λ158 (unit 174) — H024 PIECE-LEVEL VARIANT lane (the λ152 register's H024
# adjudication DOSSIER, e7273bb lineage; the λ157 adjudication 32e3d66
# firing decision): glue equal-term CELLS in the λ135-derived location
# structure over the SAME region representation — the compile-PRODUCT
# granularity attack on λ135's registered 1.21× per-query gap

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the
  write-first mandate, BEFORE any implementation or run. Bars below are
  set by THIS lane (the dossier ruled the FAMILY and left the numeric
  thresholds to this skeleton, per the wave-9 pattern); they are frozen
  at THIS commit and never shopped.
- **Fired**: 2026-11-22, by the orchestrator per the H024 dossier
  (`audits/lambda152-creative-candidates/report.md`
  l.353–415, the "ORCHESTRATOR DATED LAYER (2026-11-22, ~07:10 CET) —
  the H024 adjudication DOSSIER") and the λ157 adjudication
  (`audits/lambda157-derive-skip/report.md` l.608–668, commit 32e3d66:
  "H024 FIRING DECISION EXECUTED: λ158/unit 174, query-side frame
  primary + composite branch pre-registered on the walk's measured
  size-scaling"). BOTH read FIRST-HAND in full BEFORE this skeleton.
- **Lane**: λ158 / unit 174. Results PROVISIONAL (§28 two-hands) until
  the orchestrator's first-hand adjudication.
- **Mode**: minutes-scale compute lane (≤ 15 CPU-min hard ceiling, nice 19).
- **Coexisting lanes**: λ159 (wave-10 creative-candidates scan, unit 175)
  has LANDED (its register b5d1ed3 + its covering CRITIC-PROTOCOL
  amendment record BOTH consumptions λ158/174 + λ159/175 → NEXT FREE
  λ160/176) — NOT touched by this lane, and this lane writes NO ledger
  amendment per the λ153/λ154 concurrent-pair precedent. exp-045 (H009)
  may still hold the heavy slot elsewhere — untouched. The untracked
  `verify-output.txt` at repo root is NOT this lane's and is never
  staged.

## 0. The record read FIRST-HAND (done before this skeleton)

1. The H024 dossier (λ152 report l.353–415): the object (l.374–384),
   the composition ruling (l.385–397), the firing frame (l.398–411).
2. The λ157 adjudication (l.608–668): the graded middle, the firing
   decision, the composite's measured rationale (walk 0.42–0.44× at 7
   walls; assembly-dominated 64.8–72.8%).
3. The frozen landscape, re-verified at the machine records this date:
   - **λ115** (`audits/lambda115-point-location/results-pointloc.json`
     + report l.190–212, l.506): S strict cheapest of {S, D, L} on
     28/28 primaries; mean-of-means S 15.1238 (range 11.95–16.97) vs
     D 24.0 vs L 60.4455; **c\* = c\*_D = 6 cells** under the frozen
     operationalization (l.207–210: the smallest cell count such that
     every net with n_cells ≥ c\* has S_mean < D_mean); G1 clean
     52,185/52,185. The op convention (l.276–279 via the λ135 §6
     transcription, verified in λ115's run_pointloc.py source): 1 unit
     per exact rational mul / add-sub / cmp; integer/index control
     flow uncounted; per-net cost = MEAN over the frozen Q(net); dual
     counters (site + CountingFraction) must agree per query.
   - **λ135** (`audits/lambda135-s-form/results-l135.json` + report
     l.481–573): the derived location structure S′ uniformly dearer
     than S — **S′/S span 1.0063–1.4769, mean 1.2085 (the 1.21× gap)**;
     derived subdivision **6–22 cells vs λ115's 6–10**; the mechanism:
     the stream stores every certified kink wall incl. zero-hinge
     walls; the frozen exact per-net columns read this lane:
     `mean_S_derived` (S′), `mean_S_frozen_exact` ==
     `lambda115_refixed_mean_S` (S, the merge-fixed recomputation —
     the column λ135's own bars read), `perq_ops_S`, `derived_cells`,
     `derive_ops_total` (derive′), `Qstar_derived` (Q\*′).
   - **λ148** (adjudicated BAR-MINIMAL-ALREADY, via the dossier): the
     gap is PRODUCT-STRUCTURAL, not line-count — the substrate side is
     closed; the λ143 adjacency gate DISCHARGED; gluing is the live
     route on the product side.
   - **λ157** (`audits/lambda157-derive-skip/results-l157.json` +
     report §11, adjudicated 32e3d66): the enumeration-free walk
     reproduces the frozen λ135 product EXACTLY at **0.42–0.71×
     derive′**; the compile cost LOCALIZES in product-assembly
     (64.8–72.8% of total; assembly alone exceeds 10×build on 28/28);
     the walk's advantage grows with arrangement size (7-wall nets at
     0.42–0.44×). Frozen per-net columns: `derive_skip_ops_total`,
     `derive_skip_phases`, `mean_S_derived_exact`, `pi_clean`.

## 1. THE OBJECT (dossier verbatim + this lane's operationalization)

**Dossier verbatim (l.374–384)**: "glue equal-term CELLS in the
λ135-derived location structure over the SAME region representation —
the compile-PRODUCT granularity attack on λ135's registered 1.21×
per-query gap (S′ uniformly ~1.21× dearer than S; the derived
subdivision 6–22 cells vs λ115's 6–10; the all-kink-walls mechanism —
the stream stores every certified kink wall incl. zero-hinge walls).
λ148's BAR-MINIMAL-ALREADY closed the SUBSTRATE side (the gap is
product-structural, NOT line-count) — which DISCHARGED the λ143
adjacency gate and makes the gluing the live route on the product
side."

**Firing frame (dossier l.398–408 + the 32e3d66 ruling, binding)**:
QUERY-SIDE PRIMARY — does gluing equal-term cells close or narrow the
1.21× per-query gap, or recover/beat S? COMPOSITE SECONDARY
(pre-registered, not WIN-contingent): the glued product compiled by
λ157's enumeration-free walk — the coarser glued product is the walk's
best case per the measured size-scaling. The c\*″ boundary-datum
sharening co-reported (descriptive).

**Operationalization (frozen here, BEFORE any implementation):**

- **Equal-term** := two cells' stored piece expressions are the SAME
  affine function: the canonical term triple `((t0, t1), tb)` (exact
  Fractions, the λ135 D5 fit / λ157 composed-piece canonical form)
  is EXACTLY EQUAL component-wise. Both terms come from the same
  canonical construction, and an affine function is uniquely
  determined by its values at 3 non-collinear points, so triple
  equality IS function equality; no normalization is applied or
  needed.
- **Adjacent** := the two cells' closed polygons share a boundary
  SEGMENT of positive length (their edge sets contain edges on one
  common geometric line with overlapping parameter intervals of
  positive length). Vertex-touching is NOT adjacency. Cells that are
  equal-term but NOT adjacent are NEVER merged (a location region must
  be geometrically contiguous; non-adjacent merging would be an
  undeclared shortcut — F3).
- **Glue** := merge adjacent equal-term cells when — and only when —
  the union is representable in the SAME region representation (see
  §4 GA5): the merged region is a single convex H-polygon cell in the
  λ115 impl-A convention (cons + one term), passable to the VERBATIM
  `build_structure` / `eval_S` machinery. The convexity constraint is
  the representation's own boundary ("over the SAME region
  representation", dossier verbatim), NOT a shortcut: a merge whose
  union is non-convex is RECORDED as blocked (census), never forced,
  and never approximated.
- **The glued structure's point-location query** := EXACTLY λ115's
  eval_S, unmodified: slab binary search (1 cmp per boundary test) +
  per-slab separator binary search (2 mul + 2 add + 1 cmp per test) +
  the located region's single affine term (2 mul + 2 add). Gluing
  changes the INPUT partition (fewer, coarser regions ⇒ potentially
  fewer slab boundaries and separators); the query MACHINERY and its
  op convention are byte-identical to λ115/λ135/λ157.

## 2. THE FROZEN BARS (both-way, numeric, frozen at THIS commit)

The dossier ruled the family (BAR-GLUE-RECOVERS / BAR-GLUE-NOGAIN,
l.404–408) and left the thresholds to this skeleton. Thresholds below
are grounded in the frozen landscape numbers (§0) and are frozen HERE.

- **BAR-GLUE-RECOVERS** — fires iff **clause 0 (product-identity
  clean, §2.1 PI battery, 28/28)** AND (clause R1 OR clause R2):
  - **R1 (recovers/beats S)**: on **≥ 20/28** primaries,
    glued_mean(N) ≤ frozen_S_mean(N) — per-net EXACT-Fraction
    comparison of the glued structure's mean per-query ops against
    the frozen λ115 S column (`mean_S_frozen_exact`, cross-checked ==
    `lambda115_refixed_mean_S`, the same comparator λ135's bars
    read).
  - **R2 (halves the gap)**: on **≥ 20/28** primaries,
    ν(N) := (S′_mean(N) − glued_mean(N)) / (S′_mean(N) − S_mean(N))
    ≥ **1/2** — gluing closes at least half of the registered
    per-net gap. (Denominators are > 0 on 28/28 by the frozen span
    S′/S ∈ 1.0063–1.4769, all strict; ν > 1 records a beat, never
    clipped.)
- **BAR-GLUE-NOGAIN** — fires iff (structural arm OR cost arm):
  - **Structural arm**: the merged-cell census is ZERO on 28/28 — no
    equal-term adjacent pair exists anywhere; the 6–22 subdivision is
    TERM-ESSENTIAL. Reported honestly as the gap's mechanism datum.
  - **Cost arm**: on **≥ 20/28** primaries, glued_mean(N) ≥
    (49/50)·S′_mean(N) — merges exist but move the per-query cost by
    less than the declared noise margin (2% of S′; the op counts are
    exact integers, so the margin reads as a declared smallness
    threshold, not measurement noise).
- **GRADED MIDDLE (pre-committed third reading, the λ153/λ157
  precedent)**: neither bar's threshold is met AND product-identity
  is clean → the measured map stands as the result. **Reporting rule
  declared in advance**: the per-net census table (adjacent pairs,
  equal-term pairs, merges done, merges blocked non-convex, glued
  cell counts), the per-query means (glued vs S′ vs S) with the
  narrowing fractions ν, the c\*″ sharpening, the mechanism split
  (merges on zero-hinge walls vs flat-cancellation walls vs blocked),
  and the composite co-report (§2.2) — NEVER elevated, no bar
  shopped, the frozen thresholds stand.
- **Kill/falsifiers (binding, both-way)**:
  - **F1 product-identity KILL**: the glued structure's evaluation
    diverges from f on the frozen λ115/λ135 query set Q(net) on ANY
    net (G1), OR the per-query glued value diverges from the frozen
    derived structure's value (refinement consistency), OR the plain
    and CF glue runs produce different glued structures, OR the
    red/green validator fails to fire, OR any BG2/BG3-style
    partition gate fails on the glued structure — any of these on any
    net = KILL, recorded per net with the diverging cell/query
    identified, ALL BARS MOOT (the λ135 G1 discipline; the dossier:
    "the product-identity kill-bar (the glued structure evaluates f
    exactly on the frozen λ135/λ115 query sets — G1-class)").
  - **F2 dual-counter/abort**: site-level vs CF arithmetic-level
    disagreement on any new-code phase (glue), or per-query
    disagreement on any measured column → ABORT the run, record.
  - **F3 undeclared shortcuts VOID the probe**: (i) merging cells
    whose terms are not exactly equal (asserted at every merge; the
    merged region's term is asserted == both source terms); (ii)
    merging non-adjacent cells; (iii) dropping any cons entry whose
    line is not the shared line (asserted per merge); (iv)
    re-deriving the cost model instead of measuring it (every bar
    input is a measured exact-integer/exact-Fraction column over the
    frozen query sets — no analytic model anywhere in a decision
    path); (v) skipping or post-hoc editing the census; (vi) hiding
    blocked merges.

### 2.1 Bar-reading operationalization (exact integers/Fractions only)

- **glued_mean(N)** := mean over the FULL frozen Q(net) of
  eval_S(glued_struct(N), q) total ops (mul+add+cmp), measured under
  the λ115 op convention VERBATIM with dual counters per query; exact
  Fraction; the mean seeded F(0) (the λ157 bring-up-bug lesson).
- **S′_mean(N), S_mean(N)** := the frozen λ135 columns
  (`mean_S_derived`; `mean_S_frozen_exact`), read from
  results-l135.json and cross-checked against the recomputed
  per-query D anchor (R3) and the λ157 record's
  `mean_S_derived_exact` joins.
- **PI battery (clause 0 / F1)**: (a) glued eval values == net_eval
  on Q(net), 0 mismatches, every net; (b) per-query glued value ==
  the λ135-derived structure's value (both are f exactly; a
  disagreement localizes the divergence); (c) the λ135 re-derivation
  itself reproduces the frozen product (cell count ==
  `derived_cells` == λ112 `n_cells_dimS`; per-query ops ==
  `perq_ops_S` PER QUERY, list equality; mean_S′ == frozen) — the
  λ157 PI gate (a)/(b)/(b2) verbatim, ensuring the glue INPUT is the
  frozen product; (d) GLUE-COV: for every query, the located glued
  region is the UNIQUE glued region whose cons the query satisfies
  (exact, uncounted battery); (e) red/green: all glued terms
  perturbed (+1 on tb) in a copy → mismatches == n_query per net
  (else the validator is insensitive → RUN-INVALID); (f) plain vs
  CF glued structures byte-equal (struct_divergences empty).
- **Census (per net, recorded BEFORE any bar read)**: n_adj_pairs,
  n_equalterm_pairs, n_merge_attempts, n_merges_done,
  n_merges_blocked_nonconvex, n_glued_cells, and the per-merge
  records (dropped line's wall indices; each dropped wall's γ; the
  in-flat-triple flag; blocked/merged). The census is the NOGAIN
  structural arm's input and the mechanism table.
- **c\*″ (descriptive, co-reported)** := per the λ115 c\*
  operationalization transposed: the smallest glued-cell count such
  that every primary with n_glued_cells ≥ c\*″ has glued_mean <
  frozen_S_mean ("always wins" if that holds at c\*″ = 1; "not
  crossed" if no such count exists within the cohort). Never gating.

### 2.2 THE COMPOSITE BRANCH (pre-registered, NON-GATING — declared
with justification)

**Object**: the glued product compiled by λ157's enumeration-free
walk — the declared composition (dossier l.385–397; λ152 register
§C-4 item 5). The composite pipeline := λ157's derive_skip VERBATIM
with ONE dated declared insertion: after the pieces phase (P), a GLUE
phase (§4 GA1–GA6 over the walked cells with their composed terms);
the verify phase (V) then runs λ157's `verify_cells` VERBATIM over
the GLUED cells (the λ135 D5 affinity semantics at the glued
polygons' interior midpoints, edge midpoints, and vertices); the
assembly phase (A) runs the VERBATIM `build_structure` over the
GLUED cells. Phase totals: d2_gens + walk + pieces + glue + verify +
assembly = **composite_skip_total**. λ157's A-RIDE secondary is NOT
part of the composition (declared; it was λ157's own secondary).

**Co-report**: per net, composite_skip_total and its phase
decomposition vs λ157's FROZEN columns (`derive_skip_ops_total`,
`derive_skip_phases`) — the assembly shrinkage (the 64.8–72.8%
dominant phase over coarser cells) and the glue phase's added cost
stated exactly; the walk's size-scaling claim (the coarser glued
product is the walk's best case) measured, not asserted.

**Composite falsifiers (own discipline, non-gating for the primary
bars)**: composite product-identity — the composite's glued structure
must be byte-identical to the primary's glued structure
(struct_divergences empty, 28/28; a divergence is F1-grade recorded
per net); composite G1 clean on Q(net); composite F2 (site == CF on
the glue phase, with copied-machinery shares identified exactly, the
λ157 verify-phase pattern); composite F3 (no 2^n enumeration inside
the composite pipeline — the imported λ157 ENUM_GUARD asserted
untouched, exactly as λ157 did).

**Non-gating justification (declared)**: (i) the registered pain the
bars own is the QUERY-side gap (the dossier's primary frame); (ii)
λ157's graded middle is the adjudicated compile-side datum — the
composite's compile-cost comparison has no frozen bar to read
against (there is no registered glued-compile column), so it is
reported as the declared composition's measured rationale, feeding
the orchestrator's next adjudication, exactly as the dossier
pre-registered the branch "on the walk's measured size-scaling".
Its numbers NEVER gate the primary bars, and no composite "win" is
claimed without an adjudicated bar.

## 3. Prompt-fidelity / scope notes (recorded BEFORE any work; the
λ135 §2 / λ150 §2 / λ157 §3 discipline)

1. **The corpus param-generation clause** (LCG(20261120), draws
   14(k−1)..14k−1, v = draw%5−2) applies to CORPUS-side net
   constructions. This lane constructs NO nets: the 28 primaries
   arrive via the frozen loader path (`fc1.random_net(k)[0]`, the
   exp-038 generator, pinned at run_fc1.py l.86–110 — the exp-038
   convention, NOT the corpus LCG, correctly so), and every
   consumption is pinned by the R1/R2/R3/R4 substrate anchors. No
   corpus net is constructed anywhere in this lane.
2. **The stream is never modified.** The glued structure is a
   COMPILED derivative of the frozen FING-SC1 stream (the λ112
   object); the stream's content, the wall inventory, and the all-
   kink-walls storage policy are untouched (λ148's substrate-side
   closure respected — this lane attacks the PRODUCT side only).
3. **The λ115 comparator caveat carried verbatim** (λ135 report
   l.560–567): λ115's build_ops presupposes the region-rep build
   (uncounted by λ115). The primary bars do not read compile costs;
   where the composite co-report touches build/derive columns, the
   caveat carries.
4. **No wall-clock claim (§27)**; wall-clock fields recorded as context
   only, never gating.
5. **λ136-incident standing rule**: `probe_pair87.py` is NOT needed
   by this lane (no meet-search anywhere) and is NEVER imported —
   declared here, verified by grep at implementation.
6. **λ159's register note honored**: 2609.31380 (region-reduction by
   neuron merging — flagged as "the nearest NN-side genre to the
   λ158/H024 gluing line; the engagement duty recorded for that
   line's own novelty pass") is engaged FIRST-HAND in §10 this lane.
7. **The ledger**: this lane writes NO CRITIC-PROTOCOL amendment —
   λ159's covering amendment (λ158/174 + λ159/175 → NEXT FREE
   λ160/176) covers both consumptions per the λ153/λ154 precedent.

## 4. THE GLUE ALGORITHM (FROZEN at this prereg, BEFORE any
implementation — specified to the last convention)

Input: the derived cells of net N (cons, combo, term — the canonical
λ135 layout: wall constraints in STORED wall order, each with the
cell's sign, then the 4 box constraints in box_cons order; asserted
per cell) from the λ135-machinery re-derivation (`derive_structure`,
the frozen product source — PI gate §2.1(c) proves it IS the frozen
product); plus the stream's walls (for census wall identification)
and M. The net / region rep / net_eval are used ONLY for substrate
reconstruction and the verification battery — NEVER inside the glue.

- **GA1 (polygons)**: per derived cell, poly = `cell_vertices(cell)`
  (copied λ115 machinery; copied-convention cost, CF-only).
- **GA2 (edge lines)**: per cell, per polygon edge (p, q) (consecutive
  CCW vertices), the constraint lines carrying it: entries (a, bb) ∈
  cons with a·p == bb AND a·q == bb — a dated variant of λ115's
  `cell_edge_pieces` matching loop (copied-convention, CF-only).
  Line key: the geometric line (a[0], a[1], −bb), sign-canonicalized
  (first nonzero of (a[0], a[1]) made positive; exact Fractions);
  key equality == same geometric line (covers coincident walls).
  Edge parameter interval: x-extent if a[1] != 0 else y-extent.
- **GA3 (adjacency)**: two DISTINCT live regions are adjacent iff
  some edge of A and some edge of B share a line key with parameter
  intervals overlapping in positive length. (For the derived cells —
  a partition of the box by a line arrangement — such shared
  segments are necessarily cross-side walls; box-line sharing at
  positive length is impossible by tiling. Asserted at run: every
  shared line carries ≥ 1 wall index.)
- **GA4 (equal-term)**: term triples exactly equal (§1) — determined
  by grouping the stored canonical terms (data lookup on exact
  stored values, uncounted, the CF.__eq__-uncounted convention).
- **GA5 (merge, with the exact representability check)**: for an
  adjacent equal-term pair (A, B) with shared line ℓ:
  candidate cons := the canonical-order entries [wall w's entry with
  the common sign, for every wall w whose line ≠ ℓ] + [the 4 box
  entries] — asserted: A's and B's entries not on ℓ are IDENTICAL
  (incl. signs; adjacency implies agreement on every wall off the
  shared line); every DROPPED entry's line == ℓ (F3-iii). The
  candidate intersection is convex by construction and contains
  A ∪ B. **Validity (exact, both required)**:
  (i) every vertex of A and of B satisfies ALL candidate cons
  (inside-or-on, exact);
  (ii) shoelace area(candidate polygon) == area(A) + area(B)
  (exact Fractions; A, B interior-disjoint).
  (i)+(ii) ⟹ the candidate == A ∪ B as point sets: (i) + convexity
  give A ∪ B ⊆ candidate; any extra point of candidate would have
  positive area (both sets closed), contradicting (ii). Valid →
  merged region {cons: candidate, term: the shared term, poly:
  candidate polygon, members: union}; the merged term asserted ==
  both source terms (F3-i). Invalid → **blocked merge** (recorded,
  never forced, never retried with a different drop set).
- **GA6 (deterministic loop + fixpoint gate)**: live regions seeded
  with the derived cells in frozen order; REPEAT: changed = False;
  scan pairs (i, j), i < j, in current list order; if live[i],
  live[j] are GA3-adjacent (recomputed on CURRENT polygons) AND
  GA4-equal-term AND GA5-valid: merge (the merged region replaces
  live[i]; live[j] removed; list order otherwise stable), changed =
  True; UNTIL a full scan makes no change. **GLUE-FP gate (asserted
  at end)**: no remaining pair is (adjacent ∧ equal-term ∧ valid) —
  the fixpoint invariant; a failure is an implementation bug (F2
  grade, abort). The greedy is deterministic (reproducible; plain
  and CF runs byte-equal); global merge-maximality is NOT claimed —
  blocked-merge interactions are handled by the loop, and the
  fixpoint is the declared, honest terminal state.
- **GA7 (glued structure)**: `build_structure(glued_cells, M)`
  copied VERBATIM (the λ115 impl A with the dated λ135 merge-fix,
  which the pinned λ157 module's copy carries) — incl. its BG2
  trapezoid-sample uniqueness and BG3 in-slab y-order asserts. Query
  machinery unchanged (§1).
- **GA8 (census)**: §2.1 census columns + per-merge records; the
  mechanism split: merges whose dropped line carries a zero-hinge
  wall (γ == 0) vs merges on all-nonzero-hinge lines (flat-piece
  cancellations) vs blocked.

### 4.1 Cost accounting (the λ115/λ157 convention, frozen)

- **New glue code** (GA3 interval overlaps, GA5 validity checks,
  candidate construction arithmetic, area shoelace): SITE counters +
  the CF wrapper, per-phase assert site == CF (F2), the λ157 §4.2
  discipline. No rational SORTS anywhere in new code (all orderings
  are structural: wall indices, list positions).
- **Copied code** (cell_vertices, GA2 matching, build_structure,
  eval_S, the λ135 derive_structure battery, f_stream): CF-counted
  with copied-machinery shares identified by counted sub-windows
  (the λ157 `_counted_fstr` pattern) where they sit inside a dual-
  asserted phase window; plain-vs-CF structure equality asserted.
- **glue_ops / assembly_glued_ops (primary, context columns)**: the
  glue phase + the glued build_structure, CF-counted, reported per
  net; the primary bars never read them.
- **composite_skip_total**: §2.2; div tallies included in totals
  exactly as λ157's `_tot` does.

### 4.2 λ157 import decision (read FIRST-HAND, declared safe + pinned)

`l157_derive_skip.py` import side effects read first-hand this lane:
main-guarded (l.2206); module-level execution is READ-ONLY (loads
run_fc1.py via importlib exec — main-guard verified at l.595; opens
results-l112/l115/l135 JSONs; binds ENUM_GUARD = {"cells_of_calls":
0}; sets sys.dont_write_bytecode). No writes, no dumps, no network.
**Decision: IMPORT the pinned module** (importlib spec from path),
NOT a copy — the composite needs λ157's walk/pieces/verify machinery
byte-exact, and the established lane pattern permits importing safe
pinned modules (the register's dependency check). Pin: sha256
41ba22c0cb66cc003b52a0022f3bcc288b37ccdf17df21ddeef5cda53b393f38
asserted at load; the frozen JSON substrates additionally sha-pinned
(results-l112 c47864c7…, results-l135 24f6b6fb…, results-pointloc
b5efb687…, results-l157 da0f042c… — full digests in the runner).

## 5. PRE-ANALYSIS FROM THE FROZEN COLUMNS (honest, arithmetic on
frozen data only, recorded BEFORE any run — the λ157 §5 precedent;
the bars still read VERBATIM BOTH WAYS after measuring)

1. **The zero-hinge census is NOT a free merge guarantee.** From the
   frozen λ112 coefficients (read this lane): the zero-hinge walls
   per net are 0–5 (e.g. rand23 has 5 of 6 walls zero-hinge; 9 nets
   have none), and **every zero-hinge wall of the cohort is INSIDE a
   flat triple** (n_zero_notinflat = 0 on 28/28). Across such a wall
   the hinge contribution is constant (γ = 0) but the flat-generator
   piece can switch (the max(0, U, V) selection depends on the bits
   of the triple's own lines) — equal terms across a zero-hinge wall
   hold only where the generator is INACTIVE on both sides or the
   piece happens not to switch. The census is therefore genuinely
   OPEN: a structural-arm NOGAIN (census zero everywhere) is a live
   possibility, and so is a substantial merge count.
2. **Even a full zero-hinge cleanup need not reach S.** λ135's
   subdivisions and λ115's are INCOMPARABLE refinements (λ135 report
   l.545–548: λ115's cells use computation walls the stream does not
   carry and merge/drop kink walls the stream does) — glued-S′
   removes the stream's own redundancies but keeps every
   nonzero-hinge stream wall λ115's structure may not have. R1
   (recover/beat S) is NOT arithmetically guaranteed by any census
   outcome; R2 (halve) is the weaker honest target. Both read as
   measured.
3. **Per-query cost direction**: gluing only removes regions and
   separator lines from a fixed representation; the analytic
   expectation is a weakly DECREASING per-query mean. This lane
   MEASURES the columns (F3-iv forbids deciding from the model); the
   expectation is recorded here only so a measured INCREASE would be
   reported as an anomaly, never smoothed.

## 6. The substrates (frozen, located first-hand)

- `audits/lambda112-bytes-sc1-census/` — the FING-SC1 stream
  convention + storage columns + n_cells_dimS (R1/R4 anchors).
- `audits/lambda115-point-location/` — the op convention + build-ops
  + query sets (make_queries, q_counts/n_query anchors) + the S/D/L
  columns.
- `audits/lambda135-s-form/` — the derivation machinery + the frozen
  S′/S columns (results-l135.json).
- `audits/lambda157-derive-skip/` — the imported pinned module (§4.2)
  + the frozen derive_skip columns (results-l157.json) + the
  composite machinery (walk/pieces/verify/assemble).
- Frozen loaders imported UNMODIFIED: `experiments/exp-028-hinge-
  expansions/run_fc1.py` (main-guard verified by λ115/λ135/λ157 and
  re-verified this lane at l.595) → reps (net_eval, build,
  tropics). `probe_pair87.py` NEVER imported; `probe_l92.py` NEVER
  imported; `l78-fg-p1-verify2.py` NEVER imported.
- Stream reconstruction: the frozen per-net stream rebuilt by the
  frozen serialization path and pinned against the frozen anchors
  (the λ157 build_stream R1 battery, via the imported module) —
  reconstruction cost NOT part of any counted phase.

## 7. Verification battery (pre-committed; λ135/λ157 inherited + the
glue's own gates)

- **R1 (λ112 substrate regression)**: 28/28 anchors as λ135/λ157 ran
  them (bytes_SC1, coefficients, meta, flat-point concurrence).
- **R2 (λ115 query-set regression)**: rederived λ115 cells +
  make_queries reproduce frozen q_counts / n_query, 28/28.
- **R3 (λ115 D-column regression)**: eval_D per-query ops == frozen
  perq_ops D column, per query, 28/28; mean_D == 24 exact.
- **R4 (enumeration anchor)**: λ135 re-derivation cell count ==
  frozen λ112 n_cells_dimS AND frozen λ135 derived_cells, 28/28.
- **PI (product identity — the KILL-bar, F1)**: §2.1 clause 0 gates
  (a)–(f). ANY divergence = KILL, recorded per net, never patched.
- **G1**: glued eval == net_eval on the FULL frozen Q(net), 28/28,
  0 mismatches; G1.2 CF dual counters per query; G1.3 red/green
  sensitivity (all-terms perturbation → red == n_query per net).
- **GLUE-COV**: per query, the located glued region is the unique
  cons-satisfying glued region (exact, uncounted).
- **GLUE-FP**: the fixpoint invariant (§4 GA6), per net.
- **ADJ (mechanism battery, composite context, uncounted)**: for
  every adjacent pair of the walked subdivision (merged or not), the
  D5/composed term difference equals the coefficient-side prediction
  (2·Σ_{w on line} ε_w γ_w)·ℓ + Σ_e β_e·Δpiece_e — the equal-term
  census's mechanism verified exactly where it fires.
- **Composite PI**: composite glued structure byte-equal to the
  primary's (struct_divergences empty, 28/28); composite ENUM_GUARD
  untouched by the pipeline; composite G1 clean.

## 8. The measurements (frozen plan)

1. **L0**: THIS skeleton + the machinery pins (§4.2 shas asserted at
   load; the op convention transcribed).
2. **L1 (smoke, non-registered)**: rand02 + rand11 through the FULL
   battery; bring-up bugs recorded honestly, fixed BEFORE any
   registered run.
3. **L2 (the registered run)**: all 28 primaries, nice 19, single
   process, the frozen PRIMARY order: (i) substrate + stream + λ135
   re-derivation (PI-c); (ii) the census (GA8); (iii) the glue
   (plain + CF, byte-equal); (iv) the glued structure + the per-query
   columns (dual counters); (v) G1/PI battery; (vi) the composite
   pipeline (walk + glue + verify-glued + assembly-glued, plain +
   CF, phase-decomposed); (vii) results-l158.json written ATOMICALLY
   (single json.dump at end).
4. **L3**: the bar read VERBATIM both ways, never shopped; the
   graded-middle reading if applicable (§2); the c\*″ sharpening; the
   dated results layer in this report; STATE.md tail with own labels
   λ158/unit 174; NO ledger amendment (§3.7).

## 9. Cost budget (honest, pre-committed)

≤ 15 CPU-min hard ceiling, nice 19. Projection from λ157's measured
26.3 s full battery: this lane adds the census + glue (plain + CF)
+ one extra eval pass per net + the composite pipeline (≈ λ157's
pipeline cost again) — minutes-scale, single core, far under the
ceiling. If any net's projected cost exceeds the budget it is halted
and recorded, never silently shrunk.

## 10. Novelty / credits (engagement pre-declared; scan run
2026-11-22 BEFORE the registered run; corrected attributions binding)

- **Tøndel–Johansen–Bemporad 2003** — the point-location machinery
  credit, OWNED per λ120's adjudicated §29 repositioning (verified
  first-hand at the author's PDF by the orchestrator): any
  point-location structure claim this lane reaches carries the TWO
  mandatory credit lines (classical machinery; TJB-2003 explicit-MPC
  evaluation precedent). **Lee–Preparata 1977 / Sarnak–Tarjan 1986 /
  Kirkpatrick 1983** — the classical compiled-evaluation and
  point-location credits (inherited verbatim from λ115/λ135/λ157).
- **Aytekin 2022** — the nearest NN-side point-location precedent
  (inherited from λ120's narrowed-claim credit set).
- **Serra–Ramalingam (arXiv:1810.03370, AAAI 2020 — TWO authors,
  "Empirical Bounds on Linear Regions of Deep Rectifier Networks")
  and Serra–Tjandraatmadja–Ramalingam (arXiv:1711.02114, ICML 2018
  — the three-author team)** — the region-enumeration-cost genre
  anchors, attributions CORRECTED and binding (the λ152 register's
  ~08:10 layer; verified at arXiv first-hand by the orchestrator).
  DELTA: this lane is an exact-op-count census of a PRODUCT-
  GRANULARITY transformation (equal-term cell gluing) on a frozen
  stream substrate with product-identity kill-bars — never a
  counting method, never a bound, never MILP.
- **arXiv:2609.31380** (Plate, Ganzer, Hahn, Klimek, Liu, Sager,
  Sundmacher, Wilhelm — "Optimization with Region-Reduced ReLU
  Neural Networks", math.OC, 25 Sep 2026) — read FIRST-HAND this
  lane (arXiv abs page, full abstract) per λ159's flagged engagement
  duty ("the nearest NN-side genre to the λ158/H024 gluing line").
  They reduce the NUMBER OF LINEAR REGIONS by merging redundant
  NEURONS (parameter-side compression, error-compensated, for
  downstream MILP optimization speed). DELTA (scan-grade, declared):
  λ158 merges equal-term CELLS of a COMPILED EXACT structure
  (function-side, zero error tolerated — the product-identity
  kill-bar), measured by per-query exact op counts against frozen
  alternative structures; no error compensation, no pruning, no
  optimization-side claim.
- **arXiv:1311.4752** (mp-MIQP solution evaluation via lifting) —
  the mp-MPC exact-evaluation genre neighbour surfaced by this
  lane's own scan (TJB-2003 lineage). DELTA: lifting-based parametric
  solution evaluation; no equal-term region gluing, no per-query op
  census against a frozen alternative, no product-identity kill-bar.
- **arXiv:2610.01369** (fixed-point-guided hierarchical reduction
  of learned piecewise-linear dynamics) — scan-grade DELTA:
  representation-minimality for learned DYNAMICS models; not a
  point-location compile granularity attack, not exact-op-counted.
- **Kahlert–Chua** (the PWA expansion lineage, via λ135's D5
  affinity discipline) + **λ112 / λ115 / λ135 / λ145 / λ148 / λ157**
  — the programme's own frozen instruments.
- **SCAN PROVENANCE (binding caveat)**: this lane's own targeted
  scan ran 2026-11-22 — websearch DEAD 0/2 probes this session
  (λ156/λ153's dead-pass pattern recurring); fallback per the lane
  convention: the arXiv export API over HTTPS (live, rate-limited —
  one Rate-exceeded retry recorded), 6 targeted queries (piecewise
  affine × point location; linear regions × merging; polyhedral
  partition × merging; piecewise linear × region merging; exact
  piecewise × point-location; piecewise affine system × minimal
  partition), nearest surfacings recorded scan-grade: 1311.4752,
  2610.01369, 2609.31380 (the λ159 watch note, engaged first-hand
  above). NO fresh < 6-month work found on equal-term cell gluing
  censuses against frozen exact point-location structures. **NO scan
  is treated as exhaustive** (the register's standing ruling).

## Dated log

- 2026-11-22: lane fired. The H024 dossier (λ152 l.353–415) + the
  λ157 adjudication (32e3d66, l.608–668) read FIRST-HAND in full.
  The frozen landscape re-verified at the machine records (λ115
  results + report l.190–212/l.506; λ135 results + report l.481–573;
  λ148's structural finding via the dossier; λ157 results + §11).
  λ157's module import side effects read first-hand (main-guard
  l.2206; read-only loads; §4.2 pin). The λ159 register read (its
  2609.31380 engagement duty noted and discharged §10; the covering
  amendment's ledger handling honored §3.7). The zero-hinge census
  computed from the frozen λ112 coefficients (§5.1: every zero-hinge
  wall is flat-triple-internal, 28/28). Own targeted scan run
  (websearch dead 0/2; arXiv export API over HTTPS live after one
  rate-limit retry; outcomes recorded §10). THIS skeleton written
  and committed + pushed BEFORE any implementation or run. Bars
  frozen at this commit.
- 2026-11-22: L1 (smoke, non-registered) COMPLETE — rand02 + rand11
  through the full battery; 9 bring-up bugs found and fixed BEFORE any
  registered run, prereg 48ef5e8 untouched; runner committed at 1ea0ee4
  with the full bug log in the commit message. Two substantive
  bring-up adjudications, both dated in-code and re-stated here (the
  λ159 "layer is the correction" precedent; the frozen text stands):
  (A) **GA5 merged-region extension**: the frozen candidate text
  ("wall w's entry with the common sign, for every wall whose line ≠ ℓ"
  + the 4 box entries) is literal for original cells; after a
  transitive merge a live region has DROPPED entries, so a pair can be
  asymmetric on an off-ℓ wall line (one side spans it, the other
  carries it) — such a line is spanned by the union and contributes
  NO constraint; candidate := the COMMON off-ℓ entries in stored
  canonical order (identical to the frozen text for original cells;
  no BOX entry ever dropped; an off-ℓ sign DISAGREEMENT asserted
  impossible for interior-disjoint convex regions sharing a
  positive-length ℓ-segment — proven, and the L-shaped blocks of
  toy 1 re-derive exactly under it: 3 merges, 2 blocks, 1 glued cell).
  (B) **GLUE-COV boundary-tie reading**: the frozen "UNIQUE
  cons-satisfying region" is unsatisfiable as literal len(hits)==1 on
  the frozen Q sets (Q carries every λ115 cell VERTEX; closed regions
  tie at boundary queries BY GEOMETRY). Coherent reading implemented:
  located region ∈ hits (KILL-grade), ≤ 1 hit contains the query in
  its INTERIOR (overlap = partition defect, KILL-grade), ties counted
  as census. Smoke: cov_bad 0/0, ties 44 + 4, all other gates clean.
  Toy 2's hand expectation was itself in error (the "non-convex
  C3–C6 block" assumed the commonly-carried y=x entry gets dropped;
  C∪F = {y≥x, y≥2}∩box is CONVEX) — re-derived by hand: 7 cells,
  3 equal-term pairs, 3 merges, 0 blocked, 4 glued; toys uncounted,
  implementation and prereg untouched.
- 2026-11-22: **L2 — THE REGISTERED RUN COMPLETE** (single process,
  nice 19, all 28 primaries in the frozen order; runner pinned at
  1ea0ee4; results-l158.json written atomically with prereg_commit
  48ef5e8). **ALL PROVISIONAL §28** pending orchestrator adjudication.

## RESULTS (dated 2026-11-22, the registered run — PROVISIONAL §28)

### The bars, read VERBATIM both ways

- **BAR-GLUE-RECOVERS: FIRES.** Product-identity clean 28/28
  (pi_clean_all = true; F1 value gates: mism_glued 0, refine_bad 0,
  cov_bad 0, dual_bad 0 on every net; red/green fired n_query/n_query
  on every net; GLUE-FP asserted; composite PI byte-equal 28/28 both
  plain-vs-CF and composite-vs-primary) AND clause R1: **25/28** nets
  glued_mean ≤ frozen S mean (≥ 20 required) AND clause R2: **28/28**
  nets ν ≥ 1/2 (≥ 20 required). Both clauses met; R2 is the stronger
  column (all 28).
- **BAR-GLUE-NOGAIN: does NOT fire.** Structural arm: census zero on
  **0/28** (equal-term adjacent pairs exist on 28/28 — 291 pairs
  cohort-wide). Cost arm: **0/28** nets glued_mean ≥ (49/50)·S′.
- **Graded middle: not reached** (RECOVERS met).

### The census (per net; original cells → glued cells)

| net | cells | glued | adj pairs | eq-term pairs | merges done | blocked | GLUE-COV ties |
|-----|-------|-------|-----------|--------------|-------------|---------|---------------|
| rand02 | 22 | 8 | 32 | 19 | 14 | 10 | 44 |
| rand03 | 12 | 7 | 15 | 6 | 5 | 2 | 9 |
| rand05 | 9 | 6 | 11 | 3 | 3 | 0 | 57 |
| rand06 | 22 | 10 | 32 | 15 | 12 | 4 | 68 |
| rand15 | 9 | 5 | 11 | 4 | 4 | 0 | 7 |
| rand22 | 22 | 10 | 32 | 15 | 12 | 5 | 41 |
| rand23 | 18 | 7 | 26 | 13 | 11 | 4 | 40 |
| rand27 | 18 | 8 | 26 | 12 | 10 | 4 | 46 |
| rand30 | 9 | 6 | 11 | 3 | 3 | 0 | 8 |
| rand07 | 22 | 6 | 32 | 21 | 16 | 8 | 54 |
| rand08 | 22 | 9 | 32 | 15 | 13 | 4 | 20 |
| rand09 | 22 | 10 | 32 | 15 | 12 | 6 | 79 |
| rand10 | 9 | 6 | 11 | 3 | 3 | 0 | 42 |
| rand11 | 6 | 4 | 6 | 3 | 2 | 2 | 4 |
| rand12 | 18 | 7 | 26 | 13 | 11 | 4 | 58 |
| rand14 | 6 | 4 | 6 | 3 | 2 | 2 | 4 |
| rand16 | 9 | 6 | 11 | 3 | 3 | 0 | 11 |
| rand17 | 22 | 8 | 32 | 17 | 14 | 5 | 69 |
| rand18 | 18 | 7 | 26 | 18 | 11 | 12 | 10 |
| rand19 | 22 | 9 | 32 | 15 | 13 | 3 | 46 |
| rand20 | 22 | 8 | 32 | 17 | 14 | 5 | 40 |
| rand21 | 12 | 7 | 15 | 6 | 5 | 2 | 11 |
| rand24 | 12 | 7 | 15 | 6 | 5 | 2 | 63 |
| rand26 | 18 | 8 | 26 | 11 | 10 | 2 | 11 |
| rand29 | 18 | 9 | 26 | 10 | 9 | 2 | 58 |
| rand01 | 9 | 6 | 11 | 3 | 3 | 0 | 8 |
| rand04 | 18 | 7 | 26 | 18 | 11 | 12 | 16 |
| rand25 | 9 | 5 | 11 | 4 | 4 | 0 | 23 |

Cohort: **235 merges done, 100 blocked** (non-convex or
area-inequality; recorded, never forced), 291 equal-term adjacent
pairs, 6→22 original cells glued to 4→10 regions.

### The per-query means (exact Fractions; ν = narrowing)

15 nets land glued_mean EXACTLY on the frozen S mean (ν = 1:
gluing recovers λ115's query cost to the last op — the merged
structure's slab/separator geometry coincides with λ115's):
rand03, 05, 15, 23, 27, 30, 10, 12, 16, 21, 24, 26, 29, 01, 25.
The remaining 13:

| net | glued_mean | S (frozen) | S′ (derived) | ν (exact) | R1 |
|-----|-----------|-----------|--------------|-----------|-----|
| rand02 | 11069/653 | 11012/653 | 14344/653 | 3275/3332 | ✗ (miss 57/653 ≈ 0.087 ops) |
| rand06 | 2228/145 | 21952/1305 | 5737/261 | 8633/6733 (>1: a beat) | ✓ |
| rand07 | 16232/1303 | 18807/1303 | 25647/1303 | 1883/1368 (>1) | ✓ |
| rand08 | 21993/1306 | 22163/1306 | 13556/653 | 5119/4949 (>1) | ✓ |
| rand09 | 21663/1304 | 20819/1304 | 3134/163 | 3409/4253 | ✗ (miss 211/326 ≈ 0.647) |
| rand11 | 18357/1301 | 20557/1301 | 20687/1301 | 233/13 (>1) | ✓ |
| rand14 | 13441/1301 | 17413/1301 | 19371/1301 | 2965/979 (>1) | ✓ |
| rand17 | 17107/1304 | 8561/652 | 3161/163 | 2727/2722 (>1) | ✓ |
| rand18 | 69/4 | 21333/1304 | 13007/652 | 3520/4681 | ✗ (miss 1161/1304 ≈ 0.890) |
| rand19 | 9914/653 | 19833/1306 | 12268/653 | 4708/4703 (>1) | ✓ |
| rand20 | 19772/1305 | 20527/1305 | 25747/1305 | 1195/1044 (>1) | ✓ |
| rand22 | 21327/1306 | 11051/653 | 26453/1306 | 5126/4351 (>1) | ✓ |
| rand04 | 8241/652 | 4493/326 | 5747/326 | 3253/2508 (>1) | ✓ |

ν > 1 recorded as a beat, never clipped (frozen §2 R2). R1 count
25/28 = the 15 ν=1 nets (glued == S ≤ S) + 10 beats in the table;
the three R1 misses are rand02 (57/653 ≈ 0.087 ops/q), rand09
(211/326 ≈ 0.647), rand18 (1161/1304 ≈ 0.890) — all three still
ν ≥ 3275/3332, 3409/4253, 3520/4681 resp., so R2 holds on 28/28.

**Mean of means (cohort, exact)**: glued
28236356442673633081/1907609653071832080 ≈ **14.8020** vs frozen S
28850294821366795471/1907609653071832080 ≈ **15.1238** vs S′
17425765453960922731/953804826535916040 ≈ **18.2697**. The
cohort-mean narrowing ν̄ = 945024923606887483/857319440936435713 ≈
**1.1023** — the glued mean BEATS the frozen λ115 S mean on the
cohort mean (the registered 1.21× gap is not just closed but
overturned at the cohort level, while 3/28 individual nets still miss
S by ≤ 0.89 ops/query).

### c*″ (descriptive, never gating)

**Not crossed**: no glued-cell count c has every net with
n_glued ≥ c beating S (rand09 at glued=10 misses S; rand02 at glued=8
misses; rand18 at glued=7 misses) — the per-net win is not a
threshold function of glued-cell count within this cohort.

### The mechanism split (census records, 235 done merges)

- **93 merges on zero-hinge walls** (γ = 0 — the λ148/λ159
  flat-triple-internal prediction confirmed where it fires);
- **142 merges on all-nonzero-hinge lines** (flat-piece cancellation
  across the triple's own lines);
- **100 blocked** (non-convex union or area inequality — recorded,
  never forced, never retried with a different drop set).
- ADJ battery: the composed term difference == the coefficient-side
  prediction on **every adjacent pair of every walked subdivision**
  (28/28 nets; e.g. rand02 32 pairs, rand11 6) — the equal-term
  census's mechanism verified exactly where it fires.

### The composite co-report (§2.2, NON-GATING — declared composition)

Per net, composite_skip_total (d2_gens + walk + pieces + glue + verify
+ assembly over the GLUED cells) vs λ157's frozen derive_skip_ops_total
— **the composite beats the frozen derive_skip on 28/28 nets**, ratio
range 75889/126815 ≈ 0.5235 (rand02) … 12599/14800 ≈ 0.8559
(rand11). Example (rand02): frozen phases walk 3,410 / pieces 351 /
verify 26,848 / assembly 92,313 (total 126,815) → composite walk 3,410
(UNCHANGED — glue inserts after pieces) / pieces 351 / **glue 32,564
(9,077 new-code site ops + copied shares)** / verify 10,478 /
assembly 25,193 (total 75,889): the assembly phase alone shrinks
92,313 → 25,193 (27.3%) and verify shrinks 26,848 → 10,478 (39.0%),
paying for the glue phase 3.6× over. Cohort: frozen assembly
1,448,291 → glued 489,768 (= 489768/1448291 ≈ 33.8%); glue phase
cohort total 433,143. The walk's size-scaling claim measures as
declared: the walk itself is identical (it precedes glue), and the
COARSER glued product is what the assembly/verify phases compile
against — the composite's compile cost falls on 28/28 with the glue
insertion included. **No composite "win" is claimed** — no bar was
frozen for it; these are the declared composition's measured
rationale, feeding the next adjudication. The λ115 comparator caveat
carries (build/compile costs never gate the primary bars).

### Falsifier status (all clean, 28/28)

- **F1 product-identity**: glued eval == net_eval on the FULL frozen
  Q(net), 0 mismatches, 28/28; glued value == λ135 value per query
  (refine_bad 0); λ135 re-derivation reproduces the frozen product
  (cell count == n_cells_dimS == derived_cells; perq ops == perq_ops_S
  list-equal; mean_S′ == frozen); plain vs CF glued structures
  byte-equal; composite glued structure byte-equal to the primary's.
  **No KILL.**
- **F2 dual counters**: glue site == glue CF − copied shares, per
  net per op class; composite walk/pieces/verify equality per the
  λ157 pattern; G1.2 per-query dual counters clean. **No abort.**
- **F3 undeclared shortcuts**: ENUM_GUARD zero cells_of calls inside
  every counted pipeline (battery calls only in derive_structure,
  outside pipelines, counted per net); adjacency is geometric
  (edge-interval overlap, vertex-touching excluded); non-adjacent
  equal-term cells never merged; blocked merges never forced. **Clean.**
- Compute discipline: single process, nice 19, per-net wall ≤ 1.9 s
  (smoke-measured), total ≪ the 15 CPU-min ceiling; wall-clock
  recorded as context only (§27: no wall-clock claim).

### Reading (the honest summary)

The H024 equal-term gluing, executed under the frozen GA1–GA8 on the
λ135-derived location structure, **recovers the λ115 query cost
cohort-wide and then some (ν̄ ≈ 1.10, R2 28/28, R1 25/28)**, with the
gap's mechanism split measured (93 zero-hinge / 142 flat-cancellation
merges, 100 honest blocks) and the composite showing the compile side
pays for the glue 3.6× over on the dominant phase. All numbers are
PROVISIONAL §28 pending orchestrator adjudication; the bars were read
verbatim, both ways, never shopped.

---

## ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, ~13:00 CET) — λ158
## ADJUDICATED ACCEPT: BAR-GLUE-RECOVERS FIRES SUBSTANTIVE — the
## registered 1.21× gap is CLOSED AND OVERTURNED at the cohort mean

First-hand recompute from the machine record (results-l158.json
joined against the frozen λ135/λ115/λ157 columns), every leg:

1. **Bar arithmetic (raw exact Fractions, never the lane's flags)**:
   R1 (glued_mean ≤ frozen S mean) **25/28** — the 3 misses are
   rand02 (+0.087 ops/q), rand09 (+0.647), rand18 (+0.890), all
   ≤ 0.89 as reported; R2 (ν ≥ 1/2) **28/28**; both bars frozen at
   ≥ 20. **BAR-GLUE-RECOVERS FIRES on both clauses.**
2. **The cohort means recomputed exact**: glued 14.8020 vs frozen S
   15.1238 vs S′ 18.2697 — the mean-of-means columns match to the
   displayed digit; **ν̄ (ratio-of-means) = 945024923606887483/
   857319440936435713, BYTE-EXACT vs the lane's commit fraction**
   ≈ 1.1023 > 1. [Naming note, recorded: ν̄ here is the
   cohort ratio-of-means; the mean-of-per-net-ν is a DIFFERENT
   statistic (1.7073 by the orchestrator's recompute) — the report's
   ν̄ is the ratio-of-means form, well-defined and exact as such.]
   **15 nets land ν = 1 EXACT** (glued_mean == frozen S to the last
   op — on those nets the glued subdivision IS the λ115
   subdivision).
3. **PI/G1 clean 28/28 recomputed**: mism_135, mism_D, mism_glued,
   dual_bad, green, cov_bad, refine_bad all zero on every net;
   pi_divergences_plain_cf empty everywhere. [Orchestrator
   self-catch #3 this window: the first probe read `mism_S` (the
   λ157 field name — nonexistent here) and returned 0/28; the
   schema here is mism_135/mism_glued. Fixed pre-conclusion, the
   recurring λ156-pattern.]
4. **NOGAIN dead, both arms**: census_zero_count 0 (every net has
   ≥ 1 equal-term adjacent pair — 291 total) and nogain_cost_count
   0. The graded middle not reached. c*″ descriptive, not crossed,
   honestly reported (no glued-count threshold c separates winners;
   rand09@10/rand02@8/rand18@7 all miss S).
5. **The census recomputed**: 235 merges done (zero_hinge 93 +
   flat_cancel 142 — verified from the merge_records' own boolean
   fields, the λ148/λ159 flat-triple-internal prediction confirmed
   where it fires), 100 blocked non-convex (recorded, never forced),
   291 equal-term pairs. **[Accounting note, named here: the
   attempt counter (345) exceeds done+blocked (335) by 10 across 8
   nets (1–2 each; e.g. rand02: 25 attempts, 24 records) — the
   class is the ALREADY-UNIFIED no-op re-attempt (a candidate pair
   whose members a prior merge unified; counted as an attempt, no
   record emitted). Internally consistent; touches NO bar (no bar
   reads n_merge_attempts); the lane's report did not name the
   class — this layer names it.]
6. **The composite co-report recomputed**: ratio vs frozen
   derive_skip 0.5235–0.8559, beats it on 28/28; rand02 assembly
   92,313 → 25,193 (the frozen λ157 assembly datum, verified at
   its source at the λ157 adjudication). The glue phase is paid
   3.6× over by the assembly shrinkage alone, as reported.
7. **GA5 merged-region extension RULED SOUND** (submitted item A):
   the impossibility argument is the two-distinct-lines fact — two
   interior-disjoint convex regions sharing a positive-length
   ℓ-segment cannot carry an off-ℓ wall with opposite signs (the
   shared segment would force ℓ = ℓ′); the common-entry candidate
   is identical to the frozen text for original cells, no box entry
   ever dropped, toy 1 re-derived. Dated in-code + restated here —
   the frozen text stands; the λ159 layer-is-the-correction
   precedent honored.
8. **GLUE-COV boundary-tie reading RULED SOUND** (submitted item
   B): the frozen "unique cons-satisfying region" (len(hits)==1)
   is UNSATISFIABLE as literal on the frozen Q sets — Q carries
   every λ115 cell vertex (the vertices query class; rand02: 17),
   and closed regions tie at boundary queries BY GEOMETRY. The
   repaired reading keeps the KILL-grade content (located ∈ hits;
   ≤ 1 interior hit — the partition property) and demotes the
   forced ties to census (cov_ties recorded per net; cov_bad
   0/28). The λ156 §2.1bis class, handled correctly.
9. **2609.31380 duty DISCHARGED first-hand** (the λ159 register's
   carried watch): engaged at the skeleton from the abs page; the
   delta declared exactly (parameter-side redundant-NEURON merging,
   error-compensated, for downstream MILP speed — vs function-side
   equal-term CELL gluing of a compiled exact structure under a
   product-identity kill-bar). The Serra–Ramalingam credits carried
   with the corrected TWO-author attribution.
10. **Discipline**: 9 bring-up bugs logged at the runner commit
    (1ea0ee4), prereg 48ef5e8 untouched; single process nice 19,
    ≤ 1.9 s/net ≪ the 15 CPU-min ceiling; no ledger amendment
    (λ159's covering amendment 15b9562 stands — verified); the
    λ136/pair87 rule honored; exp-045/λ162 untouched.

**THE REGISTERED RESULT (the H024 headline, now adjudicated)**: the
λ135-registered 1.21× per-query gap — the derived structure's
uniform debt against the compiled λ115 structure — is CLOSED AND
OVERTURNED at the cohort mean by equal-term CELL GLUING with exact
product identity: glued 14.8020 < S 15.1238 (ν̄ ≈ 1.1023), R1
25/28, R2 28/28, zero error anywhere, exact Fractions throughout.
λ148's product-structural finding gains its resolution: the 6–22
subdivision is term-essential PER CELL but NOT per REGION — 291
equal-term adjacent pairs exist, 235 merge convexly, and the merged
regions carry λ115-grade per-query cost (15 nets EXACT equality to
the compiled structure's mean). The glue is not even expensive: in
the composite reading the glued product compiles via λ157's walk at
0.52–0.86× derive_skip. The stream-side derivation line (λ112 →
λ115 → λ135 → λ148 → λ157) now reads: derive exactly, glue the
equal terms, and the derived structure MATCHES OR BEATS the
hand-compiled point-location structure at this architecture — with
the compile cost simultaneously shrinking. The three residual
nets (rand02/rand09/rand18, gaps ≤ 0.89 ops/q, ν ≥ 0.75) are the
honest residue, named.

**DISPOSITION**: the wave-10 queue advances — C-6 ASSEMBLY-ANATOMY
fires next as **λ163/unit 179** (the free minutes slot; the per-cell
baseline correction BINDING at its L0 — λ115's OWN cell counts on
the λ115 side, all 28 nets, exact integers; the honest prima-facie
range ~15–28×).

**ADJUDICATION ADDENDUM (2026-11-22, ~13:20 CET) — the wrapper re-run.**
After the adjudication layer above, the orchestrator re-ran the FULL
registered probe under the snapshot/restore wrapper (the λ136
standing-rule protocol; the probe's writes are `__main__`-guarded —
verified in source before running; probe_pair87 never on its import
path). Result: **DETERMINISTIC — 56 field diffs, ALL timing-class
(times_sec per net), ZERO others**; the aggregate reproduces exactly
(BAR-GLUE-RECOVERS true; R1 25/28, R2 28/28; pi_clean_all true;
census 291/235/100; the mean-of-means exact fractions identical:
glued 28236356442673633081/1907609653071832080 ≈ 14.8020, S_frozen
≈ 15.1238, S135 ≈ 18.2697). The product-identity battery is thereby
verified by FULL RE-RUN, not only the lane's counters — the last
adjudication leg closed. The committed results file is the record;
the worktree copy restored byte-exact after the re-run.

**ADJUDICATION-LAYER CORRECTION (2026-11-22, ~13:40 CET) — orchestrator
self-catch, dated layer per the house rule.** The adjudication layer's
item-2 parenthetical — "(glued_mean == frozen S to the last op — on
those nets the glued subdivision IS the λ115 subdivision)" —
OVERSTATES: mean-cost equality does not imply structural identity.
The cell-count join (run at this correction): on the 15 ν = 1 nets,
10/15 have n_glued == λ115's cell count, but **5 nets (rand15
5v6, rand25 5v6, rand12 7v8, rand23 7v8, rand26 8v9) achieve the
SAME mean per-query cost with a STRICTLY COARSER glued structure**
(fewer cells than λ115's). The honest registered form: on all 15
nets glued_mean == S_frozen EXACTLY (that claim stands, verified);
on 10/15 the cell counts also coincide; on 5 the glue found an
EQUAL-COST STRICTLY-COARSER subdivision — a sharper datum than the
corrected claim (a coarser-than-compiled structure at compiled-grade
mean cost), reported here as measured and NEVER elevated further
without per-query column analysis (identity of the 10
cell-count-matching structures likewise untested — not
load-bearing). No bar reads any of this; the layer's item-2 sentence
is superseded by this correction. The λ158 result's substance (the
gap closed and overturned at the cohort mean; R1/R2/PI as verified)
is untouched.
