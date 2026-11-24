# exp-019 analysis — the d = 3 extension probe

Written after run-1 (probe ALL_PASS 393 checks; run ALL 14
registered-prediction verdicts (P-A3 splits into i–v) PASS, 79
checks, 0 fails, 21.0 s; exact Fractions, CPU Apple
M1, single thread, no randomness). Everything below refers to the
frozen registration in README.md (corrections E-019-pre-1/2,
E-019-a/b logged there; run-1 probe FAIL preserved in
probe-output-run1.txt).

**Audit-driven precision (2026-11-18, exp-019 critic audit — applied
per the E18 F-5 precedent; conclusions, tables, verdicts
unchanged):** (i) the §2 final step now cites the accessibility
lemma instead of bare "by convexity" (E19: convexity alone gives
only w_t ∈ R̄ — e.g. {x > 0} ∪ {0} is convex, yet the segment from
the isolated point leaves the set); (ii) §3 now defines the
witness cell with STRICT sides and cites an interior point —
(100, 0, 100) is the closest point of the CLOSED cell (the 1-face
foot), not a point of the open cell; the run's mechanical checks
used the correct semantics throughout (dim3d = 3 ⟺ interior
nonempty; empty ⟺ the closure misses the box, a fortiori the open
cell); (iii) two prose count errors fixed (14 verdicts, not 15;
28 hand nets, not 26 — machine truth: Σ n_nets = 28 over the 15
groups); (iv) E-019-b (the probe-side empty-form comparison bug,
caught in the same probe run-1) added to the §5 erratum list.

## 1. What was verified (evidence map)

| prediction | evidence |
|---|---|
| P-A1 hand keys/widths (15 groups, 105 cross-pairs) | run-output [hand]; results.json hand.groups; probe 393-check block |
| P-A2 canonical realization + key-mirror + N9 identity | same; all 28 hand nets grid-equal to canonical nets; canonical-of-E3-key == N9 exactly |
| P-A3 pool (i)–(v) | run-output [pool]: 3240/3240 canonical grid-equal + mirrored; minimized ≡ canonical for all (g = 0 forced — see §3); #key-classes 3161 == #sig-classes 3161; 820/820 within-key pairs grid-equal (complete, cap 2000 unused); width-0 class exactly the 40 predicted same-primitive opposite-weight pairs, all ≡ 0 |
| P-A4 Theorem-2 widths | hand groups: realized minimized widths == hand table (1,1,2,1,1,3,0,0,1,1,1,2,2,1,2); pool width_counts {0:40, 1:160, 2:3040}, all == #functional (residual-zero) |
| P-A5 collision pair | keys differ; f₁ ≡ f₂ on 125/125 grid points; f₁(−½,0,0) = 0 ≠ ½ = f₂(−½,0,0) |
| P-B1 dim3d (10 instances) | incl. the zero-normal trivial constraint (dim 3) and infeasible constant (None) — the d=2 latent edge case handled correctly by construction |
| P-B2 G1 (genuinely 3D) | per-parent table, glued (P_B, Q_B, ref_B, f_B) = (4,3,5,4), M = 2, global == box readouts — all exactly as hand-derived |
| P-B3 witness | M2 = 100/99, M0 = 100, M = 10198/99; C̄′ ∩ [−298/99, 298/99]³ = ∅ (2D-style certificate FAILS); the open cell C′ meets [−M, M]³ (run check: dim3d = 3 ⟺ interior nonempty); the x₃ ≥ 100 forcing on C̄′ verified mechanically (C̄′ ∧ {x₃ ≤ 99} infeasible) |
| P-B4 six ν-reps embedded | all readouts == registered d=2 values (per-parent, glued, M, P_R³ == P_R², and Q_R³/ref_R³/f_R³ == the frozen pre-run addendum) |
| P-B5 six D-nets embedded | all == registered (incl. D5's constant masked form z₂ ≡ 1: forced bit + bias-in-term convention intact at d=3; D1p M = 2; D4's missing (0,0)/(0,1) parents) |

## 2. Theorem (3D certified box) — full proof

