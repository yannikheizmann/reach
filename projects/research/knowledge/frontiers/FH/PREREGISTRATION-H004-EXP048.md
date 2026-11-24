# PREREGISTRATION — H004 / exp-048: the certified dist_K decay census

**Status: FROZEN at registration (2026-11-21, AT the exp-038b landing
per the recorded sequencing decision — the only remaining gate, the
FC-P4 dependency, is satisfied by the complete registered executor
experiments/exp-047-fcp4-k4-census/run_exp047.py, NOT LAUNCHED).**
H004's P1 leg IS FC-P4's degree-≤K cell-wise extension (no new
experiment; its gate = FC-P4's registered rand13 known-good/bad
cross-validation PASSING). This prereg registers H004's P2 leg as
exp-048. Executor: TO BE WRITTEN only after FC-P4 lands (it imports
FC-P4's VALIDATED cell-wise degree-≤K layer — designing against
unvalidated machinery is forbidden by the sequencing decision); the
executor will be registered NOT LAUNCHED and appended to the frozen
queue tail. Results PROVISIONAL until a λ-numbered second hand
(rule 13).

## §1 The object

dist_K(f) := the certified L∞ residual of the best K-term
hinge-product surrogate: fit ĝ ∈ span(atoms, degree ≤ K) by exact
least squares over designed exact-rational samples, then CERTIFY
sup|f − ĝ| over the certified box per cell (f − ĝ is PWL; its
per-cell sup is attained at vertices of the common refinement —
the cell-wise coefficient comparison, NO sampling shortcut in the
certificate). The QUESTION (H004-P2, registered both-ways
falsifiable): does dist_K decay geometrically in K across the
cohort, or stall?

- **Geometric decay ⇒** the degeneracy pocket is FAT in L∞ though
  empty in exact span: exactness is rare, near-exactness is cheap —
  the boundary theory's quantitative companion.
- **Stall ⇒** the F-C certificates have quantitative bite: cohort
  functions are FAR from low-grade spans — an honest
  approximation-theoretic separation strengthening F-C.

## §2 Registered procedure (per net, the 28 exp-038 cohort)

- **Atom family**: the net's rung-2 form set (deduped library ∪
  dual lines, the exp-038 landed sets), hinge-product atoms to
  degree ≤ K exactly as FC-P4 builds them (SIGNED degree-≤4
  restriction per the sign-drop finding).
- **Fit protocol**: exact least squares over the per-cell sample
  design — every cell of the net's certified arrangement
  contributes its 4 vertices + the centroid (exact rationals);
  the solve is exact (rref on the normal equations). Float-first +
  exact-refine is permitted ONLY with the exact refine reported
  (cost honesty); the registered computation is the exact solve.
- **Certification**: per-cell degree-≤K coefficient comparison of
  f − ĝ over the common refinement (the FC-P4 layer); sup taken
  at cell vertices; the certified residual is the max over cells.
- **K sweep**: K = 1, 2, 3, 4 per net.
- **P1 gate (binding, before any P2 run)**: FC-P4's rand13
  cross-validation PASS (the executor's registered precondition —
  zero new infrastructure for the certifier).

## §3 Registered predictions (both ways; bars pre-committed)

- **DECAY branch confirmed if**: median-cohort dist_4 ≤ dist_1/4
  AND ≥ 19/28 nets individually satisfy dist_4 ≤ dist_1/2.
- **STALL branch confirmed if**: ≥ 15/28 nets have
  dist_4 > dist_1/2.
- **Mixed**: any other outcome — recorded as mixed with the
  per-net table; NO post-hoc refinement without a fresh-cohort
  preregistration (§27 rule 8).
