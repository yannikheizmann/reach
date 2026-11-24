# exp-026 — F-B-1: the Wall–Corner-Locus Equality Law (d=2)

Status: **PROBE COMPLETE (two runs) + REGISTRATION FROZEN.**
Finding **112-CANDIDATE** (the refined equality law below) pending a
genuine second hand at birth (**λ63** — blocked on the 2026-11-19
subagent-environment outage; see §Provenance). Nothing here is
presented as verified beyond what the transcripts show.

## Motivation (frontier F-B, post-scout)

The scout report (knowledge/frontiers/FB/
scout-FB-report-2026-11-19.md §4) designed the first atomic probe of
F-B: test whether the jump locus of the CANONICAL TROPICAL TYPE of a
ReLU net equals the machinery's registered wall locus. A positive
answer makes F-A's walls a tropical-semantic layer (interpretability),
a degeneracy detector for F-D's diagram compilation, and the gluing
skeleton for F-E's sheaf — the first confirmed bridge between the
incumbent machinery and the tropical representation frontier.

## Provenance (honesty record)

- The probe was DESIGNED by an independent scout (design frozen in
  its report before execution). All five background-executor
  launches of 2026-11-19 ~21:48+ died in the subagent outage (≤1
  PROGRESS line each; four strands affected), so execution was
  FIRST-HAND. The designer ≠ executor separation is preserved by the
  frozen scout design + the pre-registration-first protocol
  (PREREGISTRATION.md written before any computation, predictions
  quoted from the scout).
- Machinery imported VERBATIM: exp-017 tropics.py (masked forms,
  tropical box, certified box, pruned_hull), exp-013
  run_exp013.py (the 408-net grid, net_wnu, cell_of). Exact
  Fractions throughout; no randomness; CPU only. Nothing in any
  frozen experiment was modified.
- Run 1 refuted the law as naively pre-stated (its output is
  preserved verbatim); the dated correction layer E-FB1-a/b/c
  (inside PREREGISTRATION.md) was written BEFORE run 2. Run 2 is the
  adjudication run.

## Findings (machine-verified; exact Fractions; ε = 1/256)

Universe: the exp-013 408-net grid (w ∈ {1,−1,2} × δ ∈ 17 values ×
ν ∈ 8 values). KEY 2 (the canonical pruned tropical type): per
big-box-full-dim parent, the surviving upper-hull subset-sum LABEL
CLASSES for P and Q + small-box piece counts; plus glued counts
(P_B, Q_B, ref_B, f_B) on the box and (P_R², Q_R², ref_R², f_R²) on
the certified box. W_trop := grid points where KEY 2 is not locally
constant under the six axis perturbations ±ε·e_i. W_FA 2 := grid
points on {ν=0} ∪ {ν=1} ∪ {δ=±2|w|} ∪ {δ=2ν+2|w|, ν>0}.

- **F-26.1 (P1′ — THE LAW, CONFIRMED):** W_trop = W_FA 2 EXACTLY:
  144 = 144 grid points; falsifier A (wall, no jump) = 0; falsifier
  B (jump, no wall) = 0. The canonical pruned tropical type of a net
  jumps exactly on the machinery's registered wall locus — reader-
  sign, kink-cancellation, strength edges, and UNSHADOWED corner
  walls — and nowhere else in this universe.
- **F-26.2 (P2′ — mechanisms):** kink-cancellation (ν=1) is detected
  purely by glue-merges (P_B and/or P_R² drop; e.g. (1,0,1) jumps
  via counts only); reader-sign on the CIII side is detected purely
  by surviving-label-class structure at parent (0,1) — where EVERY
  glued count table of exp-017 is constant between CIII and CIIIo
  (the class merge z₁|₍₀,₁₎ degenerating to a zero form iff ν=0);
  edges and corner walls via per-parent counts + P_B. Component
  frequencies over the 144 jump points: parent(1,1) 147,
  small-glob 124, parent(0,1) 114, big-glob 88, parents (1,0)/(0,0)
  24 each.
