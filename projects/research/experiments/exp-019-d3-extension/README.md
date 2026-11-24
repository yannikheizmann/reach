# exp-019 — The d = 3 extension probe: M004 mechanically verified at
# d = 3, and the d-generic cell/gluing/certified-box machinery

Registered 2026-11-18, BEFORE this experiment's probe and run (STATE
next-action #1: the d > 2 threads). Two parts, one arc segment:

- **Part A (thread a, complete):** M004's canonical PWL decomposition
  (Theorem 1) and exact-minimal-width theorem (Theorem 2) mechanically
  verified at d = 3. M004 §4 queues exactly this: "d > 2 mechanical
  verification (construction unchanged; corner-extrema and 3-point
  fits generalize)". The construction and proofs are
  dimension-generic (M004 §1–§2, read and re-verified this session);
  this experiment supplies the d = 3 mechanical evidence.
- **Part B (foundation for threads b and c):** the exp-014/017 cell,
  gluing, and certified-box machinery ported to d = 3 with a
  **certified-box certificate that is genuinely different at d = 3**:
  the 2D certificate's (pairwise-intersections, axis-intercepts) pair
  is INSUFFICIENT in 3D; a third term (feet of pairwise line
  intersections) is necessary, with a designed witness. This
  machinery is the prerequisite for the systematic d = 3 wall
  inventory (M005 §7.5, exp-020) and the REGION representation at
  d = 3 (exp-018 follow-up, exp-021).

Honest scope: this experiment does NOT do the systematic wall
inventory, does NOT do REGION-at-d3 storage/eval claims, and does NOT
compute QDADD paths/FD counts at d = 3 (those need the deep
exp-007/002b machinery port; deferred and registered as such). It
delivers: Part A complete; Part B machinery + validated readouts on
hand-derived and embedded instances.

## §0 Conventions and correction log

- All arithmetic exact (Fractions); CPU (Apple M1); no randomness.
- Net convention: pilot-001's `rp.Net` (dimension-generic:
  `sizes = [d_in, h1, ..., d_out]`, exact forward). Shallow nets
  here: `[3, W, 1]`; two-layer nets: `[3, n1, n2, 1]`.
- Box: **B = [−2, 2]³** (the d=3 analogue of the standing B).
- Constraint convention (verbatim from the frozen machinery,
  `e2b.unit_cons_from_state`, read this session): a form is
  `(r, bb)` meaning `r·x + bb`; bit 1 (form ≥ 0) is the constraint
  `((−r), bb)`; bit 0 is `(r, −bb)`; a constraint `(a, b)` means
  `a·x ≤ b`.
- Zero forms (r = 0 ∧ bb = 0) are excluded from arrangements (they
  constrain nothing; σ(0) = 0). **Constant forms (r = 0, bb ≠ 0)
  are NOT zero forms**: they enter the arrangement, their infeasible
  bit dies in feasibility, their feasible bit is forced, and their
  bias bb contributes to cell terms via the bit-1 accumulation —
  this is the frozen exp-014/017 semantics, verified firsthand in
  the code this session (I initially mis-remembered it as dropping
  constants; it does not, and the D5 instance in the frozen universe
  exercises it).
- Cells: sign-combos of the distinct nonzero forms with
  `dim3d(cons) == 3` (parent constraints + box). Gluing (exp-014
  criterion, d=3 form): union-find over pairs with equal key-forms
  and `dim3d(consA + consB) ∈ {2, 3}` (shared 2-face, or 3-dim
  overlap = the double-cover case).
