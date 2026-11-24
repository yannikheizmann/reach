# Exp-017: exact tropical-rational sizes vs the QDADD (OQ4 / Front C)

Frozen pre-registration. The smoke probe (§7) must run BEFORE the
registered run; its output is recorded in §8. Hand tables below are
PRE-REGISTERED and falsifiable; the probe cross-validates them
against the machinery and any correction is logged in §0.

## 0. Correction log (honesty record)

Corrections are appended, never silently applied. E-017-a..e were
self-caught during the pre-probe machinery review (the
composition/merge/dim-2 convention audit), BEFORE any probe run —
the exp-016 lesson that rushed hand models get caught, applied by
re-deriving every registered table entry against the exact
machinery semantics before writing the probe. E-017-f was caught
BY the probe's first execution (18 FAILs, one mechanism) — the
pre-registration/probe split doing exactly its job.

- **E-017-a (definitional):** §2's "pruned_global(P)" conflated two
  distinct quantities. SPLIT: (i) **P_R²** = pieces of the composite
  P on all of R² (the §4.2 column; computed by running the same
  cell+gluing machinery on a CERTIFIED big box [−M,M]², M exact
  rational from all pairwise line-intersections and axis
  intercepts); (ii) **pruned_hull(P|s)** (supplementary, per parent)
  = monomials of the parent's tropical expansion surviving GLOBAL
  pruning = upper-hull vertex count of the ≤ 2^|J⁺| ≤ 4 subset-sum
  points (the [C-01]/[C-02] Newton-polytope-vertex notion,
  machinery-computable via dim2d on the extended parent, no ε-LP
  needed after form dedup).
- **E-017-b (§4.2 values):** the pruned_global column applied the
  piece-merge convention inconsistently (CI row merged, CIIa/CIII
  rows counted pre-merge cells). With one convention (pieces =
  maximal affine regions, merged): CIIa 5→4, CIII 5→4. ALL EIGHT
  classes now predict P_R² = 4. Box-vs-global gaps become
  0,0,0,1,2,2,2,2; the previously registered "CII/CIII asymmetry
  (2 vs 3)" is dead — the honest asymmetry is CIIa gap 1 (only the
  far-side 0-piece is new; the {x₂}-piece extends and merges) vs
  CIII gap 2 (both the u₁-piece and the sum-piece are new).
