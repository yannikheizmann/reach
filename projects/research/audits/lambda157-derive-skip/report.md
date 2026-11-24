# λ157 (unit 173) — C-4 DERIVE-SKIP lane (wave-9 register §C-4, adjudicated FIRE, higher-risk #1): the enumeration-free derive — is the 33–237× compile cost an algorithm artifact or a complexity boundary of exact stream-side derivation?

- **Status**: PREREGISTRATION SKELETON — committed FIRST per the write-first
  mandate, BEFORE any implementation or run. Bars/falsifiers transcribed
  VERBATIM from the register (§C-4 item 3). Nothing below is a finding.
- **Fired**: 2026-11-22, by the orchestrator per the adjudicated wave-9
  register (`audits/lambda152-creative-candidates/report.md` §C-4, l.126–134,
  + the register's tail adjudication layer: C-4 QUEUED higher-risk; H024
  DEFERRED to a dedicated orchestrator adjudication AFTER this lane lands —
  the declared H024 composition (H024's glued product compiled by
  DERIVE-SKIP's algorithm) is DECLARED here and NOT folded into this lane).
- **Lane**: λ157 / unit 173. Results PROVISIONAL (§28 two-hands) until the
  orchestrator's first-hand adjudication.
- **Mode**: minutes-scale compute lane (≤ 15 CPU-min hard ceiling, nice 19).
- **Coexisting lanes**: λ156 (C-6 C4-RESIDUE, unit 172) fires alongside on
  `audits/lambda156-*` — NOT touched by this lane; exp-045 (H009) RUNNING on
  the heavy slot (`experiments/exp-045-h009-skeleton-timing/`) — NOT touched.
  The untracked `verify-output.txt` at repo root is NOT this lane's.

## 0. The register read FIRST-HAND (done before this skeleton)

`audits/lambda152-creative-candidates/report.md` §C-4 (l.126–134) read in
full, plus the tail adjudication layer (l.183–255: C-4 disposition
"QUEUED, higher-risk; the only new-algorithm probe; product-identity
kill-bar both ways"; the H024 deferral ruling l.239–245) and the scan-caveat
ruling (l.217–223: every fired lane re-runs its own targeted scan; NO scan
treated as exhaustive). The frozen object/bars/falsifiers are transcribed
VERBATIM in §1–§3 below from the register lines themselves (self-catch #12
discipline: no paraphrase).

## 1. THE OBJECT (register §C-4 item 1, verbatim from l.128)

**The derivation-ALGORITHM census for the stream→structure compile.** λ135's
derive (and λ145's per-slab re-derivation) constructs the point-location
structure from the FING-SC1 stream by S-D4's 2^n sign-combo enumeration; the
registered pain points (λ135 BAR-COMPILE-LOSE 28/28: derive 33–237× λ115's
build, amortizing only over Q*′ = 2,264–143,375; λ145 BAR-LAZY-LOSE 21/28:
the enumeration is 82% of per-slab compile ops and does not shrink with the
slab window) are all measured under THAT algorithm. **DERIVE-SKIP := recompile
the SAME derived structure (the frozen λ135 product: cells′ 6–22, the ops′
column) via a declared ENUMERATION-FREE incremental construction** — insert
the stream's wall lines one at a time in stored order, maintain the cell
structure by exact splitting/merging (the classical incremental arrangement
walk), derive per-cell affine pieces from the stream's coefficients (the
λ135 derivation semantics VERBATIM — affine + Σγ_w ε_w l_w + flat-generator
activity; only the enumeration strategy is replaced) — and measure
derive_skip under the λ115 op convention. Claims: (i) COMPUTE — if
derive_skip lands within a declared factor of λ115's structure build
(597–1,593 ops), the Q*′ thresholds drop by the measured factor and the
compile-lose caveat narrows or dissolves; (ii) the honest negative — the
enumeration is LOAD-BEARING for exact stream-side derivation (a measured
complexity boundary; λ145's 82% datum and λ148's structural finding gain
their mechanism). SCOPE: the 28 primaries; the λ115 exact-op convention; the
derived PRODUCT must match the frozen λ135 columns EXACTLY (product-identity
kill-bar — else the comparison is vacuous); 2D; no wall-clock claim.

## 2. THE FROZEN BARS (register §C-4 item 3, VERBATIM from l.130; both-way,
no bar-shopping; thresholds numeric and frozen at THIS commit)

- **BAR-SKIP-WIN** (on ≥ 20/28, derive_skip ≤ 10× the λ115 structure build
  AND product-identity clean AND G1 clean — the compile-lose caveat's
  mechanism is IMPLEMENTATIONAL; the Q*′ pain point dissolves by the
  measured factor; the λ145 named-open-surface resolves positive).
- **BAR-SKIP-LOSE** (on ≥ 20/28, derive_skip ≥ derive′/2 (or product-identity
  fails on ≥ 1 net) — exact stream-side derivation REQUIRES the combo
  enumeration at this architecture: the 82% share is a complexity boundary,
  and the honest negative lands the mechanism datum λ145/λ148's structural
  findings lack). Both registrable.
- **Falsifiers (register verbatim)**: F1 product-identity failure (the walk
  produces different cells — KILL; the divergence recorded per net); F2
  dual-counter disagreement (abort); F3 any 2^n-sign-combo enumeration
  inside the "incremental" route (audited at prereg; voids the probe — the
  algorithm must be enumeration-free BY CONSTRUCTION).

### 2.1 Bar-reading operationalization (pre-committed, exact integers only)

- **derive_skip(N)** := the counted incremental pipeline of §4 (phases:
  d2_gens′ + walk + pieces + verify + assembly), CF-counted per the λ115 op
  convention (1 unit per exact rational mul/add-sub/cmp; the build-only div
  tally included in the total exactly as λ115's build_ops_total and λ135's
  derive_ops_total do); per-phase site-level counters AND the CF
  arithmetic-level counter must agree per net per phase (F2).
- **BAR-SKIP-WIN clause 1**: per net, derive_skip_total(N) ≤
  10 · build_ops_total_λ115(N) (the frozen λ115 column, 597–1,593);
  count over 28; clause fires at ≥ 20. **Clause 2 (product-identity
  clean)**: on every net — (a) derived cell count == the frozen λ135
  `derived_cells` column AND the frozen λ112 `n_cells_dimS` anchor (R4);
  (b) the per-query ops′ column == the frozen λ135 `perq_ops_S` column,
  PER QUERY, list equality (the R3 idiom); (c) the assembled structure
  (bs / slabs / trap / cells incl. per-cell cons + combo + term) byte-equal
  to a same-session re-derivation by the copied VERBATIM λ135 machinery
  (the λ148 derive-repro control idiom); (d) the walked cell set == the
  enumerated cell set per net (sorted per-cell comparison). **Clause 3 (G1
  clean)**: derived-structure eval_S == reps.net_eval on the FULL frozen
  λ135 query set Q(net) on all 28 nets, 0 mismatches, exact Fractions
  everywhere; dual counters per query; red/green validator sensitivity
  firing per net (the λ135 G1.3 discipline).
- **BAR-SKIP-LOSE clause**: per net, 2 · derive_skip_total(N) ≥
  derive′_total(N) (the frozen λ135 `derive_ops_total` column,
  20,631–289,831 — exact integer comparison); count over 28; fires at ≥ 20;
  OR product-identity fails on ≥ 1 net (clause 2 above fails anywhere).
- **GRADED MIDDLE (pre-committed third reading, both bars' thresholds
  unmet, product-identity clean)**: reported as the measured per-net table
  + the phase decomposition — the enumeration's replaced share measured
  exactly; NO bar fires; never elevated (the C-2 λ153 precedent: graded
  middles are the measured map).

## 3. Prompt-fidelity / scope notes (recorded BEFORE any work; the λ135 §2
and λ150 §2 discipline)

1. **The corpus param-generation clause** (LCG(20261120), draws
   14(k−1)..14k−1, v = draw%5−2) applies to CORPUS-side net constructions.
   This lane constructs NO nets: the 28 primaries arrive via the frozen
   loader path exactly as λ135 used them (`fc1.random_net(k)[0]`, the
   exp-038 generator, pinned first-hand at run_fc1.py l.86–110:
   `lcg_stream(1000·k+7)`, draws %25−12 over 6 — a DIFFERENT convention from
   the corpus LCG, correctly so: the primaries are exp-038 nets, not corpus
   nets), and every consumption is pinned by the R1 substrate anchors
   (bytes_SC1 byte-count, coefficients string-exact, n_walls/flats/delta/M
   == the frozen λ112 fields, 28/28 — the λ135 R1 battery verbatim). No
   corpus net is constructed anywhere in this lane.
2. **derive′ (frozen)** = λ135's `derive_ops_total` per net (20,631–289,831;
   the JSON column read first-hand this lane, per-phase decomposition
   extracted: d2_gens 1,274–3,893; d4_cells 4,008–144,398; d5_fits
   6,189–52,719; d6_structure 9,121–91,101; div tallies separate).