- Registration corrections go in this log, never silently fixed:

  - **E-019-pre-1 (self-caught during registration, 2026-11-18):**
    M004 Theorem 2's displayed flip-span set was sign-slipped
    ({Σ Jᵢaᵢ} vs the operative {Σ −Jᵢaᵢ}} = "∃S: Σ Jᵢaᵢ = −g" of
    the exp-010 code and M004's own proof text). Fixed in M004 under
    erratum E-M004-1; no exp-010 result affected. The d=3 width
    tables here use the operative condition throughout.
  - **E-019-pre-2 (self-caught during registration):** the frozen
    table's G-triple/G-multi functional lists were displayed
    unsorted; the construction sorts by (a, β) (exp-010 semantics).
    Display fixed; no content changed.
  - **E-019-a (probe-caught registration error, 2026-11-18):** the
    frozen G-coll-a key was hand-derived without the primitive
    reduction — `(200)β1` is not primitive. Correct key:
    `([(((1,0,0),½),2)], (0,0,0), 0)` (λ = 2, β′ = ½, J = w·|λ| = 2;
    σ(2x₁+1) = 2σ(x₁+½)). All other hand keys rescanned for the same
    error class — no further hits. The collision-pair predictions
    P-A5 are unaffected (keys still differ; grid values unchanged).
    README table corrected; probe run-1 FAIL preserved in
    probe-output-run1.txt.
  - **E-019-b (probe-side check bug, same probe run-1, 2026-11-18):**
    the probe's empty-form branches (canonical/minimized form with
    NO units — the constant-class case) compared f against 0 instead
    of the key's constant c. The 4 G-const5 FAILs in run-1 are this
    probe bug, NOT machinery or registration errors (the class key
    ([], (0,0,0), 5) was correct all along). Fixed (compare to
    cf[1]/mf[1]); no frozen prediction or table content involved;
    run-1 FAILs preserved in probe-output-run1.txt.
  - (further corrections below as discovered)

## §1 Part A — M004 at d = 3

### Construction (dimension-generic, mirrored from exp-010)

For a shallow net `[3, W, 1]` with units `(a_j, β_j, w_j)`, output C:

1. **Crossing test:** unit is crossing iff
   `min_B(u) < 0 < max_B(u)` with `min = β − 2Σ|a_i|`,
   `max = β + 2Σ|a_i|` (corner extrema over the 8 box corners; the
   ±-formula is exact for a box). Non-crossing units contribute to
   the residual only (affine-live: u > 0 on B; dead: u < 0;
   constant: a = 0). Weight-0 rows dropped (KM).
2. **Primitive canonicalization:** `(a, β) ↦ t = (a′, β′)`,
   `a′ ∈ Z³` primitive, first-nonzero entry positive, signed scale λ
   with `u = λ·t`; `β′ = β/λ`.
3. **Jump formula:** `J_j = w_j·|λ_j|`, plus (iff λ < 0) the affine
   remainder `w_j λ t` — via `σ(λt) = λσ(t)` (λ>0) and
   `σ(−t) = σ(t) − t` (λ<0), exactly as M004 Thm 1.
4. **Hyperplane grouping:** `J(H) = Σ_{j∈H} J_j`; H functional iff
   crossing and `J(H) ≠ 0`.
5. **Residual fit:** `A = f − Σ J(H)σ(t_H)` is affine on B; fit at
   the d+1 = 4 points `0, e₁, e₂, e₃`: `c = A(0)`,
   `g_i = A(e_i) − c`.

**KEY(N) = (sorted functional list ((a′,β′), J(H)), g ∈ Q³, c).**
Theorem 1 (⟺ same function on B) and Theorem 2
(`width_min = #functional + [g ∉ flip-span]`,
`flip-span = {Σ_{i∈S} J_i a_i : S ⊆ functionals} ⊆ Q³`) carry
verbatim; the proofs in M004 §1–§2 are dimension-generic (each
functional hyperplane needs a distinct unit; crossing units create
gradient jumps across `H ∩ B` with positive measure on both sides —
the d=3 corner-crossing test guarantees this; flips contribute
`Σ_flipped J_i t_i`; affine-live units are the affine carriers).

Canonical form: one unit `σ(t_H)·J(H)` per functional; if `g ≠ 0`
one affine unit `σ(g·x + (2‖g‖₁+1))·1` (kink plane box-external:
`|g·x| ≤ 2‖g‖₁ < 2‖g‖₁+1` on B) with `C = c − (2‖g‖₁+1)`, else
`C = c`. Minimized form: flip subset S with `Σ_{i∈S} J_i a_i = −g`
(deterministic: first in (size, lex) order); flipped unit
`((−a_i), −β_i, J_i)`, `C = c + Σ_{i∈S} J_i β_i` (exp-010 mirror,
verified this session: the flip identity `Jσ(t) = Jσ(−t) + Jt`
gives exactly these).