- **E-017-c (§4.2 values):** the Q_B column omitted the
  composition kinks of σ∘z₁ (σ(z₁) = z₁ on {z₁>0} still carries
  z₁'s OWN kinks). Corrected: Q_B(CI) 2→3, Q_B(CIIa) 2→3,
  Q_B(CIIb) 1 → {1 iff ν=0, 2 iff ν≠0}. Column now:
  3, 2, 4, 3, {1,2}, 1, 1, 2.
- **E-017-d (new wall splits, predicted):** at ν=1 the x₂-kinks of
  σ(z₁) (strength −ν) and σ(z₃) (strength +1) cancel in P:
  P = u₁+(1−ν)x₂⁺ on the z₁-forced side is affine across {x₂=0}
  iff ν=1. Predicted splits: CIIa ν=1: P_B 3→2 (grid: (±1,2,1),
  (±1,3,1), (2,5,1)); CIIb ν=1: P_B 2→1 (grid: (±1,4,1), (±1,5,1),
  (±1,7,1), (2,7,1)). CI is unaffected (z₁ unforced: the {z₁>0}
  region's two sides have forms u₁ vs u₁−νx₂, never equal for
  ν>0). Q_B's ν=0 split inside CIIb (E-017-c) is the reader-sign
  wall. The refinement_B column is UNCHANGED (4,4,4,3,2,2,2,2):
  at CIIb ν=1 P has no kinks and the refinement is Q-driven (=2,
  coincidentally the regular value); at CIIa ν=1 the refinement is
  3 (P's u₁-piece splits by Q's x₂-kink), again the regular value
  with a different mechanism. f_B and FD_total unchanged.
- **E-017-e (P-D refined to P-D′):** the 24-census-class constancy
  is now PREDICTED TO FAIL on the Q_B signature, with witness pair
  (w,δ,ν) = (1,3,0) vs (1,3,−1/2): both CIIb, predicted identical
  census tables (same dims1, same FD terminals: at (1,0) t=(1,1,0)
  both; at (1,1) t=(1,1,1) both), but Q_B = 1 (ν=0: Q = u₁ affine)
  vs Q_B = 2 (ν=−1/2: Q = u₁+(1/2)x₂⁺ has the {x₂=0} kink). I.e.
  the reader-sign wall is predicted TROPICAL-VISIBLE but
  QDADD-INVISIBLE. The run adjudicates whether these two nets
  really share a census class (if the 24-classes happen to separate
  ν=0 after all, P-D′ passes trivially there and the split claim
  dies — either outcome is the deliverable).
- **E-017-f (probe-caught, first execution):** the ν=1 x₂-kink-
  cancellation wall of E-017-d extends further than registered.
  (i) E-017-d's "CI unaffected" claim is WRONG. The merging pair
  is P's B⁺-piece {u₁>0, x₂≤0} (form u₁) with P's D⁺-piece
  {x₂>0, z₁>0} (form u₁+(1−ν)x₂ — NOT σ(z₁)'s own form u₁−νx₂;
  comparing that pair was the error), which coincide iff ν=1; and
  both pieces are realized inside B exactly when u₁ crosses inside
  B, i.e. throughout class CI. So P_B(CI, ν=1) = 3 (probe witness
  (1,0,1): machinery 3 vs registered 4). (ii) E-017-b's "P_R² = 4
  for ALL classes" is WRONG at ν=1: the same form pair merges
  GLOBALLY (the u₁-piece and the sum-piece), so P_R² = 3 at ν=1
  for every ν>0 class: CI, CIIa, CIIb, CIII. Probe evidence: 18
  FAILs, all and only the ν=1 stratum — (1,0,1) [CI], (1,−3,1)
  [CIII], (±1,2,1), (±1,3,1), (2,4,1), (2,5,1) [CIIa], (±1,4,1),
  (±1,5,1), (±1,7,1), (2,7,1) [CIIb], (±1,−2,1), (2,−4,1) [CIII
  P_R²]; 835 other checks passed (every per-parent table, all six
  D-nets, all ν=0 splits, all tilted walls, all cross-validations).
  Registered consequences, applied before the run: §4.2 CI row
  P_B 4→3 at ν=1; P_R² column 4→3 at ν=1 for CI/CIIa/CIIb/CIII;
  box-vs-global gap at ν=1: CI 0 (3 vs 3), CIIa 1 (2 vs 3), CIIb
  2 (1 vs 3), CIII 1 (2 vs 3 — the global merge eats one far-side
  piece); Q_B, refinement_B, f_B, FD_total and ALL of §4.1 are
  ν=1-independent (the merge is a cross-parent gluing phenomenon
  only). P-D′'s exception list is EXTENDED by the ν=1 stratum: ν=1
  nets share their census sign-tables with ν≠1 nets of the same
  phase class while P_B/P_R² differ — more tropical-visible,
  QDADD-invisible wall instances (the E-017-e reader-sign witness
  stands unchanged).

## 1. Question and context

OQ4: "What are exact tropical-polynomial sizes for small trained
nets, and does tropical factorization compress them?" Re-scoped
(STATE next-actions item 1): the live gap is the NON-generic /
box-restricted regime — exactly where our censused universe lives
(deliberate degeneracies: blooms, walls, duplicates, forced rows,
always-active units). Literature anchors, already firsthand-verified
in knowledge/litnotes/C-math-structure.md: [C-01] Zhang–Naitzat–Lim
2018 (ReLU nets ≡ tropical rational maps; linear regions ↔
Newton-polytope vertices, generic; one-hidden-layer zonotope bound
Σ_{i≤d} C(n_l, i)); [C-02] Lezeau et al. 2024–26 (region algorithm
from the tropical form; monomial pruning claim). We rely on NOTHING
 remembered: only these verified statements and our own machinery.

**Q-E3.** For the censued universe: what are the exact tropical-
rational sizes (expanded / pruned-on-box / pruned-global monomial
and region counts of the P and Q split), how do they compare to
the exact sizes we already control (QDADD FD paths, exact function
regions), and is the tropical data class/stratum-constant?

## 2. The tropical split (definitions, exact)

Our nets: f = Σ_j w_j σ(z_j), w_j = outw_j. Sign split (C-01's
construction, output layer):

  P = Σ_{j: w_j>0} w_j σ(z_j),   Q = Σ_{j: w_j<0} |w_j| σ(z_j),
  f = P − Q.

P is the function of the SUB-NET N⁺ (outw zeroed outside J⁺); Q
likewise N⁻. All quantities below are per net N:

- **Expanded monomial counts**: exp(P|s) = 2^{|J⁺|}, exp(Q|s) =
  2^{|J⁻|} (the tropical expansion of the sum of maxes into
  subset-sum monomials; family-constant (4, 2) for outw (1,−1,1);
  (2, ·) for the single-live-row designed nets).
- **pruned_B(P|s)** = the number of pieces of P on the full-dim
  parent s ⊆ B = the number of nonempty sign-regions of the
  live-row forms {z_j|s : j ∈ J⁺} within s. Each piece of the
  convex max-form = one upper hull face surviving ON THE BOX
  ([C-02]'s pruning, box-restricted). MECHANICAL: exp-014's cell
  counter restricted to the J⁺ rows.
- **P_R² / Q_R² (composite-global pieces)** = pieces of the
  composite P (resp. Q) on ALL of R²: the same cell+gluing machinery
  run on a CERTIFIED big box [−M,M]² (M exact rational, computed
  from all pairwise intersections of the relevant kink lines plus
  axis-intercept bounds; certificate guarantees every global piece
  intersects the big box). The box-vs-global gap = P_R² − P_B
  measures what the box hides. (Split from pruned_hull per
  E-017-a.)
- **refinement** = #pieces of the common refinement of P's and Q's
  partitions = nonempty joint sign-regions of J⁺ ∪ J⁻ live rows =
  the FULL live-row arrangement cells (per parent: cells_full(s)).
  The tropical-rational bound: regions(f) ≤ refinement ≤
  pruned_B(P)·pruned_B(Q) (product bound; the slack between
  refinement and the product measures partition NESTING).
- **regions(f|s)** = pieces of f on s: the full-arrangement cells
  MERGED across adjacent cells with equal f-forms (the cancellation
  merge — for duplicate-row nets the merge is total).
- **FD paths** (the QDADD size, known machinery) and **regions_B(f)**
  (exp-014 gluing ground truth).

Scope: per-parent quantities only at FULL-DIM parents (dims1 = 2),
matching the QDADD machinery; dim-1 wall parents are out of scope
(honest limitation; the wall nets' global quantities are in).

## 3. The designed/registered universe

(a) The exp-013 GRID: 408 nets (w ∈ {1,−1,2} × δ ∈ 17 values ×
ν ∈ 8 values), rows (1,−ν),(1,−ν),(0,1), b2 = 0, outw (1,−1,1):
J⁺ = {1,3}, J⁻ = {2}, z₁ ≡ z₂ (the DUPLICATE pair cancels: f =
σ(z₃) = max(x₂,0) for every net — one function, one fingerprint,
known). 8 coarse classes (cell_of): CI/CIo/CIm (|δ| < 2|w|),
CIIa/CIIb (δ > 2|w| or δ = 2|w|), CIII/CIIIo/CIIIp (δ ≤ −2|w|).
Per-net exp-015 census table-class labels (24 classes) carried
over for the constancy test.
(b) The exp-016 six (D1, D1p, D2, D3, D4, D5): single-positive-outw
nets — the PURE-P contrast class (P = f, Q ≡ 0).

## 4. Registered hand tables (falsifiable)

### 4.1 Per-parent tropical table (ν-family; w > 0; w < 0 mirror
### predicted identical). Columns: (cells_P, cells_Q, cells_full,
### regions_f, paths, z). Only full-dim parents listed.

| class | (0,0) | (1,0) | (0,1) | (1,1) |
|-------|-------|-------|-------|-------|
| CI (ν>0) | 1,1,1,1,8,3 | 1,1,1,1,2,1 | 1,1,1,1,1,0 | 2,2,2,1,2,0 |
| CIo (ν=0) | 1,1,1,1,8,3 | 1,1,1,1,2,1 | 1,1,1,1,4,2 | 1,1,1,1,1,0 |
| CIm (ν<0) | 1,1,1,1,8,3 | 1,1,1,1,2,1 | 1,1,1,1,1,0 | 1,1,1,1,1,0 |
| CIIa | — | 1,1,1,1,2,1 | — | 2,2,2,1,2,0 |
| CIIb | — | 1,1,1,1,2,1 | — | 1,1,1,1,1,0 |
| CIII | 1,1,1,1,8,3 | — | 1,1,1,1,1,0 | — |
| CIIIo | 1,1,1,1,8,3 | — | 1,1,1,1,4,2 | — |
| CIIIp | 1,1,1,1,8,3 | — | 1,1,1,1,1,0 | — |

Mechanism notes: at (1,1) the class split is exactly z₁'s zero-line
cutting the parent (CI: cuts; CIIa: cuts iff ν > (δ−2|w|)/2 — the
CIIa/CIIb wall; CIm: forced, both terms same sign; CIo: forced).
At (0,1) the ν=0 classes show the BLOOM (z ≡ 0 rows: paths ×4).
regions_f = 1 everywhere except — nowhere: the duplicate
cancellation merges f to a single piece per parent on ALL classes.

### 4.2 Global (B-level) table. Columns: (P_B, Q_B, refinement_B,
### f_B, FD_total, P_R²). CORRECTED per E-017-b/c/d/f.

| class | tuple |
|-------|-------|
| CI | 4→3 if ν=1, 3, 4, 2, 13, 4→3 if ν=1 |
| CIo | 4, 2, 4, 2, 15, 4 |
| CIm | 4, 4, 4, 2, 12, 4 |
| CIIa | 3→2 if ν=1, 3, 3, 2, 4, 4→3 if ν=1 |
| CIIb | 2→1 if ν=1, 2→1 if ν=0, 2, 2, 3, 4→3 if ν=1 |
| CIII | 2, 1, 2, 2, 9, 4→3 if ν=1 |
| CIIIo | 2, 1, 2, 2, 12, 4 |
| CIIIp | 2, 2, 2, 2, 9, 4 |

Predicted structure: (i) P_R² = 4 for all classes at ν≠1 (the
composite global P realizes the four forms 0, u₁-piece, x₂-piece,
sum-piece — the global form list is class- and ν-independent
there); at ν=1 the sum-piece form u₁+(1−ν)x₂ equals the u₁-piece
form and the two merge globally (E-017-f): P_R² = 3 for
CI/CIIa/CIIb/CIII. Box-vs-global gaps at ν≠1: 0, 0, 0, 1, 2, 2,
2, 2 (CIIa's far side adds only the 0-piece; CIII's adds the u₁-
and sum-pieces); at ν=1: CI 0 (3 vs 3), CIIa 1 (2 vs 3), CIIb 2
(1 vs 3), CIII 1 (2 vs 3). (ii) Q's kink lines
⊆ P's EXCEPT when P's x₂-kink cancels (ν=1, E-017-d) — so
refinement = P_B except at CIIb ν=1 where it is Q-driven; the
column values 4,4,4,3,2,2,2,2 are constant per class either way.
(iii) The product bound pruned_B(P)·pruned_B(Q) overcounts the
refinement by the nesting factor (e.g. CI (1,1): 2·2 = 4 vs
refinement 2). (iv) Q_B = 3 for CI/CIIa (the three pieces
0, u₁, u₁−νx₂: the composition kinks of E-017-c), 2 for CIo
(u₁⁺) and CIIIp (|ν|x₂⁺), 4 for CIm (z₁ = σ(u₁)+|ν|σ(u₂) has all
four quadrant pieces), 1 for CIII/CIIIo (Q ≡ 0).

### 4.3 The exp-016 six (global): (P_B, Q_B, refinement, f_B,
### FD_total, expanded_P). Q ≡ 0 for all six (single-positive outw):
### refinement = P_B; the bound is trivially tight.

| net | tuple |
|-----|-------|
| D1 | 4, 1, 4, 4, 8, 2 |
| D1p | 4, 1, 4, 4, 8, 2 |
| D2 | 4, 1, 4, 4, 7, 2 |
| D3 | 4, 1, 4, 4, 13, 2 |
| D4 | 2, 1, 2, 2, 4, 2 |
| D5 | 1, 1, 1, 1, 6, 2 |

(f(D1) = f(D2) = f(D3) = x₁⁺+x₂⁺ shifted: 4 pieces each; f(D4) =
(x₁+3) + x₂⁺-shifted: 2; f(D5) ≡ 1: 1. D4's pruned_global(P) = 4:
u₁ = x₁+3 crosses OUTSIDE B — the pure instance of the
box-hiding gap.)

## 5. Registered predictions

- **P-A (per-parent tables):** §4.1 holds for EVERY grid net in
  its class, both w-signs (w-mirror identity), all 408 nets, at
  every full-dim parent. STRATUM CAVEAT registered: the TILTED wall
  (ν = (δ−2|w|)/2 within the grid) has z₁'s zero-line through the
  (1,1)-parent's box-corner only — predicted cells_P(1,1) = 1
  (forced-weak), NOT the interior value 2; likewise the |δ| = 2|w|
  edge nets keep the interior values (zero-line still crosses the
  parent interior). The probe adjudicates these wall rows BEFORE
  the run and the corrected table is frozen with the run.
- **P-B (global tables):** §4.2 exact for every grid net per class.
- **P-C (designed cohort):** §4.3 exact.
- **P-D′ (constancy, refined per E-017-e):** the full tropical
  signature (per-parent tuple + global tuple) is predicted CONSTANT
  on each exp-015 census 24-class within the grid EXCEPT the
  reader-sign wall pair (1,3,0)/(1,3,−1/2) (and its w-mirrors),
  predicted to share a census class with Q_B = 1 vs 2 — the
  tropical-visible, QDADD-invisible distinction. The run adjudicates:
  constancy holds/fails per census class; any FAILURE beyond the
  predicted witnesses (or the witness pair turning out
  census-separated) is the deliverable: the exact position of the
  tropical data in the QDADD's class hierarchy. EXTENDED per
  E-017-f: the ν=1 stratum joins the predicted exception list —
  ν=1 nets share their census sign-tables with ν≠1 nets of the
  same phase class while P_B differs (CI 3 vs 4, CIIa 2 vs 3,
  CIIb 1 vs 2) and P_R² differs (3 vs 4 in all four ν>0
  classes); all other members predicted constant per census
  class.
- **P-E (the size comparison, conjecture):** for every net in the
  universe: regions(f) ≤ refinement ≤ FD-paths (the QDADD never
  undersizes the tropical refinement); and regions(f) < refinement
  strictly iff cancellation merges exist (predicted exactly at the
  duplicate-row and P=Q-kink-sharing strata). Registered as a
  CONJECTURE the run evidences (per-net, 408+6 instances).
- **P-F (factorization, conjecture):** for every net and parent,
  the pruned Newton polygon of P (the surviving subset-sum slopes)
  is a parallelogram or degenerates (segment/point) — i.e. the
  only tropical factorization is the TRIVIAL one (the row
  structure); no nontrivial tropical factor ever compresses below
  the row basis. Exact per-parent hull-vertex computation; the
  2^|J⁺| ≤ 4 point sets make this exhaustive.

## 6. Run protocol

`run_exp017.py`: rebuild the 408 grid nets + the six designed nets
(net builders copied verbatim from exp-013/exp-016); for each net
and each full-dim parent: compute the live-row forms exactly
(Fraction arithmetic; masked forms from the layer data), the
sign-region cell counts via exp-014's `unit_cons_from_state` +
`dim2d` machinery (P-rows, Q-rows, all-rows), regions(f|s) via
adjacent-equal-form merging (union-find over shared kink-lines),
FD paths and z via the same machinery, the ≤ 4-point 3D upper-hull
test for pruned_global, the per-parent Newton polygon points +
Minkowski-degeneracy check; global quantities via the exp-014
gluing cross-checked against the per-parent assembly; compare
against §4 tables (P-A/P-B/P-C), constancy across the 24 census
classes (P-D), the inequality chain (P-E), factorization (P-F).
Output results/results.json + printed verdicts. Cost: 414 nets ×
≤ 4 parents × tiny exact geometry — CPU-trivial (< 1 min), no
randomness, exact Fractions.

## 7. Smoke probe (pre-run; output in §8)

`probe_smoke.py`: (i) recompute §4.1's per-parent tuples for ONE
representative per class (w=1 interior points: (1,0,1), (1,0,0),
(1,0,−1), (1,3,2), (1,3,−1), (1,−3,1), (1,−3,0), (1,−3,−1));
(ii) recompute §4.2's global tuples for the same, including the
E-017-b/c/d split rules; (iii) §4.3 for the six (FD numbers there
are recalled from exp-016's registered results — the probe
recomputes them; any mismatch is a §0 entry); (iv) the wall rows:
tilted points (±1,3,1/2), (±1,4,1), (±1,5,3/2), (2,5,1/2),
(2,7,3/2), (2,4,0), (±1,2,0); |δ|=2|w| edges (±1,±2,ν), (2,±4,ν);
the ν=1 split points (±1,2,1), (±1,3,1), (2,5,1) [CIIa: P_B=2],
(±1,4,1), (±1,5,1), (±1,7,1), (2,7,1) [CIIb: P_B=1]; the ν=0
CIIb split points (±1,3,0), (±1,4,0), (±1,5,0), (±1,7,0), (2,5,0),
(2,7,0) [Q_B=1] — adjudicated against the corrected §4.2 table;
(v) cross-validate: per-parent LAW (paths_s == cells_all·2^{z_s})
against the FD machinery on every probe net; f_B from the live-row
gluing vs exp-014's analyze()["f_regions"] on every probe net; FD
sets vs exp-013's EXPECTED_FD on all family probe nets; the
certified-big-box machinery vs the small box on the gap-0 CI-family
nets (P_R² == P_B must hold there — a real check of the
certificate). Any mismatch: §0 correction log + tables frozen
corrected before the run.

## 8. Probe output (recorded verbatim after execution)

**Execution 1 (2026-11-18, pre-correction).** 853 checks, 5.44 s.
Full output preserved verbatim in `probe-output-run1.txt`.
Verdict block:

```
total checks elapsed: 5.44 s
VERDICT: 18 FAIL(S) -- §0 correction log entries required, tables re-fr
eezed before the run
  FAIL: CI global (3, 3, 4, 2, 13, 3) == (4, 3, 4, 2, 13, 4)
  FAIL: CIII global (2, 1, 2, 2, 9, 3) == (2, 1, 2, 2, 9, 4)
  FAIL: wall global (2, 1, 2, 2, 9, 3) == (2, 1, 2, 2, 9, 4)   [x3: (±1,-2,1), (2,-4,1)]
  FAIL: wall global (2, 3, 3, 2, 4, 3) == (2, 3, 3, 2, 4, 4)   [x6: (±1,2,1), (±1,3,1), (2,4,1), (2,5,1)]
  FAIL: wall global (1, 2, 2, 2, 3, 3) == (1, 2, 2, 2, 3, 4)   [x7: (±1,4,1), (±1,5,1), (±1,7,1), (2,7,1)]
```

(the bracketed point identifications are editorial; the FAIL lines
are verbatim). All 18 = the ν=1 stratum, exactly the E-017-f
mechanism; the other 835 checks passed — every per-parent table
(§4.1 ALL confirmed at all 82 family probe nets incl. every wall
and edge), the six (§4.3 ALL confirmed), all ν=0 CIIb splits, all
tilted walls, and every §7(v) cross-validation: per-parent LAW,
f_B == exp-014 f_regions everywhere, FD sets == exp-013
EXPECTED_FD everywhere, f_B == f_R² == 2 on the family, and
P_R² == P_B on the gap-0 CI-family reps. Correction E-017-f
applied to §4.2 and P-D′; expectations updated.

**Execution 2 (2026-11-18, post-E-017-f).** 853 checks, 5.72 s.
Full output preserved verbatim in `probe-output.txt`. Verdict:

```
total checks elapsed: 5.72 s
VERDICT: ALL_PASS -- corrected tables confirmed; freeze and proceed to the registered run
```

Notable confirmed values: CI ν=1 rep (1,0,1) global
(3, 3, 4, 2, 13, 3); CIII ν=1 rep (1,−3,1) global (2, 1, 2, 2, 9,
3); CIIa ν=1 (2, 3, 3, 2, 4, 3); CIIb ν=1 (1, 2, 2, 2, 3, 3).
Supplementary hull data (no predictions attached): family
survivors per parent are 1 everywhere except the (1,1)-parent
(CI and CIIa ν-crossing: 2 survivors {u₁-slope, x₂-slope}, segment;
CIIb ν<0: 1; CIIb ν>0: 2). P-F held at every probed net/parent
(family reps, walls, edges): no triangle hulls (all vertex
counts in {1, 2}). Certified boxes: the six's printed M ∈ {2, 4,
5, 9} (D4's 9 — the certified box genuinely reaches past u₁'s
crossing at x₁ = −3); the registered run's full-universe range is
M = 2..23 (results.json; the large-|δ| nets' u-line axis
intercepts scale M up, exactness unaffected — all arithmetic is
exact rational regardless of M).

**Tables frozen as corrected (E-017-a..f). The registered run may
proceed.**

## 9. Results (after the registered run)

**Run (2026-11-18, `run_exp017.py`, output verbatim in
`run-output.txt`, data in `results/results.json`).** 28.3 s,
408 grid nets + the six, exact Fractions, CPU-only.

```
VERDICT: ALL_TABLE_CHECKS_PASS (P-A/P-B/P-C exact; P-E chain holds; P-F holds; P-D' adjudicated -- see census report)
```

- **P-A PASS:** all 408 grid nets match §4.1 at every full-dim
  parent (both w-signs, all walls/edges/tilted points); per-parent
  LAW holds everywhere; FD sets == exp-013 EXPECTED_FD everywhere
  (an independent re-verification of exp-013's P-1 by the
  tropical machinery).
- **P-B PASS:** all 408 match §4.2 incl. every split rule
  (E-017-c/d/f). f == σ(x₂) for the whole family (f_B == f_R² == 2,
  408/408).
- **P-C PASS:** the six match §4.3 exactly (D1..D5 tuples
  verbatim; D4's designed gap confirmed: P_B = 2, P_R² = 4).
- **P-D′ ADJUDICATED:** 15 reader-sign census classes (exp-015
  table_key) over the grid; 8 single-signature (constant tropical
  data); 7 split — every split classified as ONLY the two
  registered mechanisms; **0 unpredicted**:
  - CI (100 members, one class): 2 signatures — the ν=1 wall
    (P_B/P_R² 3 vs 4).
  - CIIa (12+16): ν=1 wall (P_B 2 vs 3, P_R² 3 vs 4).
  - CIIb (56 members): 3 signatures — regular (2,2,·,4), ν=0
    reader-sign (Q_B 1), ν=1 cancellation (P_B 1, P_R² 3): the
    E-017-e witness pair (1,3,0)/(1,3,−1/2) shares this class
    with Q_B = 1 vs 2 — the reader-sign wall is CONFIRMED
    tropical-visible, QDADD-invisible. CIIb edges (9+3): ν=1 wall.
  - CIII (40+12): ν=1 wall (P_R² 3 vs 4; P_B constant 2).
  - Constant: CIm (75, one class), CIo (25), CIIIo (10+3), CIIIp
    (30+9).
- **P-E PASS (conjecture refined):** regions(f) ≤ refinement ≤
  FD-paths in all 414 nets; refinement < FD STRICTLY everywhere
  (414/414); f < refinement in CI/CIo/CIm/CIIa, equality in
  CIIb/CIII/CIIIo/CIIIp. The refined operational law (this
  universe): f < refinement iff adjacent (P,Q)-cells with equal
  f-forms exist — the z₁/z₂ dupe cancellation always makes
  f = σ(x₂), but it only merges refinement cells where the
  refinement separates a pair that f reunites (statement is
  universe-limited; full data in results.json).
- **P-F PASS:** every net, every parent: pruned Newton polygons
  are points or segments — ≤ 2 surviving monomials everywhere, no
  triangle, no non-parallelogram quad (the parallelogram case
  never even occurs). In this universe P is tropically
  max-of-≤-2-monomials per parent: only the trivial factorization;
  the row basis is minimal.
- Certified boxes: M = 2..23 across the 414 nets (results.json;
  the six: M ∈ {2, 4, 5, 9}); exact rational arithmetic
  regardless of M.
