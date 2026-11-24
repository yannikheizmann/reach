# F-B-1 PRE-REGISTRATION — the Wall–Corner-Locus Equality Law (d=2)

Written BEFORE any machine run. Design: scout-FB-report §4
(frozen at knowledge/frontiers/FB/scout-FB-report-2026-11-19.md);
predictions below quote it and refine it only where the design
delegated execution-level pinning (its §4 "pre-declare the type
key" instruction — done here).

**Provenance note (honesty):** the background executor launches of
2026-11-19 ~21:48+ all died in the subagent outage (≤1 PROGRESS
line each). Execution is therefore FIRST-HAND. The designer ≠
executor separation is preserved: the design + its predicted
outcome are the SCOUT's, frozen above, and were written before this
execution began. Machinery is imported VERBATIM (exp-017 tropics.py
+ exp-013 run_exp013.py); nothing in the repo is modified.

## Definitions (pinned)

**Universe:** the exp-013 408-net grid (w ∈ {1,−1,2} × δ ∈ 17
values × ν ∈ 8 values; e13.WS/DS/NUS verbatim). The exp-016 six are
DEFERRED (the scout marked them optional; the law is about the
grid).

**Tropical type key KEY(net)** (purely combinatorial; no
continuous data — exact forms are used internally but only the
label structure is recorded):
- Per parent s that is full-dim on the CERTIFIED BIG BOX
  (pruned_hull's own convention; this INCLUDES parents that are
  not small-box-full-dim, e.g. CIII's (1,0)/(1,1)):
  - the monomial LABELS are the subset-sum bit-tuples T over the
    side's live rows (P: J⁺, Q: J⁻; exp-017 §2's expansion);
  - the form CLASS PARTITION of labels by equal exact form;
  - the SURVIVING CLASSES under pruned_hull (upper-hull pruning on
    the parent ∩ certified box; exp-017's pruned_hull VERBATIM);
  - the small-box piece counts cells_P(s), cells_Q(s) when the
    parent is small-box-full-dim (marker (−1,−1) otherwise — the
    marker flips only at the strength walls δ=±2|w|, which are
    registered walls).
- Small-box glued counts (P_B, Q_B, ref_B, f_B).
- Big-box (= global) glued counts (P_R², Q_R², ref_R², f_R²).

**W_trop (the tropical jump locus, intrinsic):** a grid point
p = (w,δ,ν) is a JUMP POINT iff for ε = 1/256, at least one of the
six axis perturbations p ± ε·e_i (i ∈ {w,δ,ν}) yields
KEY ≠ KEY(p). (Soundness: a key difference under ANY arbitrarily
small perturbation proves local non-constancy; the three axes
detect any codim-1 algebraic jump stratum through p, since its
normal cannot be ⊥ to all of e_w, e_δ, e_ν. No false positives
are possible; false negatives would require a jump stratum
tangent to all three axes — impossible for codim 1.)

**W_FA (the machinery-registered wall set at d=2, for this
family):** grid points on any of the registered strata
- δ = +2|w| and δ = −2|w| (strength/edge walls),
- δ = 2ν + 2|w| (corner/tilted wall),
- ν = 0 (reader-sign / zero-form bloom),
- ν = 1 (exp-017's registered kink-cancellation stratum).

## Predictions (falsifiable; the scout's central hypothesis + refinements)

- **P1 (THE LAW):** W_trop = W_FA EXACTLY, as sets of grid points.
  Falsifier A (a W_FA point with NO key jump → a wall that is
  representation-level only, separating the two theories) and
  falsifier B (a non-W_FA point with a key jump → a tropical jump
  stratum the machinery's wall inventory missed, a new wall
  species) are both predicted to have count ZERO.
- **P2 (mechanism attribution):** edge/tilted walls detected via
  P-side structure (piece counts and/or surviving label classes);
  ν = 1 via glue-merges (P_B and/or P_R² drops); ν = 0 via Q-side
  data AND/OR label-class structure — including the CIII-side
  ν=0 points where every glued count agrees between CIII and
  CIIIo and the jump lives ONLY in the (0,1)-parent label-class
  partition (z₁|s degenerates to a zero form iff ν=0).
- **P3 (shadowed global corners):** NO jumps at
  δ = −(2ν+2|w|) — in-grid points (±1,−3,1/2), (±1,−4,1),
  (±1,−5,3/2), (2,−5,1/2), (2,−7,3/2) — the z₁-masked-form
  corner loci that exp-022's law SHADOWS (their parents are
  small-box-infeasible). A jump there = falsifier B in its
  global-structure form (tropical sees beyond-box strata the
  box-machinery does not register). Predicted: all five calm.
- **P4 (w-mirror):** KEY(w,δ,ν) = KEY(−w,−δ,ν) for all 136
  in-grid mirror pairs (the x₁ → −x₁ mirror; exp-013's registered
  w-mirror identity, now at type-key granularity).

Any prediction failure is recorded honestly; FAIL is as valuable
as PASS. Output: fb1-run-output.txt + fb1-results.json (scratch;
frozen into an experiment unit only at registration).

---

# E-FB1 CORRECTION LAYER (dated 2026-11-19, after run 1, BEFORE run 2)

Run 1 (fb1-run-output.txt, preserved verbatim) refuted P1/P4 as
pre-stated. Three corrections, all evidenced by run-1 data; none
silently applied:

- **E-FB1-a (key over-detection — MY execution error):** the key
  included the FULL monomial label-class partition (partP/partQ),
  finer than the scout's spec ("the PRUNED P and Q": hull-vertex
  structure). All 42 run-1 falsifier-B points are ν = −1, jumping
  ONLY via parent(0,1).partP: at ν=−1, z₁|₍₀,₁₎ = −νx₂ = x₂ =
  z₃|₍₀,₁₎ — a RAW-expansion coincidence stratum on which the
  canonical pruned form is constant (hull-vertex labels constant;
  verified in the recorded diffs: no surv/count part ever differs
  at those points). KEY 2 = key minus partP/partQ (surviving
  upper-hull label classes + per-parent small-box counts + glued
  counts on both boxes). The raw-partition data is kept as
  SUPPLEMENTARY reporting (it is a genuine three-way separation
  datum: raw expansion ⊋ canonical pruned form = machinery walls).
- **E-FB1-b (W_FA shadowing — my over-inclusion):** the 4 run-1
  falsifier-A points are tilted loci δ=2ν+2|w| with ν<0, where the
  touched box corner has u₁<0 — outside the (1,1)-parent: SHADOWED
  per exp-022's registered refinement, and consistent with the
  machinery (CIm is census-uniform; no QDADD split). W_FA 2 =
  {ν=0} ∪ {ν=1} ∪ {δ=±2|w|} ∪ {δ=2ν+2|w|, ν>0}.
- **E-FB1-c (P4 mirror transform — my prediction error):** run 1
  tested (−w,−δ,ν), which negates u₁'s form (80/136 mismatches).
  The input-reflection mirror is (−w, +δ, ν): u₁' = −wx₁+δ
  satisfies u₁'(−x₁) = u₁(x₁); class-preserving ✓.

## Predictions for run 2 (key 2 / W_FA 2; falsifiable)

- **P1′ (the law, refined):** W_trop(KEY 2) = W_FA 2 exactly
  (predicted 147 = 147; falsifiers A and B both zero).
- **P2′:** mechanism attribution as P2 (edges/tilted via P-side
  counts/hull labels; ν=1 via glue-merges; ν=0 via Q-side and/or
  label classes incl. the CIII-side (0,1)-parent class merge).
- **P3′:** all shadowed loci calm under KEY 2 (the 4 ex-A tilted
  points; the shadowed corners δ=−(2ν+2|w|) not otherwise walled).
- **P4′:** KEY 2(w,δ,ν) = KEY 2(−w,δ,ν) for all 136 mirror pairs.
- **P5′ (new, discovered by run 1):** the raw-expansion partition
  has exactly ONE extra coincidence stratum in this universe:
  ν = −1 (mechanism z₁|₍₀,₁₎ ≡ z₃|₍₀,₁₎ iff ν=−1); predicted: all
  51 ν=−1 grid points show raw-diff ≠ ∅ and KEY 2-diff = ∅ except
  the 6 that are also edge walls (δ=±2|w|).