- **F-26.3 (P3′ — shadowing calm):** every SHADOWED wall-form locus
  (the ν<0 tilted loci δ=2ν+2|w|, where the touched box corner lies
  outside the (1,1)-parent; and the shadowed corners
  δ=−(2ν+2|w|)) is CALM under KEY 2 — except points that also carry
  a true wall tag (e.g. (1,−4,1) is also kink-cancel). Tropical
  visibility tracks exactly exp-022's registered UNSHADOWED
  degeneracies.
- **F-26.4 (P4′ — mirror invariance):** KEY 2(w,δ,ν) =
  KEY 2(−w,δ,ν) for all 136 in-grid input-reflection mirror pairs
  (0 mismatches).
- **F-26.5 (P5′ — the three-way separation):** the RAW tropical
  expansion (before pruning) has exactly ONE additional coincidence
  stratum in this universe: **ν=−1**, where
  z₁|₍₀,₁₎ = −νx₂ = x₂ = z₃|₍₀,₁₎. All 45 = 51−6 ν=−1 grid points
  show a raw-partition diff with ZERO KEY-2 diff (the 6 exceptions
  are edge walls, which jump anyway); no other raw-only strata
  exist. Hence: raw expansion ⊋ canonical pruned form = machinery
  wall locus. This delimits the scout's "pruned" specification as
  exactly the right canonicalization — the canonical form, not the
  raw expansion, is the representation whose degeneracy locus is
  the wall inventory.

## Correction log (dated; never silently applied)

- **E-FB1-a:** run 1's key included the full raw monomial partition
  (beyond the spec's "pruned"); produced 42 false falsifier-B hits,
  all ν=−1, all partP-only → led to F-26.5. Key corrected to KEY 2.
- **E-FB1-b:** run 1's W_FA included the ν<0 tilted loci — shadowed
  per exp-022's registered refinement (machinery agrees: CIm is
  census-uniform); produced 4 false falsifier-A hits → corrected.
- **E-FB1-c:** run 1's mirror prediction used (−w,−δ,ν) (negates
  u₁'s form; 80/136 mismatches) — the input-reflection mirror is
  (−w,+δ,ν). My prediction error, caught by the run.

## Scope and honest limits

- A universe-scoped CENSUS LAW (408 nets, d=2, box [-2,2]², closed
  convention), not a theorem. The general statement — for the
  designed family over ℚ³, walls = pruned-type jumps with the
  shadowing refinement — is the registration-grade next step (a
  proof from the masked-form box-max law + hull mechanics now looks
  tractable BECAUSE the census has no counterexamples).
- The ε-perturbation test is sound for codim-1 jump strata through
  grid points (an axis cannot be tangent to all of them); it does
  not certify the absence of strata BETWEEN grid points.
- The exp-016 six nets were deferred (optional per the design).
- Run 1's three refutations are themselves data: they delimit the
  canonicalization (F-26.5) and confirm the shadowing refinement
  tropically (F-26.3).

## Files

- PREREGISTRATION.md — pre-registration + the E-FB1 dated
  correction layer + the run-2 predictions (all written before the
  runs they govern).
- run_fb1.py / fb1-run-output.txt / fb1-results.json — run 1
  (verbatim; the refutations).
- run_fb1b.py / fb1b-run-output.txt / fb1b-results.json — run 2
  (verbatim; the adjudication run; per-point strata/jump/mech data).

## Next

1. **λ63** — second hand at birth for finding 112-candidate
   (pending subagent-environment recovery).
2. The general-statement proof attempt (F-B's operational
   skeleton): walls ⟺ pruned-type jumps for the designed family
   over ℚ³, from the masked-form box-max law + hull mechanics.
3. Interchange: feed F-26.1 to F-D (tropical type key as the
   degeneracy detector for wall-DAG compilation) and F-E (the
   equality as the candidate gluing-uniqueness skeleton).