3. **The λ115 comparator (frozen)** = `build_ops_total` per net (597–1,593),
   counted by λ115 on cfify + build_structure(impl A) + build_structure_B
   over the λ115 computation-level cells (run_pointloc.py l.862–871 read
   first-hand). The comparison carries λ135's recorded caveat verbatim:
   λ115's build presupposes the region-rep build (uncounted by λ115); both
   bars are read as pre-committed regardless.
4. **No wall-clock claim (§27)**; wall-clock fields recorded as context
   only, never gating.
5. **H024 adjacency DECLARED, not folded** (register §C-4 item 5 + the
   adjudication's deferral): H024's glued-product variant is the PRODUCT
   axis; DERIVE-SKIP is the ALGORITHM axis; the composition (H024's product
   compiled by this algorithm) is declared for the orchestrator's separate
   post-C-4 adjudication. No gluing of equal-term cells anywhere in this
   lane (the λ135 scope declaration carries).

## 4. THE INCREMENTAL ALGORITHM (FROZEN at this prereg, BEFORE any
implementation — the register's "declared ENUMERATION-FREE incremental
construction", specified to the last convention)

Input: the parsed FING-SC1 stream of net N ONLY (D1 parse — string
splitting, integer/control flow, UNCOUNTED — λ135's declared exclusion
carries). The net / region rep / net_eval are used ONLY for substrate
reconstruction and the verification battery — NEVER inside the counted
pipeline.

- **D2′ (generator reconstruction, VERBATIM λ135 D2)**: per flat entry,
  `sc1_gens_for_flat` (copied verbatim from l135_sform.py, which carries
  dated provenance to λ112/λ103) — unchanged rule logic; ONE dated
  ADAPTATION (declared, value-identical): alongside the frozen closure
  `fn`, the picked candidate's STRUCTURED PARAMETERS are recorded —
  (pair (i,j), eps (ei,ej), rescale factors (li,lj) with li=lj=1 for the
  strict family), and the SC1 normalization κ from the same prop_factor
  call. Closure-equivalence asserted per entry at a battery of points
  (max(0, li·ei·ℓ_i, lj·ej·ℓ_j)/κ == fn everywhere; asserted, uncounted).
  Rationale: the per-cell pieces must be composed FROM THE COEFFICIENTS
  (the register's semantics), which requires the structured parameters the
  frozen closure hides.
- **W1 (walk start)**: one cell = the certified box [-M,M]²: polygon = the
  box's 4 corners in CCW order; cons = the 4 box constraints in the frozen
  box_cons order (flipped to ((a,b), bb) ≤-form exactly as λ135's fit_terms
  does); sign vector s = () empty; hinge accumulator h = the stream's
  affine triple (aff[1], aff[2], aff[0]) in (t0,t1,tb) order.
- **W2 (line insertion, in the stream's STORED wall order — frozen)**: for
  wall w with line ℓ_w = a·x+b·y+c and hinge γ_w: for each LIVE cell C
  (in a stable worklist order), clip C's polygon against ℓ_w by exact
  Sutherland–Hodgman with Fractions:
  - per vertex p: evaluate ℓ_w(p) (2 mul + 2 add + 1 cmp vs 0, counted);
  - children C⁺ (closure ℓ_w ≥ 0, s_w = 1) and C⁻ (ℓ_w ≤ 0, s_w = 0);
    crossing vertices computed exactly (t = ℓp/(ℓp−ℓq); div tallied);
  - a child with < 3 distinct vertices or exactly-zero area (consecutive
    cross products all 0 — exact) is KILLED; a surviving child gains cons
    entry (a,b,c) [C⁺] / (−a,−b,−c) [C⁻] in ((a,b),bb) ≤-form — appended
    AFTER the box constraints, then CANONICALIZED at walk end (W3);
  - hinge-accumulator update on split (the incremental ε-semantics):
    C⁺'s h += γ_w·(a,b,c); C⁻'s h += −γ_w·(a,b,c) (3 mul + 3 add each,
    counted; the negation counted as the λ115 CF convention does);
  - a cell entirely on one closed side (no interior crossing) keeps its
    polygon, gains its cons entry + bit + hinge update, and the empty
    side is not created (the coincident-wall and touching-vertex
    degenerate cases are exactly this; duplicates in cons are FAITHFUL —
    λ135's cells_of includes every wall's signed constraint per combo).
- **W3 (walk end, canonicalization)**: cells emitted in the frozen λ135
  order: sorted by combo (the sign vector as a tuple of bits —
  lexicographic == itertools.product order, so the cells list is
  byte-identical to λ135's enumeration order); per cell, cons rebuilt in
  the canonical λ135 order: wall constraints in STORED wall order (each
  with the cell's sign), then the box constraints in box_cons order —
  byte-identical to λ135's `cons_for(...)+box` flip. Assert: every
  wall's bit set; polygon vertex set == the feasible crossings of the
  cell's cons lines (cell_vertices on the canonical cons — asserted per
  cell, uncounted battery: the walk's maintained vertex set IS the
  classical arrangement fact (a feasible crossing of two constraint lines
  of a full-dim convex H-polygon is a polygon vertex), verified, never
  assumed).
- **P (pieces from coefficients — replaces λ135 D5's Cramer fits)**:
  per entry e, precompute ONCE (counted): pieceU_e = (li·ei/κ)·(a_i,b_i,c_i)
  and pieceV_e = (lj·ej/κ)·(a_j,b_j,c_j) as affine triples; per final cell:
  the flat-generator piece is selected from the cell's OWN sign bits by
  integer control flow (uncounted): su = ei·(2s_i−1), sv = ej·(2s_j−1);
  sign(u−v) = sign(δ)·(2s_m−1) with δ the exact proportionality factor of
  (u−v) to ℓ_m (computed once per entry, counted; (u−v) ∥ ℓ_m asserted —
  the third-line identity of the frozen generator rule, verified per
  entry); selection: su=−1 ∧ sv=−1 → 0; su=+1 ∧ sv=−1 → U; su=−1 ∧
  sv=+1 → V; su=+1 ∧ sv=+1 → (sign(u−v) ≥ 0 → U else V). Term := hinge
  accumulator h + Σ_e β_e·piece_e (3 mul + 3 add per entry, counted);
  term stored in ((t0,t1),tb) form.
- **V (verification — the λ135 D5 affinity-verification semantics
  VERBATIM, counted inside derive_skip)**: per final cell, the composed
  piece vs f_stream (D3, duck-typed verbatim) at EVERY interior
  centroid-to-vertex midpoint, EVERY polygon edge-midpoint, and EVERY
  polygon vertex of the closed cell — any mismatch = KILL-grade, recorded,
  never bypassed (λ135's V-aff discipline, same guarantee strength).
- **A-VERBATIM (assembly, PRIMARY, counted)**: `build_structure(cells, M)`
  copied VERBATIM from l135_sform.py (the λ115 impl A with the dated
  merge-fix) over the walked cells. The assembly is NOT part of the
  enumeration strategy; replacing it with a bespoke assembler would be a
  SECOND new algorithm beyond the register's declared object; the frozen
  BG2/BG3 assertions inside it are part of the product's own guarantees.
- **A-RIDE (assembly, SECONDARY, NON-GATING, declared)**: the identical
  assembly consuming the walk-maintained polygon vertex lists directly
  (skipping the cell_vertices recomputations — the classical walk's
  maintained-geometry dividend), with FULL per-net product-identity
  asserted against A-VERBATIM's output (byte-equal bs/slabs/trap/lines).
  Reported as the declared sensitivity reading (the genre-faithful cheaper
  variant), NEVER gating; its cost is reported beside the PRIMARY's.
- **derive_skip_total(N)** := CF-counted mul+add+cmp+div over D2′ + walk
  (W1–W3) + pieces (P) + verify (V) + assembly (A-VERBATIM). The plain
  (unwrapped) run must produce a structure byte-equal to the CF run
  (λ135's derive_structure_cf equality assert, both directions).

### 4.1 The enumeration-free audit (F3, audited at prereg and in code)

- The counted pipeline (W1–W3, P, V, A-VERBATIM) contains NO call to
  cells_of / cons_for / enumerate_cells / any itertools.product over sign
  tuples — by construction (source-level, this skeleton + the committed
  implementation).
- Runtime sentinel: the module's `cells_of` (present ONLY for the
  verification battery's λ135-machinery re-derivation, OUTSIDE the counted
  pipeline) increments a guard counter on every call; the counted pipeline
  asserts the guard is untouched at its end (any firing = F3 = probe VOID,
  reported).
- Runtime polynomiality evidence per net: n_cells_created,
  n_cells_killed, n_clip_tests recorded; asserted n_cells_created ≤
  1 + n_walls · n_final_cells (each insertion can at most double the
  alive set, and the alive set never exceeds the final count — the
  classical zone/insertion structure); a 2^n-scaled counter would violate
  this bound at n = 7 immediately.

### 4.2 Dual counters (F2, pre-committed)

- NEW code (W1–W3, P, V): site-level counters incremented at each
  arithmetic site AND the CF wrapper — per-phase, per-net assert
  site == CF arithmetic count.
- COPIED code (D2′, A-VERBATIM, f_stream): CF-counted with the
  plain-vs-CF structure equality asserted (the λ135 derive_structure_cf
  convention verbatim — copied code has no site counters, exactly as in
  the frozen derive′ the bars read against).

## 5. PRE-ANALYSIS FROM THE FROZEN COLUMNS (honest, arithmetic on frozen
data only, recorded BEFORE any run — the λ154 "pre-assigned from the pins
alone" precedent; the bars still read verbatim BOTH WAYS after measuring)

From the frozen λ135 phase decomposition (results-l135.json, read first-hand
this lane): d6_structure (the A-VERBATIM assembly over the derived product)
alone is 9,121–91,101 ops per net, and 10 × the λ115 build is 5,970–15,930.
**d6 > 10×build on 28/28** (tightest: rand11 9,315 > 6,120 = 1.52×; widest:
rand02 91,101 > 15,120 = 6.0×). Since derive_skip ≥ assembly = d6-scale
(under the frozen product), **BAR-SKIP-WIN's clause 1 is arithmetically
unreachable on 28/28 under the PRIMARY pipeline** — recorded here BEFORE the
run, never hidden; the probe's live questions are therefore (a) the LOSE
threshold (derive_skip ≥ derive′/2 — genuinely net-dependent: d4's frozen
share runs 23.6–50.2%, so the outcome turns on the MEASURED walk/pieces/
verify costs against the frozen columns), (b) the measured phase
decomposition (the mechanism datum: what exactly the enumeration was
paying for, and what floor remains when it is removed), and (c)
product-identity + G1 (the walk's own correctness). The register's WIN
interpretation clause is read as written if measurement contradicts this
arithmetic; the bars are never shopped.

## 6. The substrates (frozen, located first-hand)

- `audits/lambda112-bytes-sc1-census/` — the FING-SC1 stream convention +
  storage columns + n_cells_dimS (results-l112.json; the R1 anchor battery
  as λ135 ran it).
- `audits/lambda135-s-form/` — the derivation machinery + frozen columns
  (results-l135.json: derived_cells, perq_ops_S, mean_S_derived,
  derive_ops per-phase, Qstar_derived; report.md read first-hand in full;
  l135_sform.py read first-hand in full — the machinery copied VERBATIM
  from it with dated provenance, NEVER imported statefully, per the
  register's dependency check).
- `audits/lambda115-point-location/` — the build-ops column + op convention
  + query sets (results-pointloc.json; run_pointloc.py build_ops counting
  read first-hand at l.862–871; §5 convention: 1 unit per exact rational
  mul/add-sub/cmp, integer/index control flow uncounted, dual counters,
  build-only div tally separate then included in build_ops_total).
- Frozen loaders imported UNMODIFIED: `experiments/exp-028-hinge-expansions/
  run_fc1.py` (main-guard verified by λ115/λ135; re-verified by grep this
  lane) → `reps` (net_eval, build). `probe_l92.py` NEVER imported;
  `l78-fg-p1-verify2.py` NEVER imported; `probe_pair87.py` not needed (no
  meet-search anywhere in this lane). The λ151 pinned-retrieval pre-repair
  idiom NOT needed (the current machinery reproduces the frozen columns —
  the R1/R3/R4 anchors assert it, the λ148 derive-repro precedent).
- Stream reconstruction (declared, as λ135 §3): the frozen per-net stream is
  rebuilt by the frozen serialization path and pinned against the frozen
  anchors (bytes_SC1 byte-count, coeffs string-exact, meta fields, flat-point
  concurrence) — reconstruction cost NOT part of derive_skip (the stream is
  frozen data).

## 7. Verification battery (pre-committed; λ135's, inherited + the
product-identity gates)

- **R1 (λ112 substrate regression)**: 28/28 anchors as λ135 (bytes/coeffs/
  meta/flat-point concurrence). Any failure = substrate break, halt.
- **R2 (λ115 query-set regression)**: rederived λ115 cells + make_queries
  reproduce frozen q_counts / n_query / n_cells, 28/28.
- **R3 (λ115 D-column regression)**: eval_D per-query ops == frozen
  perq_ops D column, per query, 28/28; mean_D == 24 exact.
- **R4 (enumeration anchor)**: walked final cell count == frozen λ112
  n_cells_dimS AND frozen λ135 derived_cells, 28/28.
- **PI (product identity — the KILL-bar, F1)**: per net, all four gates of
  §2.1 clause 2; ANY divergence = KILL, the diverging cell identified and
  recorded per net, never patched.
- **G1**: derived eval_S == net_eval on the FULL frozen Q(net), 28/28, 0
  mismatches; dual counters per query; **G1.3** red/green sensitivity
  (one term corrupted → ≥ 1 mismatch per net) — the validator must not be
  vacuous.
- **GEN (generator parameter battery)**: per entry, the structured-parameter
  piece == the frozen closure at a battery of points on both sides of all
  three walls; δ-proportionality asserted; sub-triple == the stored (i,j,m).
- **WALK (walk-consistency battery)**: per cell, maintained vertex set ==
  cell_vertices(canonical cons) vertex set (the classical fact, verified);
  sign-vector/cons/centroid-midpoint consistency; per-cell hinge
  accumulator == aff + Σ γ_w ε_w ℓ_w recomputed from coefficients at walk
  end (exact triple equality).

## 8. The measurements (frozen plan)

1. **L0**: this skeleton + the machinery pins (copied blocks sha-noted; the
   frozen columns loaded; the op convention transcribed).
2. **L1**: compile all 28 via the incremental route; PI gates; G1; R1–R4.
3. **L2**: the derive-cost table — per net: derive_skip (phase-decomposed:
   d2′/walk/pieces/verify/assembly) vs derive′ frozen (phase-decomposed) vs
   λ115 build frozen; dual counters (F2); the Q*″ recompute at derive_skip
   (Q*″ = derive_skip_total / max(1, D_mean − S′_mean), exact Fractions);
   the A-RIDE secondary cost co-reported (non-gating).
4. **L3**: the bar read VERBATIM both ways, never shopped; the graded-middle
   reading if applicable (§2.1); the mechanism statement as measured.
5. **Dated results layer** + STATE.md tail (own labels λ157/unit 173; NO
   CRITIC-PROTOCOL ledger amendment — the sibling λ156's close covers BOTH
   in-flight consumptions λ156/unit 172 + λ157/unit 173 → NEXT FREE
   λ158/unit 174, per the f49fce2 item-5 precedent).

## 9. Cost budget (honest, pre-committed)

≤ 15 CPU-min hard ceiling, nice 19. Projection from λ135's measured wall
(27.6 s for its FULL census incl. two derive passes + 36k queries ×2 +
CF re-eval): this lane adds one walk + one λ135-machinery re-derivation
(the PI gate) + one CF walk + the same query batteries — minutes-scale,
single core, far under the ceiling. If any net's projected cost exceeds
the budget it is halted and recorded, never silently shrunk.

## 10. Novelty / credits (engagement pre-declared; completed post-run)

- **Serra–Tjandraatmadja–Ramalingam (arXiv:1711.02114, ICML 2018) and
  Serra–Ramalingam (arXiv:1810.03370, AAAI 2020)** — MANDATORY CREDIT, read
  first-hand (abstracts, this lane, 2026-11-22): exact region enumeration via
  a mixed-integer formulation (1711.02114: "a first method to perform exact
  enumeration or counting of the number of regions by modeling the DNN
  with a mixed-integer linear formulation") and the region-enumeration-cost
  genre anchor (1810.03370's own framing: "enumerating these regions is
  prohibitive") — the pain DERIVE-SKIP attacks is their named pain.
  [ATTRIBUTION CORRECTION, dated 2026-11-22, binding from the orchestrator's
  incident layer and verified at arXiv first-hand: 1810.03370 = Serra–
  Ramalingam, "Empirical Bounds on Linear Regions of Deep Rectifier
  Networks", AAAI 2020, TWO authors — the three-author team is 1711.02114
  (ICML 2018) only. This lane's original skeleton (e5a264b) carried the
  conjoined three-author attribution for both; corrected here BEFORE any
  registered run; no other content of the credit line changes.]
  DELTAS (declared): this lane is an exact-op-count census of a SPECIFIC
  enumeration-free alternative (a classical incremental walk) on a frozen
  stream substrate with product-identity kill-bars — never a counting
  method, never a bound, never MILP.
- **The classical incremental arrangement-construction line
  (Edelsbrunner–O'Rourke et al.; not arXiv-era)** — credited as the
  ALGORITHM GENRE (insert lines one at a time, split/merge faces, the zone
  theorem bounding insertion work; the λ120/TJB-2003 discipline of
  crediting classical compiled-PWA work carries). This lane's walk is a
  small exact-arithmetic instantiation of the genre, on a box-clipped
  arrangement, at cohort scale — no asymptotic claim anywhere.
- **YANNs (arXiv:2505.07054; journal CompChemEng 2026)** — the
  representation-genre neighbour, read first-hand (abstract, this lane):
  exact PWA representation with efficient-inference claims. DELTA
  (scan-grade): no exact-op-count census of a derivation ALGORITHM against
  a stored-substrate alternative with product-identity kill-bars; no
  compile-cost-vs-build comparison on a frozen cohort.
- **TJB-2003 (Tøndel–Johansen–Bemporad)** + Lee–Preparata 1977 /
  Sarnak–Tarjan 1986 / Kirkpatrick 1983 — the classical compiled-evaluation
  and point-location credits (inherited verbatim from λ115/λ135).
- **λ112 / λ115 / λ135 / λ145 / λ148** — the programme's own frozen
  instruments (the stream; the op convention + build column; the derive
  path + frozen product; the 82% per-slab datum; the
  product-structural-not-line-count separation).
- **SCAN PROVENANCE (binding caveat)**: this lane's own targeted scan ran
  2026-11-22 — websearch LIVE 3/3 this date (3 probes, all returned
  results — consistent with λ154/λ155's flaky-but-live, stronger than
  λ152's dead pass). Nearest surfacings recorded scan-grade: 2510.17622
  (Just-In-Time PWL semantics for ReLU networks — a timing-flavoured
  semantics neighbour of λ145's WHEN axis, no exact-op census), 2610.26795
  (Caterpillar net — representation existence, no cost census), 2503.13001
  (linear-size ℝ² representations — size, not compile cost), the classical
  zone-theorem lecture/Handbook lineage (the genre credit). NO fresh
  < 6-month work found on derivation-algorithm exact-op-cost censuses.
  **NO scan is treated as exhaustive** (the register's ruling carried).

## Dated log

- 2026-11-22: lane fired. Register §C-4 + the adjudication layer + the H024
  deferral read FIRST-HAND in full. λ135 report + l135_sform.py + results
  phase columns; λ115 run_pointloc.py (build_ops counting l.862–871) +
  report; λ112 serialization + n_cells_dimS; λ145's 82% + slab datum
  (l.575–578, l.742–746); λ148's structural finding (l.562–567) — all read
  first-hand. Mandatory credits read first-hand (1711.02114, 1810.03370,
  2505.07054 abstracts); own scan run (websearch live 3/3, outcomes
  recorded §10). THIS skeleton written and committed BEFORE any
  implementation or run. Bars frozen at this commit.
- 2026-11-22 (orchestrator continuation): λ136-incident standing rule
  acknowledged — probe_pair87.py was NEVER imported by this lane (declared
  not-needed at the skeleton; worktree verified clean on
  results-l136.json). Binding credit correction applied to §10:
  1810.03370 = Serra–Ramalingam (two authors); 1711.02114 is the
  three-author team.
- 2026-11-22 (implementation + bring-up): l157_derive_skip.py assembled —
  copied machinery extracted BYTE-EXACT from l135_sform.py (sed ranges,
  verified), dated adaptations only where declared (F3 sentinel in
  cells_of; structured-params in _rescaled_gen / sc1_gens_for_flat /
  reconstruct_gens; one unpack line in derive_structure). Smoke bring-up
  bug #1 (recorded, fixed BEFORE any registered run): this lane's
  mean_frac seeded its accumulator with a bare int, so int/int produced a
  float and broke the exact-Fraction PI comparison at gate (b2) on
  rand02 (everything upstream had already passed: self_test toys, F2
  dual counters, PI struct equality, per-query ops column equality);
  restored λ135's verbatim F(0)-seeded mean_frac.

## 11. DATED RESULTS LAYER (registered run, 2026-11-22)

### 11.0 Run provenance

Registered run: `nice -n 19 python3 l157_derive_skip.py` over all 28
primaries in the frozen PRIMARY order, single process, this lane's
machine slot; implementation commit 864aa40 (machinery pins + the frozen
pipeline + smoke evidence `results-l157-smoke.json`, same commit);
prereg skeleton e5a264b. Artifact: `results-l157.json` (this directory,
committed with this layer). Wall-clock context only (§27: NO wall-clock
claim, never gating): 26.3 s total, 1.9 s max per net — far under the
≤ 15 CPU-min ceiling. Every verdict below is exact-integer /
exact-Fraction; zero floats in any decision path.

### 11.1 Falsifiers + verification battery (28/28 clean)

- **F1 product-identity: 0/28 kills.** All four §2.1 gates on every net:
  (a) cell count == frozen `derived_cells` == frozen `n_cells_dimS`;
  (b) per-query ops′ == frozen `perq_ops_S`, PER QUERY, list equality
  28/28; (b2) mean_S′ == frozen exact (e.g. rand02 14344/653);
  (c) assembled structure byte-equal to the same-session λ135-machinery
  re-derivation (`derive_structure`, copied verbatim; its single
  `cells_of` call per net is the F3 sentinel's only firing — battery
  context, outside the counted pipeline); (d) walked cell set ==
  enumerated cell set (walked cons == `cons_for` per cell; walked
  polygon vertex sets == λ115 `cell_vertices`, full-dim CCW).
- **F2 dual counters: silent.** SITE == CF per phase per net on walk and
  pieces; on verify, SITE == CF − fstr-share with the copied-machinery
  share identified exactly (fstr build cost 0; eval share e.g. rand02
  {mul 10,824, add 10,284, cmp 3,198, div 738}). The plain-Fraction and
  CF runs produced identical structures on all 28.
- **F3 enumeration-free: holds on all 28.** The runtime sentinel fired
  ZERO times inside the counted pipeline; the polynomiality bound
  (created ≤ 1 + n_walls·n_final) held on all 28 (walk totals: 1,301
  cells created, 459 degenerate children killed, 702 crossings, 3,378
  clip tests).
- **G1: clean 28/28.** eval_S(struct′) == reps.net_eval on the FULL
  frozen Q(net): 36,490 queries, 0 mismatches (S′ and D both); G1.2 CF
  dual counters per query: 0 disagreements; G1.3 red/green: the corrupted
  control fired on every query of every net (red == n_query 28/28),
  green 0.
- **Lane batteries.** WALK: incremental hinge accumulator == direct
  one-shot coefficient sum on every final cell, 28/28. GEN: the
  coefficient-side composed pieces == the frozen generator closures on
  per-flat sector samples, 28/28. V-phase: 4,884 exact piece-vs-stream-
  expansion checks (interior midpoints + edge midpoints + vertices),
  all passed. R1–R4 substrate anchors (bytes_SC1, coefficients, flat
  points, q_counts, n_query, frozen D column, cell counts): all held.

### 11.2 The measured cost table (PRIMARY pipeline, λ115 op convention)

derive_skip phases: d2′ (generators, copied) | walk (W1–W3) | pieces (P)
| verify (V, incl. the fstr expansion evals) | assembly (A-VERBATIM,
copied). Comparator columns frozen: derive′ = λ135 `derive_ops_total`;
build = λ115 `build_ops_total`. "≥D′/2" is the LOSE cost clause
(2·derive_skip ≥ derive′) per net.

| net | walls | cells | st | d2′ | walk | pieces | verify | assembly | **derive_skip** | derive′ | build₁₁₅ | skip/derive′ | ≥D′/2 |
|-----|-------|-------|----|-----|------|--------|--------|----------|----------------|---------|----------|--------------|-------|
| 02 | 7 | 22 | OK | 3893 | 3410 | 351 | 26848 | 92313 | **126815** | 289831 | 1512 | 0.438 | n |
| 03 | 5 | 12 | OK | 2550 | 1577 | 158 | 10457 | 29931 | **44673** | 74583 | 693 | 0.599 | Y |
| 05 | 4 | 9 | OK | 1276 | 1086 | 67 | 5797 | 17677 | **25903** | 39179 | 653 | 0.661 | Y |
| 06 | 7 | 22 | OK | 3824 | 3406 | 363 | 26848 | 92122 | **126563** | 289497 | 1513 | 0.437 | n |
| 15 | 4 | 9 | OK | 1302 | 989 | 55 | 5785 | 18445 | **26576** | 39797 | 612 | 0.668 | Y |
| 22 | 7 | 22 | OK | 3854 | 3613 | 369 | 26884 | 87988 | **122708** | 287290 | 1593 | 0.427 | n |
| 23 | 6 | 18 | OK | 2686 | 2599 | 194 | 17720 | 62184 | **85383** | 160586 | 1105 | 0.532 | Y |
| 27 | 6 | 18 | OK | 2578 | 2518 | 194 | 17720 | 60653 | **83663** | 158747 | 1086 | 0.527 | Y |
| 30 | 4 | 9 | OK | 1274 | 989 | 55 | 5785 | 17802 | **25905** | 39157 | 615 | 0.662 | Y |
| 07 | 7 | 22 | OK | 3826 | 3641 | 363 | 26920 | 86923 | **121673** | 285818 | 1207 | 0.426 | n |
| 08 | 7 | 22 | OK | 3854 | 3590 | 363 | 26872 | 84825 | **119504** | 284272 | 1571 | 0.420 | n |
| 09 | 7 | 22 | OK | 3921 | 3511 | 363 | 26875 | 85885 | **120555** | 285422 | 1579 | 0.422 | n |
| 10 | 4 | 9 | OK | 1276 | 1012 | 67 | 5800 | 17683 | **25838** | 39434 | 619 | 0.655 | Y |
| 11 | 3 | 6 | OK | 1274 | 576 | 49 | 3244 | 9657 | **14800** | 20826 | 612 | 0.711 | Y |
| 12 | 6 | 18 | OK | 2645 | 2597 | 194 | 17720 | 61840 | **84996** | 159810 | 1102 | 0.532 | Y |
| 14 | 3 | 6 | OK | 1276 | 576 | 49 | 3244 | 9457 | **14602** | 20631 | 619 | 0.708 | Y |
| 16 | 4 | 9 | OK | 1274 | 993 | 55 | 5785 | 17682 | **25789** | 38959 | 615 | 0.662 | Y |
| 17 | 7 | 22 | OK | 3826 | 3558 | 363 | 26920 | 87053 | **121720** | 286608 | 1208 | 0.425 | n |
| 18 | 6 | 18 | OK | 2578 | 2518 | 194 | 17720 | 60680 | **83690** | 158782 | 1088 | 0.527 | Y |
| 19 | 7 | 22 | OK | 3854 | 3598 | 369 | 26887 | 85441 | **120149** | 284817 | 1572 | 0.422 | n |
| 20 | 7 | 22 | OK | 3826 | 3641 | 363 | 26920 | 88469 | **123219** | 287428 | 1238 | 0.429 | n |
| 21 | 5 | 12 | OK | 2578 | 1547 | 158 | 10457 | 29106 | **43846** | 73881 | 698 | 0.593 | Y |
| 24 | 5 | 12 | OK | 2578 | 1543 | 158 | 10457 | 29020 | **43756** | 73764 | 676 | 0.593 | Y |
| 26 | 6 | 18 | OK | 2550 | 2588 | 188 | 17675 | 60273 | **83274** | 158449 | 1432 | 0.526 | Y |
| 29 | 6 | 18 | OK | 2550 | 2587 | 188 | 17672 | 59265 | **82262** | 157341 | 1438 | 0.523 | Y |
| 01 | 4 | 9 | OK | 1302 | 985 | 55 | 5785 | 18552 | **26679** | 39977 | 611 | 0.667 | Y |
| 04 | 6 | 18 | OK | 2550 | 2599 | 194 | 17720 | 58986 | **82049** | 157065 | 1100 | 0.522 | Y |
| 25 | 4 | 9 | OK | 1302 | 989 | 55 | 5785 | 18379 | **26510** | 39708 | 597 | 0.668 | Y |

Ranges: **derive_skip 14,602–126,815**; derive′ 20,631–289,831;
build 597–1,593. derive_skip = 0.42–0.71× derive′ (the incremental route
is 1.4–2.3× cheaper than the enumerated derive) and **23.6–100.8× the
λ115 structure build**. Per-phase: walk 576–3,641 (replaces frozen d4
4,008–144,398 at **2.4–14.4%** of its cost); pieces 49–369 + verify
3,244–26,920 (together replace frozen d5 6,189–52,719 at **50.7–54.4%**);
d2′ 1,274–3,923 (≈ frozen d2, copied); assembly 9,457–92,313 (≈ frozen
d6, copied).

### 11.3 The mechanism datum (the honest negative's missing mechanism)

With the enumeration removed, derive_skip is **ASSEMBLY-DOMINATED**:
64.8–72.8% of the total is `build_structure` over the derived cells —
the λ115 product-assembly machinery itself, not enumeration. And
assembly ALONE (9,457–92,313) exceeds the ENTIRE WIN clause-1 budget
(10×build = 5,970–15,930) on **28/28** — the §5 pre-analysis, now
measured. The compile cost does not dissolve when the enumeration is
replaced; it LOCALIZES in the product-assembly stage. λ145's 82%
enumeration-share datum and λ148's structural finding gain their
mechanism: the enumeration is a real but replaceable share, while the
structure build is the load-bearing floor of exact stream-side
derivation at this architecture. The walk's advantage grows with
arrangement size — the LOSE cost clause splits exactly by wall count:
all 19 nets with 3–6 walls land ≥ derive′/2 (0.52–0.71×), all 9
seven-wall nets land below (0.42–0.44×) — yet even the best case
(rand22: 0.427× derive′) is 77.0× the λ115 build.

**Q*″** (derive_skip amortization threshold, exact per net in
`results-l157.json`): 1,602.73–62,681.11 queries, vs the frozen Q*′
2,264.48–143,375.17 — the thresholds drop by the measured 1.4–2.3×
factor and remain far above any plausible per-structure query load. The
Q*′ pain point NARROWS by that factor; it does not dissolve.

### 11.4 Secondary A-RIDE (non-gating; prereg §4)

Assembly consuming the walk-MAINTAINED polygons instead of recomputing
`cell_vertices`: **11.2–19.2%** of A-VERBATIM's assembly cost
(1,078–17,716 ops), product-identical on 28/28 (semantic equality
asserted: bs/slabs/trap/cells/M + line sets). Even under this secondary
best case, derive_skip would remain **1.01–3.99× the WIN clause-1
budget on 28/28** — clause 1 is unreachable under the secondary reading
as well. Context only: the bars are read on the PRIMARY column.

### 11.5 THE BAR READ (VERBATIM both ways; thresholds frozen at e5a264b)

- **BAR-SKIP-WIN** — "on ≥ 20/28, derive_skip ≤ 10× the λ115 structure
  build AND product-identity clean AND G1 clean": clause 1 count
  **0/28** (derive_skip is 23.6–100.8× the build against the ≤ 10×
  threshold; product-identity IS clean 28/28 and G1 IS clean 28/28,
  but clause 1 is zero). **0 < 20 → BAR-SKIP-WIN DOES NOT FIRE.**
- **BAR-SKIP-LOSE** — "on ≥ 20/28, derive_skip ≥ derive′/2 (or
  product-identity fails on ≥ 1 net)": cost-clause count **19/28**
  (one net short of the frozen threshold; the split is exactly the
  3–6-wall nets vs the 7-wall nets, §11.3); product-identity fails on
  **0** nets. **19 < 20 and 0 → BAR-SKIP-LOSE DOES NOT FIRE.**
- **GRADED MIDDLE** (§2.1, pre-committed): neither ≥ 20/28 threshold is
  met, product-identity clean, G1 clean → **the graded middle lands:
  the measured map of §11.2–§11.4 stands as the result, never
  elevated** (the C-2 λ153 precedent). No bar shopped: 19/28 is recorded
  as measured; the frozen threshold stands.

### 11.6 Status

ALL RESULTS **PROVISIONAL (§28)** pending the orchestrator's first-hand
adjudication. Nothing here is elevated to a registrable finding; the
lane's deliverable is the measured map: the enumeration-free incremental
derive reproduces the frozen λ135 product EXACTLY on all 28 primaries
(all falsifiers silent, all batteries clean) at 0.42–0.71× the
enumerated derive's cost — and the compile-lose caveat localizes in the
assembly stage, which alone exceeds the WIN budget on 28/28.

---

## ORCHESTRATOR ADJUDICATION LAYER (2026-11-22, ~10:45 CET) — λ157
## ADJUDICATED ACCEPT: THE GRADED MIDDLE STANDS (wave-9 CLOSED)

First-hand recompute from the machine records (results-l157.json joined
against the frozen results-l135.json columns), every leg:

1. **Bar arithmetic (raw ops, never the lane's flags)**: WIN clause 1
   — derive_skip ≤ 10×λ115-build — **0/28** (measured 23.6–100.8×; the
   skeleton's honest §5 pre-analysis confirmed). LOSE cost clause —
   2·derive_skip ≥ derive′ — **19/28, one net short of the frozen
   ≥ 20**; the split is exactly the wall census: all 19 nets with
   3–6 walls land at 0.52–0.71× derive′, all 9 seven-wall nets at
   0.42–0.44×. PI-fails: 0. **NEITHER BAR FIRES — the pre-committed
   graded middle lands** (§2.1, the λ153 precedent; no bar shopped).
2. **Product-identity kill-bar**: PI clean 28/28, divergences empty on
   every net; the CROSS-RECORD half recomputed — l157's
   cells/ops_total/walls/flats columns are **EXACT against the frozen
   λ135 columns on 28/28**, and the Q\*′/mean-S′/build-ops/mean-D
   joins are exact too. The incremental walk reproduces the enumerated
   derive's product bit-for-bit.
3. **G1**: clean 28/28, **36,490 queries, 0 mismatches** (mism_S,
   mism_D, dual_bad, green all zero on every net). [Orchestrator
   self-catch recorded: the orchestrator's first G1 probe read a
   nonexistent field and returned 0/28 — the λ156 closure-read pattern
   repeating; caught and fixed before any conclusion, no record
   affected.]
4. **Q\*″**: exact recompute with the frozen §8 formula
   (derive_skip_total / max(1, D_mean − S′_mean)) — **28/28 exact**,
   range 1,602.73–62,681.11 vs Q\*′ 2,264.48–143,375.17; drop factor
   1.41–2.38×. The Q\*′ pain point NARROWS; it does not dissolve.
5. **F3**: enum_guard_pipeline_calls = 0 on all 28 (one battery call
   per net, the declared baseline-only use); the 2^n pattern in source
   is the verbatim-copied λ135 baseline, sentinel-counted — verified
   in the pre-adjudication window. F1/F2 silent. Polynomiality held.
6. **A-RIDE secondary**: clean + product-identical 28/28, share
   11.2–19.2% of assembly recomputed; even that best case is 1.01–3.99×
   the WIN budget — clause 1 unreachable under the secondary reading
   too, as reported.
7. **Discipline**: λ136 incident heeded (probe_pair87.py never
   imported — header l.30); the binding 1810.03370 = Serra–Ramalingam
   credit correction APPLIED in §10; bring-up bug honestly disclosed
   and fixed pre-run; bars transcribed verbatim at the skeleton
   (orchestrator-verified pre-adjudication); the graded middle never
   elevated.

**THE REGISTERED RESULT (the mechanism datum, now adjudicated)**: the
2^n enumeration of the exact stream-side derive is a REAL but
REPLACEABLE share — the incremental walk reproduces the frozen product
exactly at 0.42–0.71× the cost — and the compile-lose caveat
**LOCALIZES in the product-assembly stage** (64.8–72.8% of the total;
assembly ALONE exceeds the entire WIN budget on 28/28). λ145's 82%
enumeration-share datum and λ148's product-structural finding gain
their bridge: enumeration replaceable, structure build the
load-bearing floor of exact derivation at this architecture. The
walk's advantage grows with arrangement size (the 7-wall nets sit at
the bottom of the cost ratio) — the composition axis gains a measured
footing.

**WAVE-9 CLOSED**: λ152 (register) + λ153 UNIVERSAL + λ154 NESTED +
λ155 LINE-LIVE + λ156 BOUNDARY-LAW + λ157 GRADED-MIDDLE — all landed,
all first-hand adjudicated. Four substantive fires, one graded middle
(λ153's confound), one instrument-protecting anatomy (λ156), and this
lane's cost-map middle; the register's premise defects all resolved by
dated layers.

**H024 FIRING DECISION (executes NOW per the dossier, e7273bb)**: the
outcome is neither branch of the dossier's dichotomy — the compile
narrows (1.41–2.38×) without dissolving, and the 1.21× per-query gap
is untouched (product-side). RULING: fire H024 as **λ158/unit 174**
with the QUERY-SIDE frame primary (BAR-GLUE-RECOVERS/NOGAIN on the
1.21× gap, product-identity kill-bar, c\*″ sharpening) and the
COMPOSITE reading (glued product × the enumeration-free walk) as the
declared secondary branch — the walk's measured size-scaling (0.42×
at 7 walls; assembly-dominated) makes the coarser glued product the
walk's best case, so the composite gains a measured rationale to
pre-register rather than a WIN-contingent trigger. The wave-10
creative-candidates scan fires in parallel as **λ159/unit 175**
(post-wave-9 landscape; H024's outcome declared excluded with its
branch structure, the exp-045 precedent).