### Hand-instance table (frozen; all keys/widths derived by hand
### BEFORE any execution)

Notation: units as `(a)βw` rows; KEY as
`(functional=[((a′,β′),J),...] sorted, g, c)`; width per Theorem 2.

| group | nets (all `[3, W, 1]`) | KEY | width |
|---|---|---|---|
| G-σ₃ | N1: `(001)β0w1`; N1g: `(002)β0w½`; N1d: 2×`(001)β0w½`; N1km: N1 + dead row `(100)β0w0` | ([(((0,0,1),0),1)], (0,0,0), 0) | 1 |
| G-x₁ | N2: `(100)β0w1`+`(−100)β0w−1`; N2′: `(100)β3w1`, C=−3; N2″: `(200)β0w½`+`(−200)β0w−½` | ([], (1,0,0), 0) | 1 |
| G-E3 | N3a: `(100)β0w1`+`(−100)β0w−1`+`(001)β0w1`; N3b: `(00−1)β0w1`+`(101)β0w1`+`(−10−1)β0w−1`; N9: `(100)β3w1` C=−3 + `(001)β0w1` | ([(((0,0,1),0),1)], (1,0,0), 0) | 2 |
| G-diag | N4: `(111)β0w1`; N4g: `(222)β0w½`; N4d: 2×`(111)β0w½` | ([(((1,1,1),0),1)], (0,0,0), 0) | 1 |
| G-diagneg | N5: `(−1,−1,−1)β0w−1` | ([(((1,1,1),0),−1)], (1,1,1), 0) | 1 |
| G-triple | N6: `(100)β0w1`+`(010)β0w1`+`(001)β0w1`; N6p: rows permuted; N6g: gauged (`(200)β0w½` etc.) | ([((0,0,1),0),1),((0,1,0),0),1),((1,0,0),0),1)], (0,0,0), 0) | 3 |
| G-const0 | N7: `(000)β0w1` | ([], (0,0,0), 0) | 0 |
| G-const5 | N7′: `(000)β5w1`; N7″: `(000)β0w1` C=5 | ([], (0,0,0), 5) | 0 |
| G-σ₃neg | N1n: `(00−1)β0w−1` (f = x₃ − σ(x₃)) | ([(((0,0,1),0),−1)], (0,0,1), 0) | 1 |
| G-shift | N10: `(2,1,−1)β1w1`; N10g: `(4,2,−2)β2w½` | ([(((2,1,−1),1),1)], (0,0,0), 0) | 1 |
| G-shiftneg | N10n: `(−2,−1,1)β−1w−1` | ([(((2,1,−1),1),−1)], (2,1,−1), 1) | 1 |
| G-par | N12: `(001)β1w1`+`(001)β2w1` | ([(((0,0,1),1),1)], (0,0,1), 2) | 2 |
| G-multi | N13: `(110)β0w1`+`(011)β0w1` | ([(((0,1,1),0),1),(((1,1,0),0),1)], (0,0,0), 0) | 2 |
| G-coll-a | N11a: `(200)β1w1` | ([(((1,0,0),½),2)], (0,0,0), 0) | 1 |
| G-coll-b | N11b: `(100)β1w1`+`(100)β0w1` | ([(((1,0,0),0),1),(((1,0,0),1),1)], (0,0,0), 0) | 2 |

Hand notes on the interesting rows:
- G-x₁ / G-E3: the d=3 analogues of M004 Cor 4 / Cor 3: the
  in-box twins `(σ(x₁)−σ(−x₁))` and the box-external
  `(σ(x₁+3)−3)` share the width-1 key `([], (1,0,0), 0)`; the E-pair³
  (θ₁³ = σ(x₁)−σ(−x₁)+σ(x₃) vs θ₂³ = σ(−x₃)+σ(x₁+x₃)−σ(−x₁−x₃),
  both = x₁ + σ(x₃)) canonicalizes identically with width 2
  (g = (1,0,0) ∉ flip-span {0, (0,0,1)}). θ₂³'s group
  {((1,0,1),0)} cancels (J = 1 + (−1)·1 = 0), exactly the E-pair
  mechanism at d = 3.