**Setting.** Π a finite set of planes H = {x : a·x = c} ⊂ R³, a ≠ 0.
M2 = max over H ∈ Π and j with a_j ≠ 0 of |c/a_j| (axis intercepts);
M0 = max ‖p‖_∞ over (i) all p solving three plane equations with
independent normals (exact; singular systems skipped) and (ii) all
line-feet: for pairs with a_i × a_j ≠ 0, the unique p solving
a_i·p = c_i, a_j·p = c_j, (a_i×a_j)·p = 0 (the closest point of the
line H_i ∩ H_j to the origin — it lies on the line and is orthogonal
to its direction); M = 2 + M0 + M2.

**Claim.** Every nonempty open cell R of the arrangement R³ \ ∪Π
meets the box [−M, M]³.

*Proof.* R is a sign region {x : s_H(a_H·x − c_H) > 0 ∀H} for some
sign vector s (cells of a plane arrangement are exactly the nonempty
such regions): open and convex. Let P̄ = R̄ (closed, nonempty,
convex).

**(a) Face facts.** P̄ is the polyhedron with "≥ 0" in place of "> 0".
Its proper faces lie in ∪Π. Faces partition P̄ and every point of P̄
lies in the relative interior of exactly one face (standard polyhedron
theory). Three structural facts:

*F2 (2-faces).* A 2-dim face F satisfies aff(F) = H_i for exactly one
plane. Take q ∈ relint(F) and a 2-dim ball N ∋ q in aff(F) with
N ⊆ F. Every point of N lies on ≥ 1 plane; if no plane contained N,
then N = ∪_H (N ∩ H) would be a finite union of sets of dim ≤ 1
(each N ∩ H is a line/point slice), which cannot cover a 2-dim
convex set (Lebesgue/Baire). So N ⊆ H_i for some i, whence
aff(F) = H_i. Two distinct planes would force dim F ≤ 1.

*F1 (1-faces).* Let F be 1-dim, q ∈ relint(F), N a segment in F
through q. First, ≥ 2 planes are tight at q: if only H_i were tight,
all other planes would stay strict in a neighborhood of q, making
B_ε(q) ∩ H_i ⊆ ∂P̄ a 2-dim boundary patch around q — so q's minimal
face would be ≥ 2-dim, contradicting F 1-dim. Now every point of N
is tight to ≥ 2 planes, so N ⊆ ∪_{i≠j}(N ∩ H_i ∩ H_j). If no pair
contained N, this is a finite union of points (a segment meets an
affine subspace not containing it in ≤ 1 point), which cannot cover
the uncountable N. So N ⊆ H_i ∩ H_j for some pair; since distinct
parallel planes are disjoint, a_i × a_j ≠ 0, and aff(F) = H_i ∩ H_j
(both are 1-dim affine).

*F0 (0-faces).* At a vertex v the tight planes' normals span R³:
otherwise a nonzero d ⊥ span(tight normals) would give v ± εd ∈ P̄
with all tight planes still tight and strict ones still strict, so
v's minimal face would contain a segment — contradiction. Hence v is
the (feasible) intersection of three planes with independent normals.

**(b) Closest point.** |·| attains a minimum on the closed nonempty
P̄ at some p. If p ∈ R: p is a local min of the open convex set's
norm, so p = 0 ∈ box. Else p lies in relint(F) for exactly one proper
face F.

- *F 2-dim (in H_i):* B_ε(p) ∩ H_i ⊆ F ⊆ P̄, so p is a local min of
  |·| on the affine plane H_i; the local min of a strictly convex
  quadratic on an affine subspace is its unique stationary point, the
  perpendicular foot. So ‖p‖₂ = |c_i|/‖a_i‖₂ ≤ |c_i|/|a_ij| ≤ M2 for
  any j with a_ij ≠ 0 (one exists), hence ‖p‖_∞ ≤ M2.
- *F 1-dim (in ℓ = H_i ∩ H_j):* B_ε(p) ∩ ℓ ⊆ F ⊆ P̄, so p is a local
  min on the line ℓ, i.e. p is the line-foot (stationary point of
  |·| on ℓ). The line-foot is exactly the unique solution of the
  3×3 system in M0(ii) (it lies on ℓ and is ⊥ to a_i×a_j, the
  direction of ℓ). So ‖p‖_∞ ≤ M0.
- *F 0-dim:* p = v is a feasible triple intersection by F0, so
  ‖p‖_∞ ≤ M0.