- P3 (storage trade) and P4 (trained-scale) remain CLOSED until a
  branch lands (H004's own gating).

## §4 Gates (pre-committed)

- **K1 (feasibility)**: any net whose K = 4 exact fit + certify
  exceeds 60 min single-CPU at nice 20 is recorded
  FIT-INFEASIBLE-AT-K4 — the curve is reported to the highest
  feasible K; K1 fires only if ≥ 5 nets are infeasible at K = 2.
- **K2 (certification)**: every reported residual must be
  cell-wise CERTIFIED (vertex-exact); any sampling-based residual
  in the results layer is a K2 breach. The P1 gate failing
  (FC-P4 rand13 cross-validation) blocks everything.

## §5 Cost honesty (registered)

The K = 4 fits are dense exact solves on the rung-2 atom families
(395–3875 form-set atoms; degree-4 hinge products grow this
further — the FC-P4 atom counts are the reference). Fit cost and
certification cost are reported SEPARATELY per net and per K. The
cohort × K = 112 (fit, certify) pairs run serially, single CPU,
nice 20, one-at-a-time per the user CPU policy.

## §6 Scope and novelty boundary (from H004's verified anchors)

Klusowski–Barron own the SINGLE-ridge-function m-term L∞ rates
(v_{f,s} spectral conditions); F-C's atoms are hinge PRODUCTS — a
different dictionary; this experiment measures the ACTUAL certified
per-cohort dist_K curve (an instrument, not a rate theorem). PWA
abstractions with bounded error own the verification-surrogate
paradigm; the niche here is the exact-arithmetic no-relaxation-gap
cell-wise certifier as a REPRESENTATION-quality instrument.
Prior-art anchors verified first-hand 2026-11-20 (H004 file); no
novelty claim beyond the cohort-exact instrument.

## §7 Two-hands

Second hand: a NEW λ-number (assigned at launch from the free
sequence, NOT any staged designation), re-deriving the
certification exactness (vertex-sup argument), re-running the P1
gate independently, spot-recomputing ≥ 3 nets' dist_K at two K
values, and adversarially examining the branch adjudication against
the pre-committed bars.

---

**[DATED CORRECTION LAYER 2026-11-21 (λ82, UNIT ONE-HUNDRED-TWO —
ACCEPT; report audits/critique-l82-h004-exp048-prereg.md; both
terminal flaws re-verified FIRST-HAND by the adjudicator by
RE-RUNNING the probe on rand02: K2 245 atoms rref INCONSISTENT —
no fit exists on the frozen machinery; K3 1565 atoms CONSISTENT
interpolating fit — registered vertex-certificate residual 0 vs
true interior residual 8801096868172925629265581585004490211415236304057403145403420203771/2842934763890826953678472465202331844600814738378905825008813795040
≈ 3.0958 at (−2, 3/2); probe audits/scratch-l82/
l82_vertex_cert_vacuity_probe.py). SUPERSEDES: §2 (fit +
certification protocol), the §3 bar attachment, §4 K1/K2 wording,
§5 counts/cost. Nothing in the frozen text above is retro-edited.
The executor remains deferred until FC-P4 lands (unchanged).]**

1. **CERTIFICATION (supersedes §2's certificate):** per-cell
   certified INTERVAL [L, U], exact rationals, no sampling, no
   algebraic numbers. Per cell: p = f − ĝ as a MONOS4 polynomial
   (f's affine restriction by the directional read-off, minus the
   signed restricted atom sum — exp-047's VALIDATED layer,
   verbatim). **L** = max |p| over the cell's exact vertices ∪ edge
   midpoints ∪ centroid (any exact evaluation is a rigorous lower
   bound on the sup). **U** = max multivariate Bernstein
   coefficient of p over a fan triangulation of the cell (degree-4
   Bernstein on a triangle: 15 exact coefficients; one adaptive
   subdivision level if the gap must tighten). U is a coefficient
   method, never a sampling shortcut.
2. **ADJUDICATION DIRECTION (supersedes the §3 attachment):**
   DECAY adjudicated on **U** (an upper bound supports the
   fat-pocket direction); STALL adjudicated on **L**. The banked
   exp-037 dual certificates (replayed by exp-047's k3_replay_cert
   arm) provide the certified FULL-SPAN lower bound
   dist_K ≥ 1/‖μ‖_TV for K ≤ 3 at near-zero cost — the primary
   STALL instrument for K ≤ 3; at K = 4 only the interval L exists
   (no K≤4 certificate is banked — stated honestly). Bars
   otherwise as registered (median, ≥19/28, ≥15/28, mixed
   otherwise). Any net without a certified K-interval forces the
   MIXED branch (closes the dropped-net denominator gap).
3. **FIT REPAIR (supersedes §2's fit):** the fit sample set is
   DECOUPLED from the certification points — fit on the exp-037
   grid ladder points (registered ladder levels), never on the
   certification points. The atom family per (net, K) is the
   PRE-COMMITTED SUBSET S_K = all degree-≤2 atoms ∪ {the 64
   degree-K atoms with largest |Σ_grid atom·f|, ties by canonical
   atom index}; the 64-selection may use float arithmetic
   (selection is not a certificate; the rule is deterministic and
   registered float-based). Fit = exact least squares over S_K on
   the fit grid (normal-equations rref, the registered
   computation; float-first + exact-refine permitted only as a
   reported acceleration — the exact refine is mandatory in any
   reported result; singular systems take the deterministic rref
   pivot solution). Subset fits are OVERDETERMINED at every K
   (|S_K| ≤ 2n²+3+64 vs the ladder grids).
4. **GATES (supersedes §4 wording):** K2 — every reported residual
   must be a certified interval (exact arithmetic); any
   sampling-based residual in the results layer is a breach. K1 —
   fires iff ≥ 5 nets are FIT-INFEASIBLE (exact solve exceeding the
   per-(net,K) budget) at K = 2. P1 gate: blocking as registered,
   PLUS P2 adds its own precondition smoke — a known-NONZERO case
   (a constructed ĝ with a known gap, certified by the [L,U] layer
   to straddle the known value) — because FC-P4's rand13
   cross-validation exercises only the zero-residual identity case
   and cannot validate what P2 imports (λ82 catch).
5. **COST/COUNTS (supersedes §5):** full K = 4 atom counts are
   **4523–6845** per net (not the §5 statement); the registered
   computation is the subset fit (|S_K| ≈ 309–446) on the fit grid
   + Bernstein certification (15 coefficients per cell-triangle);
   per-(net,K) budget 30 min single-CPU at nice 20; the 112 serial
   (fit, certify) pairs run one at a time per the user CPU policy.
   The original "rref on the normal equations over the FULL K=4
   span" was cost-infeasible by orders of magnitude (λ82 check 5) —
   dead, not attempted.
6. **SCOPE (unchanged):** instrument-not-theorem framing stands;
   the Klusowski–Barron boundary VERIFIED (λ82 check 6). The §1
   STALL interpretation sentence is restored to soundness via
   item 2 (certified lower bounds license "far from low-grade
   spans"; the bare LS-residual reading never did).