- G-diagneg / G-shiftneg / G-σ₃neg: λ < 0 orientation absorption —
  J = −1 with residual +u; the flip S = {H} realizes width 1
  (`J·a = −g`), i.e. the original single flipped unit is exactly the
  minimized form.
- G-par: one crossing + one affine-live unit (β=2: min = 0 on B is
  NOT crossing by the strict `lo < 0 < hi` test): the affine-live
  unit carries `g = (0,0,1)`, `c = 2`, and −g = (0,0,−1) ∉
  flip-span {0, (0,0,1)} ⟹ width 2.
- G-coll-a vs G-coll-b: **the designed grid-collision pair** —
  f₁ = σ(2x₁+1) vs f₂ = σ(x₁+1)+σ(x₁) agree at all x₁ ∈ {−2,…,2}
  (values 0,0,1,3,5; linear-system fit by hand) hence on ALL 125
  integer grid points (both depend on x₁ only), but have different
  keys and differ at (−1/2, 0, 0): f₁ = σ(0) = 0 vs
  f₂ = σ(½)+σ(−½) = ½.

### The systematic pool (scale evidence)

Pool: unit forms from normals
`A = {(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),
(1,−1,0),(1,0,−1),(0,1,−1)}` (10), β ∈ {0,1}, w ∈ {−2,−1,1,2}
(4) ⟹ 80 unit-instances; nets = 80 singles + C(80,2) = 3240
 unordered pairs. Every pool unit is crossing
 (β=0: lo = −2Σ|a| < 0; β=1: lo = 1−2Σ|a| ≤ −1 < 0).

**Derived separation claim (P-A3iii).** If two pool nets agree on
all 125 integer points of B then they have the SAME key. Proof
(hand): the difference g = f₁ − f₂ is PWL with kink planes
`a·x + β = 0`, a ∈ {0,±1}³ entries, β ∈ {0,1}. Restrict to any grid
line `(x₁, m, n)`, m, n ∈ Z: every kink sits at
`x₁* = −(a₂m + a₃n + β)/a₁ ∈ Z` (a₁ = ±1) or is parallel to the line
(a₁ = 0). So the restriction is affine on each interval [k, k+1] ⊆
[−2,2]; vanishing at the 5 integer points forces vanishing on every
interval ⟹ g ≡ 0 on every grid line ⟹ g ≡ 0 on B ⟹ same function
on B ⟹ same key by Theorem 1 (⟹). Note this claim is pool-BRITTLE
by design: normals with |entries| > 1 break it — G-coll-a/b is the
out-of-pool witness (the 2D analogue: exp-010's 1206
signature-collisions vs 0 key-collisions).

**Derived zero-class count (P-A3v).** A pool net has width 0 iff
its two units share the primitive form with opposite weights
(w, −w): exactly 40 pairs (80/2). Same-primitive opposite-weight is
also the ONLY in-pool f ≡ 0 mechanism (two distinct functional
hyperplanes with nonzero jumps cannot cancel everywhere; a single
crossing unit is nonzero).

## §2 Part B — the d = 3 machinery

### dim3d (exact, bounded systems)

`dim3d(cons)`: (i) enumerate all triple intersections of constraint
planes with independent normals (exact 3×3 solves); keep the
feasible ones — these are exactly the vertices of the bounded
feasible polytope when nonempty; (ii) if none: empty (None);
(iii) implicit equalities: constraints tight at ALL feasible
vertices (a linear function attains its min at a vertex of a
bounded polytope); (iv) dimension = 3 − rank(tight normals), rank
by exact Gaussian elimination over Fractions; zero-normal
constraints never count toward rank (a trivially-true `0 ≤ 0` is
tight everywhere but carries no dimension — this edge case is
latent in d=2 `dim2d` (its rank loop would misbehave if a zero
normal came first) but provably never fires in the audited d=2
universe: zero forms are excluded pre-cons, constant forms have
bb ≠ 0 and are never tight, box/parent normals are nonzero. The
d=3 port handles it correctly by construction.)