In every case ‖p‖_∞ ≤ M0 + M2 = M − 2. If p ∈ R we are done
(0 or p itself is in the box). If p ∈ ∂P̄: pick q ∈ R ≠ ∅, q ≠ p.
By the accessibility lemma for convex sets (x ∈ int C, y ∈ cl C ⟹
[x, y) ⊆ int C; Rockafellar, Convex Analysis, Thm 6.1), applied
with C = R (R is open, so int R = R, and p ∈ R̄ = cl R), the
half-open segment [q, p) lies in R — i.e. w_t = p + t(q−p) ∈ R for
all t ∈ (0, 1] — and for t ≤ 1/(‖q−p‖_∞) we get
‖w_t‖_∞ ≤ ‖p‖_∞ + t‖q−p‖_∞ ≤ M − 1 < M, so w_t ∈ R ∩ [−M, M]³. ∎

**Note on the terms.** The proof shows exactly which certificate term
guards which face dimension: M2 guards 2-faces (codim 1), line-feet
guard 1-faces, triple intersections guard 0-faces. The same case
split at d = 2 has 1-faces in single lines (covered by M2 via their
plane) and 0-faces as pairwise intersections — so the 2D certificate
(pairwise points + intercepts) is complete at d = 2, and the
line-foot term is genuinely NEW at d = 3.

## 3. Necessity of the line-foot term (the witness, exactly)

Planes P1: x₁ − x₃ = 0, P2: x₁ − (99/100)x₃ = 1. The (open) cell
C′ = {x₁ − x₃ < 0} ∩ {x₁ − (99/100)x₃ > 1} satisfies x₃ > 100
everywhere (x₁ < x₃ and x₁ > (99/100)x₃ + 1 force (1/100)x₃ > 1);
verified mechanically on the closure: C̄′ ∧ {x₃ ≤ 99} is
infeasible. M2 = 100/99 (P2's x₃-intercept; P1's are 0), M0 = 100
(the line H1∩H2 = {(100, t, 100)} has foot (100, 0, 100)), M =
10198/99.

