# exp-012 analysis — 2026-11-16

Run: `python3 run_exp012.py`, 4.8 s wall (M1, CPU-only), exact
Fraction arithmetic. Full data: `results/results.json` (the complete
187-point phase-diagram table).

## Outcome vs pre-registration

| Prediction | Outcome |
|---|---|
| P-1 map correctness (187 points, all cells + 4 wall types + axis + origin) | **187/187 — pass, zero misses** |
| P-2 within-class correspondence (30 pairs/class, index-wise FD sets + dims + terminals) | **120 pairs, 0 bad** |
| P-3 signature determines class | **true** (5 classes, 5 distinct signatures, no collisions) |
| P-4 f = σ(x₂) on the whole plane | **187/187** (one fiber) |
| P-5 fingerprint = {0-map, x₂-map} everywhere | **187/187** (T-FP uniform) |
| P-6 naive sizes (report only) | NOT class functions: C_III {4,9}, C_IIa {4,9}, C_IIb {2,4}, C_I {9}, C_0 {4} — junk depends on parameter position even within a class |
| P-7 named specimens (11, incl. all previously untested regions) | **all pass** |

Class membership on the grid: C_I 94, C_III 46, C_IIa 21, C_IIb 25,
C_0 1. Every pre-registered region behaves exactly as derived,
including the pre-run-erratum w = 0 axis (N(0,1) ∈ C_IIa with 4 FD
paths via the m₁ = δ − x₂ cut).

## What is now established

1. **The first complete QDADD phase diagram (Theorem 1, M005).** For
   the 2-parameter family N(w, δ) — which computes σ(x₂) on the
   ENTIRE plane — the QDADD class is the constructible function:
   - **C_I** (4 states, 13 FD paths, grading 2,2,1,8) on the open
     cone |δ| < 2|w| — extending symmetrically into δ < 0;
   - **C_IIa** (2, 4, grading 2,2) on {δ > 2|w|, δ < 2+2|w|}, the
     wall δ = 2|w|, AND the axis segment w = 0, 0 < δ < 2;
   - **C_IIb** (2, 3, grading 1,2) on {δ ≥ 2+2|w|} (corner-touch
     wall included) and the axis w = 0, δ ≥ 2;
   - **C_III** (2, 9, grading 1,8) on {δ ≤ −2|w|} and the axis
     w = 0, δ < 0 — the whole silent half-plane beyond the cone;
   - **C_0** (4, 18, grading 1,8,1,8) at the origin alone
     (u₁ ≡ 0: a double-cover of B by both s₁ sides).
   The fiber of σ(x₂) realizes **exactly 5 QDADD classes** (up from
   exp-009's "≥ 3"). Actual class boundaries: |δ| = 2|w| (C_I↔C_IIa
   above, C_I↔C_III below) and δ = 2+2|w| (C_IIa↔C_IIb); the corner
   wall and the δ=2|w| wall lie INSIDE their adjacent classes.
2. **The asymmetry is the computation made visible.** At s₁ = 0 the
   masked rows forget (w, δ) (m₁ = (0, −s₂)x); at s₁ = 1 they carry
   both. Hence NO corner wall exists on the silent side — the level-2
   layer probes u₁ only when u₁ fires. The δ-asymmetry of the diagram
   is a picture of the feedforward read direction.
3. **Correspondence within a class crosses mechanisms.** N(0,1) ≅
   N(2,5) index-wise (P-2, exact): the degenerate vertical-line cut
   and the full corner triangle give the SAME FD structure. The
   class sees only the feasibility grades, never the geometry — the
   exp-009 lesson ("joint-level, not unit-level"), now in its
   sharpest form: grade-profile equality IS the correspondence
   condition within the family (M005 Prop 2, general depth-2
   statement, near-definitional but localization-sharp).
4. **Function-level data does NOT determine the deep QDADD class —
   quantitatively.** One function (σ(x₂)), one fingerprint (T-FP
   uniform), exactly 5 classes. The class is a parameter-level
   constructible observable with computable algebraic walls; the
   fingerprint is the function-level observable. This is the
   two-level semantics of the DADD made quantitative on a complete
   instance: the frontier question "what function-level data
   determines a minimal canonical QDADD at depth?" has answer
   **none** within a fiber — canonicality at depth must be sought in
   parameter-level invariants (the class map), not function-level
   ones.
5. **The QDADD quotient is what makes the diagram well-defined.**
   Naive terminal sizes vary INSIDE classes (junk tracks parameter
   position: C_III has both 4 and 9); the FD-quotiented class is
   locally constant with exactly the derived walls. Fourth
   structural confirmation of the quotient design (after
   exp-004/005/006/009's junk findings).

## Honest notes

- The hand derivation is a complete case analysis (vertex method
  over each pattern's parent polygon), so Theorem 1 is PROVED; the
  run verifies the implementation and samples every regime — it
  does not prove the continuum statement by itself.
- The pre-run erratum in the README (my first w = 0 sketch missed
  the surviving s₁δ bias in m₁) was corrected BEFORE the run; the
  corrected map passed 187/187 untouched. No post-run corrections
  were needed — the first fully-clean pre-registration since
  exp-007 (recorded honestly against the programme's exp-009/010/011
  miss history).
- Permutation-matchings are not exercised by this family (the dupe
  rows fix π₂ up to the harmless 1↔2 swap); Prop 2's general form
  allows them, but this experiment provides no evidence for that
  generality — flagged for a future probe.
- Scope: the map is for THIS family; the constructibility principle
  (Remark 3, M005) is stated as a principle with this as its first
  complete instance, not as a proved general theorem for all
  architectures.