### Cells, gluing (exp-014/017 conventions at d=3)

`masked_forms_direct` generalized: at parent s ∈ {0,1}^{n1},
`z_j|s = (Σ_{s_i=1} W2[j][i]·W1[i])·x + (b2_j + Σ_{s_i=1}
W2[j][i]·b1_i)` — 3-component rows. `subset_cells`: sign combos of
distinct nonzero forms, `dim3d(parent cons + box) == 3`, per-cell
term = Σ_{bit 1} w_j·form_j. `glue_count3`: equal keys ∧
`dim3d(consA+consB) ∈ {2,3}`. The d=2 ↔ d=3 correspondence for
VERTICAL arrangements (all forms with zero third component, i.e.
embedded d=2 nets): 2D cell of dim k ↔ 3D product of dim k+1;
shared 2D edge ↔ shared 3D 2-face; overlap ↔ overlap — so embedded
readouts MUST equal the d=2 readouts exactly (the operational
consistency check P-B4/P-B5).

### The certified box at d = 3 (theorem + new certificate term)

Collect planes (a, c) with a ∈ Z³ (a·x = c): all level-1 kink
planes (u_i = 0), all live masked-form planes over ALL parents
(r ≠ 0), all pairwise monomial-difference planes of P and of Q
(the tropical pruning boundaries), deduped. Define

- **M2** = max over planes and axes j with a_j ≠ 0 of |c/a_j|
  (axis intercepts),
- **M0** = max of ‖p‖_∞ over (i) all points p that are
  intersections of 3 planes with independent normals (exact solves;
  singular triples skipped), and (ii) all points p that are the
  CLOSEST points to the origin of the lines H_i ∩ H_j over pairs
  with a_i × a_j ≠ 0 (exact solve of a_i·x = c_i, a_j·x = c_j,
  (a_i×a_j)·x = 0; the 3×3 is nonsingular since a_i, a_j,
  a_i×a_j are independent),
- **M = 2 + M0 + M2**, box = [−M, M]³.

**Theorem (3D certified box).** Every nonempty open cell of the
collected-plane arrangement meets [−M, M]³.

Argument (full proof to be written in analysis.md; the case split
is the point): let R be a nonempty open cell, P̄ its closure (closed
polyhedron), p the closest point of P̄ to the origin (exists). If
p ∈ int(P̄) then p = 0. Else p lies in the relative interior of a
proper face of P̄, of dimension 2, 1, or 0:

- dim 2 (p ∈ relint of a 2-face in plane H_i): p is a local minimum
  of |·| on H_i ⟹ p is the perpendicular foot ⟹
  ‖p‖₂ = |c_i|/‖a_i‖₂ ≤ M2 (since ‖a_i‖₂ ≥ |a_ij| for every j).
- dim 1 (p ∈ relint of a 1-face E ⊆ H_i ∩ H_j): E is a segment,
  ray, or full line. If a full line or the foot lands in E's
  relint: p = the line's foot ⟹ covered by M0(ii). If the foot
  lands outside, the closest point of E is an endpoint, which is a
  vertex (covered next). [Endpoint-of-ray/segment faces of a
  polyhedron are 0-faces.]
- dim 0 (vertex): the tight constraints at a 3D polytope vertex
  contain 3 independent normals ⟹ p is a feasible triple
  intersection ⟹ covered by M0(i).

Finally p itself may lie on ∂R, but ‖p‖_∞ ≤ M − 2, so the unit ball
around p sits inside the box and meets the open set R. ∎ (sketch)