The 2D-style certificate M′ = 2 + M2 = 298/99 gives a box that
misses C′ entirely (x₃ > 100 > 298/99 throughout C′) — the
certificate FAILS without the line-foot term; with it, C′ meets
the box, e.g. at the interior point (20199/200, 0, 101):
x₁ − x₃ = −1/200 < 0, x₁ − (99/100)x₃ = 201/200 > 1, ‖·‖_∞ =
101 < 10198/99. (The run's checks used these semantics throughout:
dim3d(C̄′-constraints ∧ box) = 3 ⟺ interior nonempty ⟺ the open
cell meets the open box.) Mechanism: both plane-feet fall outside
C̄′ (P1's foot is the origin, violating P2's side; P2's foot
(≈ 0.505, 0, −0.5) has x₁ − x₃ > 0, violating P1's side), so the
closest point of the CLOSED cell C̄′ is its 1-face foot
(100, 0, 100) — the case that exists only
for d ≥ 3. **This is a structural, provable difference between the
d = 2 and d = 3 machinery** (finding candidate).

## 4. Results and observations

1. **M004 queued item (ii) is closed**: Theorems 1–2 hold at d = 3
   with the construction unchanged — mechanically verified on 28 hand
   nets (15 classes, all cross-pairs key-distinct, canonical
   realization + key-mirror, minimized realization, widths) and on
   the 3240-net pool: 3161 key classes, canonical forms realize every
   net on the 125-point grid (3240/3240), all keys have zero
   residual (as derived: every pool unit is crossing), widths
   {0: 40, 1: 160, 2: 3040} all match Theorem 2, the zero class is
   exactly the 40 same-primitive opposite-weight pairs.
2. **Grid separation at d = 3**: #key-classes == #grid-signature-classes
   (3161 = 3161) and all 820 within-key pairs agree on the full grid
   — the derived integer-lattice argument (§1 of the README: pool
   kinks on grid lines sit at integer x₁ because normals have
   entries in {0,±1} and β ∈ {0,1}) is confirmed mechanically, and
   the partition identity follows (each key-class ⊆ one
   signature-class by the pair checks; equal counts force the
   reverse inclusion).
3. **The separation is pool-brittle exactly as at d = 2** (E4
   refinement carried to d = 3): the designed pair σ(2x₁+1) vs
   σ(x₁+1)+σ(x₁) agrees on all 125 grid points with different keys
   (differing at (−1/2, 0, 0)) — the breaking mechanism is the
   kink at x₁ = −1/2, off the integer lattice.
4. **The d=3 cell/gluing machinery is consistent with the frozen d=2
   machinery**: 12 embedded nets (six ν-representatives spanning all
   four phase-diagram classes incl. both strength walls, six D-nets)
   reproduce every registered d=2 readout exactly — per-parent
   (cells_P/Q/live, regions_f, z_all), glued (P_B, Q_B, ref_B, f_B),
   certified-box M (8, 11, 8, 8, 11, 8; 5, 2, 5, 5, 9, 4), and the
   certified-box readouts incl. the ν=0 subtlety Q_B = 1 (wall) vs
   Q_R = 2 (the wall's kink plane x₁ = −3 lives outside B), the ν=1
   composition-cancellation (P_B 3→2, P_R 4→3), and D5's constant
   masked form. For vertical arrangements the pairwise line-feet
   reduce exactly to the 2D pairwise intersections and all triples
   are singular — the consistency is a corollary of the same
   dimension shift that the machinery implements, now verified
   operationally rather than assumed.
5. **G1 (genuinely 3D)**: hand table confirmed exactly; its four
   collected planes all contain the line {(0, t, −t)}, so M0 = M2 =
   0, M = 2 — the certified box IS B: a "cylindrical" arrangement
   class where the certificate is exact (f_R³ = f_B = 4, etc.).
6. **Width-0 semantics**: pool nets with width 0 are exactly the
   f ≡ 0 nets (constant c = 0); the (empty, c ≠ 0) constant class is
   exercised by the hand groups (G-const5, key ([], 0, 5), width 0)
   and handled by the form-as-object convention (units = (), C = 5).

## 5. Honest scope

- NO wall-inventory claim at d = 3 (that is exp-020: the systematic
  sweep over [3,2,·,1]/[3,·,2,1] shapes on this machinery — M005
  §7.5's question, do NEW strength walls appear — is untouched).
- NO storage/eval efficiency claim at d = 3 (exp-021, REGION-at-d3;
  needs the cells/gluing validated here plus the wall-minimality
  machinery).
- NO QDADD paths/FD counts at d = 3 (deep machinery unported; the
  d=3 per-tuple deliberately omits paths_s, and consistency
  predictions excluded it, registered as such).
- P_R³ keeps the frozen exp-017 semantics: the certified-box glued
  count (for these instances verified to equal the d=2 registered
  P_R²).
- Costs: probe 1.8 s, run 21.0 s, CPU single thread, exact
  Fractions, no randomness, no floats in checks. Artifacts:
  results.json 855 KB (3161 classes with members), outputs KB-scale.
- Registration corrections: E-019-pre-1 (M004 flip-span display
  sign — fixed in M004 as E-M004-1, operative condition unaffected),
  E-019-pre-2 (table display order), E-019-a (G-coll-a hand key
  missed the primitive reduction (2,0,0) → ((1,0,0), ½), J = 2 —
  probe-caught, corrected, run-1 FAIL preserved), E-019-b (the
  probe's empty-form branches compared f to 0 instead of the key
  constant c — caught in the same probe run-1, probe-side only, no
  registration content involved; 4 of the 5 preserved FAILs). The
  error class "hand-deriving keys without reducing to primitive
  form" is now on the known-slips list; the probe's job.

## 6. What this opens (next-actions, recorded in STATE)

- exp-020: systematic d=3 wall inventory on this machinery
  (M005 §7.5: does a THIRD strength wall family appear at d = 3?).
- exp-021: REGION-at-d3: storage/eval of the exact-representation
  claim at d = 3 (does finding 22's win survive dimension lift?).
- The general-dimension certificate pattern (M0 = feet of all
  ≥ 2-plane intersections with independent normals; codim-1 faces
  always M2) is remark-grade here — a d-generic theorem statement +
  proof is a small follow-up worth registering when exp-020/021 need
  it.