**The 2D certificate is INSUFFICIENT at d = 3 — the line-foot term
is necessary (designed witness, hand-verified).** Planes
P1: `x₁ − x₃ = 0` and P2: `x₁ − (99/100)x₃ = 1`. Axis intercepts:
P1: 0; P2: 1 and 100/99 ⟹ M2 = 100/99. The cell
`C′ = {x₁ − x₃ ≤ 0, x₁ − (99/100)x₃ ≥ 1}` is nonempty and satisfies
x₁ ≤ x₃ ∧ x₁ ≥ (99/100)x₃ + 1 ⟹ (1/100)x₃ ≥ 1 ⟹ **x₃ ≥ 100**
everywhere in C′. With the 2D-style certificate
M′ = 2 + M2 = 298/99 ≈ 3.01: C′ ∩ [−M′,M′]³ = ∅ (the certificate
FAILS). The pairwise line H1∩H2 = {(100, t, 100)} has foot
(100, 0, 100): ‖·‖_∞ = 100 ⟹ M0 = 100 and
M = 2 + 100 + 100/99 = 10198/99 ≈ 103.01: C′ meets the box (e.g.
(100, 0, 100) ∈ C′ ∩ box, all constraints satisfied with equality
where due). Mechanism: both plane-feet fall OUTSIDE C′ (P1's foot
(0,0,0) violates the second inequality; P2's foot has
x₁ − x₃ = −Kε′·(1/(1+…)) > 0 violating the first), so the closest
point of C′ is genuinely the 1-face foot — the case that does not
exist at d = 2 (a 2D region's 1-faces lie in single lines, whose
feet are bounded by M2). **This is a structural difference between
the d = 2 and d = 3 machinery**, registered as a finding candidate.

### Frozen readout tables (Part B)

**The genuinely-3D instance G1** (`[3,2,2,1]`):
`W1 = [[1,0,0],[0,1,1]]`, `b1 = (0,0)`;
`W2 = [[1,1],[1,−1]]`, `b2 = (0,0)`; `outw = (1,−1)`, `C = 0`.
u₁ = x₁, u₂ = x₂+x₃; z₁ = u₁+u₂, z₂ = u₁−u₂; f = σ(z₁) − σ(z₂);
P = σ(z₁), Q = σ(z₂). Hand derivation (all four parents are
full-dim on B; at s, z₁|s = s₁x₁ + s₂(x₂+x₃), z₂|s = s₁x₁ −
s₂(x₂+x₃)):

| parent s | cells_P | cells_Q | cells_live | regions_f | z_all | P-term(s) | Q-term(s) |
|---|---|---|---|---|---|---|---|
| (0,0) | 1 | 1 | 1 | 1 | 2 | 0 | 0 |
| (1,0) | 1 | 1 | 1 | 1 | 0 | x₁ | x₁ |
| (0,1) | 1 | 1 | 1 | 1 | 0 | w | 0 |
| (1,1) | 1 | 2 | 2 | 2 | 0 | x₁+w ; x₁+w | x₁−w ; 0 |

(w := x₂+x₃.) Glued: **P_B = 4** (terms 0, x₁, w, x₁+w — distinct);
**Q_B = 3** (the three 0-term cells — parents (0,0), (0,1), and the
x₁−w<0 side of (1,1) — chain-glue across their shared 2-faces
{x₁=0, w≥0} and {x₁≤0, w=0}; then x₁ and x₁−w separate);
**ref_B = 5** (all five (P,Q) term pairs distinct); **f_B = 4**
(f-terms 0 (two parents' cells glued across {x₁=0, w≤0}), w, 2w,
x₁+w). Certified box: all four collected planes (x₁=0, w=0, x₁+w=0,
x₁−w=0) contain the line {(0,t,−t)}; every triple is singular
(skipped) and every pairwise line-foot is the origin ⟹ **M0 = 0,
M2 = 0, M = 2 = the box B itself**; global readouts on the
certified box equal the box readouts: P_R³ = 4, Q_R³ = 3,
ref_R³ = 5, f_R³ = 4.

**Embedded-consistency table** (d = 2 values REGISTERED in exp-017
results.json, cited verbatim; the d = 3 embedding = W1 extended
with a zero third column, all else identical; prediction: the d=3
readouts equal these EXACTLY, including M — for vertical
arrangements pairwise line-feet reduce to the 2D pairwise
intersections and triples are all singular):

Six ν-family representatives `(w,δ) = (1,3)`, per-parent
`(cells_P, cells_Q, cells_live, regions_f, paths_s, z_all)` and
glued `(P_B, Q_B, ref_B, f_B, fd_total, P_R²)` [fd_total/paths_s
NOT recomputed at d=3 — deep machinery; cited for reference only]:

| ν | M₂D | per (1,0) | per (1,1) | P_B | Q_B | ref_B | f_B | P_R² |
|---|---|---|---|---|---|---|---|---|
| 0 | 8 | 1,1,1,1,(2),1 | 1,1,1,1,(1),0 | 2 | 1 | 2 | 2 | 4 |
| −1/2 | 11 | 1,1,1,1,(2),1 | 1,1,1,1,(1),0 | 2 | 2 | 2 | 2 | 4 |
| 1 | 8 | 1,1,1,1,(2),1 | 2,2,2,1,(2),0 | 2 | 3 | 3 | 2 | 3 |
| 2 | 8 | 1,1,1,1,(2),1 | 2,2,2,1,(2),0 | 3 | 3 | 3 | 2 | 4 |
| 1/2 | 11 | 1,1,1,1,(2),1 | 1,1,1,1,(1),0 | 2 | 2 | 2 | 2 | 4 |
| −1 | 8 | 1,1,1,1,(2),1 | 1,1,1,1,(1),0 | 2 | 2 | 2 | 2 | 4 |

The exp-016 six (all `[2,2,n2,1]`; embedded `[3,2,n2,1]`),
per-parent tuples from exp-017 results.json ('per' field; order
`cells_P, cells_Q, cells_live, regions_f, paths_s, z_all`; paths_s
cited only) and glued `(P_B, Q_B, ref_B, f_B, fd_total, 2^|J⁺|,
P_R²)`:

| net | M₂D | per (0,0) | per (0,1) | per (1,0) | per (1,1) | P_B | Q_B | ref_B | f_B | P_R² |
|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 5 | 1,1,1,1,(4),2 | 1,1,1,1,(1),0 | 1,1,1,1,(1),0 | 1,1,1,1,(2),0 | 4 | 1 | 4 | 4 | 4 |
| D1p | 2 | 1,1,1,1,(4),2 | 1,1,1,1,(1),0 | 1,1,1,1,(1),0 | 1,1,1,1,(2),0 | 4 | 1 | 4 | 4 | 4 |
| D2 | 5 | 1,1,1,1,(2),1 | 1,1,1,1,(2),0 | 1,1,1,1,(1),0 | 1,1,1,1,(2),0 | 4 | 1 | 4 | 4 | 4 |
| D3 | 5 | 1,1,1,1,(8),3 | 1,1,1,1,(1),0 | 1,1,1,1,(1),0 | 1,1,1,1,(3),0 | 4 | 1 | 4 | 4 | 4 |
| D4 | 9 | — (no (0,0) parent: u₁ always-active) | — | 1,1,1,1,(2),0 | 1,1,1,1,(2),0 | 2 | 1 | 2 | 2 | 4 |
| D5 | 4 | 1,1,1,1,(2),1 | 1,1,1,1,(1),0 | 1,1,1,1,(1),0 | 1,1,1,1,(2),0 | 1 | 1 | 1 | 1 | 1 |

D5 exercises the constant masked form z₂ ≡ 1 at every parent (the
forced bit + bias-in-term convention).

## §4 Predictions (frozen)

Part A:
- **P-A1 (hand keys):** every group's computed KEY equals the
  hand-derived KEY above; within-group equal, across-group
  different (15 groups, 105 unordered pairs).
- **P-A2 (canonical realization):** every hand net ≡ its canonical
  form on the 125-point integer grid of B; canonical-form key ==
  net key.
- **P-A3 (pool):** (i) all 3240 nets ≡ canonical forms on the grid;
  (ii) all ≡ minimized forms; (iii) #key-classes ==
  #grid-signature-classes (the derived separation claim §1);
  (iv) all within-key sampled pairs (cap 2000) grid-equal;
  (v) the width-0 class has exactly 40 members and coincides with
  the f ≡ 0 nets; all other classes have Theorem-2 width ≥ 1.
- **P-A4 (Theorem 2 at d=3):** for every pool class and every hand
  group: minimized width == #functional + [g ∉ flip-span]; the
  minimized form ≡ the original on the grid; hand widths per the
  table above.
- **P-A5 (collision pair):** G-coll-a/b keys differ; f₁ ≡ f₂ on all
  125 grid points; f₁(−1/2,0,0) = 0 ≠ ½ = f₂(−1/2,0,0).

Part B:
- **P-B1 (dim3d):** ten hand constraint systems with exact expected
  dimensions (§2 instances (i)–(x): cube 3; +plane 2; +two planes 1;
  +three planes 0; contradictory None; diagonal cut 3; two planes
  sharing a line 1; doubled constraint 2; trivial zero-form 3;
  infeasible constant None).
- **P-B2 (G1):** the full per-parent + glued + certified-box table
  exactly as frozen above.
- **P-B3 (certificate):** (i) G1: M = 2; global == box readouts.
  (ii) the witness arrangement: M2 = 100/99, M0 = 100,
  M = 10198/99; the 2D-style box M′ = 298/99 provably misses C′
  (every point of C′ has x₃ ≥ 100 > 298/99); the full box contains
  (100, 0, 100) ∈ C′.
- **P-B4 (embedded ν-family):** the six representatives reproduce
  the registered d=2 values exactly (per-parent minus paths, glued,
  M; P_R³ == P_R², Q_R³, ref_R³, f_R³ recomputed fresh at d=3 and
  reported — prediction: Q_R³/ref_R³/f_R³ equal the d=2 certified
  box values, to be computed with the frozen d=2 module BEFORE the
  run and recorded here if they were not already registered).

  *Pre-run addendum (frozen before the d=3 run): the d=2
  certified-box values for the six ν-representatives, computed
  2026-11-18 with the FROZEN d=2 tropics.py (E17-fixed, read-only;
  P_R² cross-validated against the registered glob: 4,4,3,4,4,4 ✓):*

  | ν | M₂D | P_R² | Q_R² | ref_R² | f_R² |
  |---|---|---|---|---|---|
  | 0 | 8 | 4 | 2 | 4 | 2 |
  | −1/2 | 11 | 4 | 4 | 4 | 2 |
  | 1 | 8 | 3 | 3 | 4 | 2 |
  | 2 | 8 | 4 | 3 | 4 | 2 |
  | 1/2 | 11 | 4 | 3 | 4 | 2 |
  | −1 | 8 | 4 | 4 | 4 | 2 |

  (Note the ν=0 row: Q_B = 1 on B but Q_R² = 2 — the reader-sign
  wall's kink plane x₁ = −3 lives outside B. Prediction: the d=3
  embedded readouts equal these exactly.)

- **P-B5 (embedded D-nets):** the six exp-016 nets reproduce the
  registered d=2 values exactly (per-parent minus paths, glued, M,
  P_R³ == P_R²). The d=2 certified-box values are REGISTERED
  (printed in exp-017 run-output.txt, the committed record):

  | net | M₂D | P_R² | Q_R² | ref_R² | f_R² |
  |---|---|---|---|---|---|
  | D1 | 5 | 4 | 1 | 4 | 4 |
  | D1p | 2 | 4 | 1 | 4 | 4 |
  | D2 | 5 | 4 | 1 | 4 | 4 |
  | D3 | 5 | 4 | 1 | 4 | 4 |
  | D4 | 9 | 4 | 1 | 4 | 4 |
  | D5 | 4 | 1 | 1 | 1 | 1 |

## §5 Cost, artifacts, honesty

- Expected run cost: Part A ~1–3 min (3240 nets × 125 grid points ×
  net/canonical/minimized forwards, exact Fractions, single CPU
  thread); Part B seconds. Artifacts ≤ ~400 KB (results.json stores
  per-class data + per-net minimal rows; disk is 95% full).
- No torch, no randomness, no floats in any check.
- NEGATIVE-result policy: any prediction FAIL is preserved in
  results-run1.json and diagnosed before a corrected re-run;
  corrections land in §0 under erratum discipline.
- This experiment makes NO storage/efficiency claim at d = 3 (that
  is exp-021, on top of this machinery) and NO wall-inventory claim
  (exp-020). The two deferred threads stay on the STATE
  next-actions.
