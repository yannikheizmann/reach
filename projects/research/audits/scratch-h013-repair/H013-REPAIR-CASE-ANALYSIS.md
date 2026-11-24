# H013 DESIGN-REPAIR — WORKING FILE (full case analysis)

**Worker: H013 design-repair lane, 2026-11-21. EXPLORATORY (GOAL.md §18):
NOTHING HERE IS A CLAIM.** Companion files in this directory:
`AMENDMENT-DRAFT.md` (the orchestrator-facing summary), 
`h013_repair_checks.py` (all machine checks, exact Fractions, self-tested),
`h013_repair_checks_log.txt`, `h013_repair_checks_output.json`.
Total machine time 6.7 s. Proofs below are PROVEN-locally (written out here
for the second hand; NOT verified).

---

## 1. Setup and definitions

A **PWL map** G: ℝ²→ℝ² is continuous piecewise-affine with finitely many
pieces (each piece an open convex polyhedron on whose closure G is affine;
ReLU nets are PWL). **S(G)** = the finite set of piece slope matrices. For
F = G∘G, a **far cone** is an unbounded 2D region on which F is affine; its
slope is a **far slope**. For x, c₁(x) = piece of G containing x, c₂(x) =
piece containing G(x).

**Architecture vocabulary** (census family): a [2,2,2,1] scalar net is
f(x) = outw·relu(W₂·relu(x+b₁)+b₂), W₁ = I. Its **hidden map** is
H(x) = W₂·relu(x+b₁)+b₂: ℝ²→ℝ², itself a one-hidden-layer width-2 census
map. A **lift** of f is F_h = (f, h) with h linear; with W₃ = rows
(outw; h-weights) it is a [2,2,2,2] census-form net. The **half-depth
factor class** for the storage question is G(x) = W₂' relu(W₁' x + b₁') + c
with W₁', W₂' ∈ ℚ^{2×2} (one hidden layer, width 2) — the unique width-2
depth-1 family whose square has the depth of F_h.

**Far-slope census of a census-form net (exact).** For direction v, the far
activity of layer-1 unit i is sign((W₁v)_i); of layer-2 unit j it is the
sign of the leading coefficient (W₂D₁W₁v)_j, and if that row vanishes
identically the far activity is FORCED by the constant term (the M011
"silence channel / concentration-cancellation" regime; sign(b₂_j) for the
inner layer, with 0 → inactive since relu(0)=0). The far slope with
activity pattern (D₁,D₂) is J = W₃D₂W₂D₁. Boundary directions
{(W₂D₁W₁)_j · v = 0} are rational lines through the origin; they partition
the direction circle into finitely many open arcs of constant pattern; one
exact rational test direction per arc (d₁+d₂ for gaps < π, perp(d) for gap
π) gives a COMPLETE enumeration — no sampling. Each enumerated slope is
validated by an exact two-point difference at a far point with confirmed
preactivation signs. Implementation: `far_slopes_width2_depth2` and
`far_slopes_square_of_widthk` in the script, with self-tests (§5).

## 2. Task 1 — the re-typings

### 2.1 (a) LIFT completion — PRIMARY

Object: F_h = (f, h): ℝ²→ℝ², h ∈ {x₁, x₂, x₁+x₂} (or any linear h; affine
h with bias is equivalent up to conjugation by translation). Question:
∃ PWL G: ℝ²→ℝ² with G∘G = F_h? In-family reading: G width-2 one-hidden-layer.

**Why primary.** (i) F_h is a [2,2,2,2] census net — the question stays
inside the frozen machinery's architecture; (ii) the wall set is preserved
(N0: kinks of F_h = kinks of f since h is affine — so the smoke's leg (a)
census and all M010/M011 wall machinery apply unchanged); (iii) the storage
motivation survives: f = π₁∘G∘G, so bytes(G) ≈ bytes(F_h)/2 is an honest
compression statement about the cohort object; (iv) the battery is
seconds-scale (§4).

**Nontriviality (not closed by dimension/degree counting).**
- Toward existence: no counting argument supplies a G; the wall condition
  (N1) requires f's 3–7 wall lines to arise as ≤ 2 own-walls of G plus
  preimage segments on ≤ 8 further lines with normals constrained to
  {W₂'D₁'W₁' rows} — a real algebraic constraint system, not automatically
  satisfiable.
- Toward non-existence: the determinant obstruction (Lemma F) fires only
  under the in-family factor class and only when the fully-active region is
  nonempty and det(W₃)det(W₂) < 0 (§4 shows 1/9 combos); evasions exist at
  width ≥ 3 (witness) and for general PWL G (Lemma D). Neither direction
  closes the question; the census is therefore nontrivial.

### 2.2 (b) General [2,2,2,2] vector-output nets — scoped variant

Same battery verbatim (the lift is such a net). The re-typing matters for
SCOPE OF CONCLUSIONS: a kill proven for all [2,2,2,2] nets would be a
family-level theorem; a kill on lifts is a cohort-level battery. No
vector-output cohort exists today; priority: none until one is built
(exp-024 substrate would be the natural source).

### 2.3 (c) Diagonal readout f = π∘G∘G — weakest; the EVASION LIMIT

With both G and the readout free: the far slope of f is 1×2 — **the
determinant obstruction does not type-check at all**, and cone-crossing is
unconstrained (Lemma D's G works, read out by π(x₁, x₂) = x₁: f = x₁ is a
square in reading (c) trivially). What remains: (N1) wall containment with
width-2 G (f's ≤ 7 wall lines from ≤ 2 + 8 supporting lines with
constrained normals — still not vacuous, e.g. it binds the D-class walls to
preimage structure), and piece-count bookkeeping. Nontrivial but weakly
informative. **Registered purpose**: any negative result claimed under (a)
must state that it does not extend to (c).

## 3. Task 2 — the determinant lemmas

### 3.1 Lemma A (slope factorization). PROVEN-locally.

**Statement.** G: ℝ²→ℝ² PWL, F = G∘G. Every piece slope of F is a product
A_{c'}A_c with A_c, A_{c'} ∈ S(G). In particular every far slope is.

**Proof.** The regions R(c,c') = {x ∈ c : G(x) ∈ c'} (c, c' pieces of G) are
convex polyhedra (intersection of the polyhedron c with the preimage of
the polyhedron c' under the affine map on c), finitely many, covering ℝ².
On R = R(c,c') ∩ (the region where the pair is constant — i.e. on R itself),
F = (A_{c'} )∘(affine on c) is affine with slope A_{c'}A_c. The pieces of F
refine the arrangement of the R's; on each piece the slope equals the slope
on any intersecting full-dim R, which is a product. ∎

### 3.2 Lemma B (sign closure). PROVEN-locally.

**Statement.** If det A ≥ 0 for all A ∈ S(G), then every piece slope J of
G∘G has det J ≥ 0. Contrapositive: if some piece slope of F = G∘G has
det J < 0, then G has at least one slope with det > 0 and at least one with
det < 0 (in particular G is not orientation-uniform, and the factorization
crosses cones).

**Proof.** det(A_{c'}A_c) = det(A_{c'})·det(A_c) ≥ 0 as a product of
nonnegatives (Lemma A). For the contrapositive, a negative product has both
factors nonzero of opposite signs. ∎

**Machine corroboration.** G(x) = (x₁, x₂+|x₁|): S(G) = {[[1,0],[1,1]],
[[1,0],[−1,1]]}, both det 1; all far slopes of G∘G have det 1 (log L2).
The crossing-with-nonnegative-dets case: log L3 (all four far dets = 1,
two of them crossing pairs).

### 3.3 Lemma D (cone-crossing refutes the naive condition). PROVEN-locally + machine-evidenced.

**Statement.** "Every far slope of F = G∘G has det ≥ 0" is FALSE for general
ReLU G. Witness: G(x) = (x₁, |x₂|), realized exactly by the width-4
one-hidden-layer net W₁ = rows (1,0),(−1,0),(0,1),(0,−1), b = 0, W₂ = rows
(1,−1,0,0),(0,0,1,1) (note relu(t)+relu(−t) = |t|). Then G∘G = G
(idempotent), and on the far cone x₂ < 0 the slope is diag(1,−1) with
det = −1, factored as A₊A₋ where x lies in the x₂<0 piece and G(x) = (x₁,−x₂)
lies in the x₂>0 piece — a genuine cone-crossing (c₁ ≠ c₂).

**Machine evidence** (log L1): the width-4 net equals (x₁,|x₂|) on a 49-
point rational grid; idempotence exact on the grid (both representations);
far census {I (det 1), diag(1,−1) (det −1)} with the crossing pair
witnessed. **Consequence**: any determinant-based kill must restrict the
factor class (cf. Lemma F and its scope edge).

### 3.4 Lemma E (2-cycle trace pairing). PROVEN-locally + machine example.

**Statement.** Suppose far cones C₁, C₂ of the factorization are exchanged
by G's far action: for x far in C₁, G(x) is far in C₂, and for y far in C₂,
G(y) is far in C₁; G affine with slopes A₁, A₂ on the far parts of C₁, C₂.
Then F = G∘G has far slopes A₂A₁ (on C₁) and A₁A₂ (on C₂), so the two
slopes have EQUAL trace and determinant.

**Proof.** Chain rule on each cone; tr(A₂A₁) = tr(A₁A₂) is the cyclic
property of trace. ∎

**Machine example** (log L3): G(x) = Ax + v·relu(x₁), A = [[0,1],[−1,0]],
v = (−2,0) — a census-form one-hidden-layer net (pieces split by sign x₁,
slopes A and B = A+ve₁ᵀ, dets 1 and 1). Far census of G∘G: BB, AB, BA, AA
with tr(AB) = tr(BA) = −2 and all dets = 1; the crossing pairs ('+','−')
and ('−','+') are both realized; all four slopes validated by exact far
two-point differences. (This example simultaneously corroborates Lemma B
with genuine crossing.)

### 3.5 Lemma C (self-map case: where the rational-square-root test lives). PROVEN-locally (conditional).

**Statement.** If F = G∘G is affine with slope J on an unbounded region
whose far part G maps into a single piece on which G is affine with slope A,
and G maps that piece's far part back into the same region (both factors
the same piece), then J = A², det J = (det A)² ≥ 0, and over ℚ, J must pass
the 2×2 canonical-form rational-square-root test (the machinery the smoke
used, self-tested there incl. the derogatory case).

**Proof.** Direct chain rule. ∎

**Caution**: the hypothesis concerns G and is NOT derivable from F alone;
Lemma D's idempotent example shows far cones of F need not be self-mapped.
The smoke's square-root framing of its W₂ test implicitly assumed this; the
correct unconditional statement for its object is Lemma F (next).

### 3.6 Lemma F (width-2 in-family determinant obstruction). PROVEN-locally + machine-corroborated. THE MAIN REPAIR.

**Statement.** Let G(x) = W₂ relu(W₁x+b₁)+c with W₁, W₂ ∈ ℚ^{2×2}
(one-hidden-layer, width 2; arbitrary W₁ — the census form is W₁ = I).
Set Δ = det(W₁)·det(W₂). Then every piece slope J of G∘G satisfies

    det J = Δ² · ε,   ε ∈ {0, 1}   (a product of activity bits);

in particular det J ≥ 0, with det J > 0 iff both composition factors are
fully active. Consequently: **if a PWL F: ℝ²→ℝ² has ANY piece slope with
det < 0, then F is not the square of any width-2 one-hidden-layer ReLU
net.**

**Proof.** The slope of G on any activity region is W₂DW₁ with D = diag of
ReLU derivatives (entries 0/1); det(W₂DW₁) = det W₂ · det D · det W₁ =
Δ·(d₁d₂) ∈ {0, Δ}. By Lemma A every piece slope of G∘G is a product of two
such slopes; its determinant is the product of two elements of {0, Δ},
i.e. 0 or Δ². ∎

**Why cone-crossing cannot evade it in-family**: the evasion of Lemma B's
hypothesis requires sign-mixed S(G); in the width-2 family S(G) ⊆
{W₂DW₁} has all determinants in {0, Δ} — one sign class. The 0/1 structure
of the activity diagonals, not continuity, is what closes the loophole.

**Machine corroboration** (log L4): 400 random width-2 nets (general W₁),
1807 validated far slopes of G∘G, zero violations of det ∈ {0, Δ²}.

### 3.7 Scope edge: width ≥ 3 evades. Machine-evidenced (constructed exact example).

For width k ≥ 3, det(W₂DW₁) = Σ_{i<j} d_i d_j det(W₂[:,{i,j}])·det(W₁[{i,j},:])
(Cauchy–Binet) is a signed sum — sign-mixing is possible. **Explicit
witness** (log L5; found in 2 trials, validated): W₁ = [[2,−2],[0,1],[−2,2]],
b₁ = (1,1,1), W₂ = [[1,2,2],[−2,2,−2]], c = (−1,0); G∘G has a far slope
with det = −192 (pattern d₁ = (0,1,1), d₂ = (1,1,0)). Hence Lemma F's
conclusion fails at width 3, and any prereg negative result must state its
factor class ("width-2 one-hidden-layer" vs "any ReLU net" vs "any PWL
map" — three genuinely different claims, all three evadable except the
first: Lemma F).

## 4. Task 2(iii) — cohort consequences (machine-evidenced, subsample of 3)

Setup: nets rand02/11/25 reloaded FIRST-HAND via the frozen LCG loader
(`exp-028 run_fc1.py::random_net`), params asserted equal to the smoke's
recorded values. Far censuses exact (§1); every slope validated by exact
far-point two-point differences. Full data in the JSON.

### 4.1 The H-object (what the smoke actually tested)

H = W₂relu(x+b₁)+b₂ has far slopes {W₂D : D realized}, dets in {0, det W₂};
the all-active far cone (direction v > 0) is always realized, so W₂ with
det < 0 is always a far slope of H. det W₂ = −29/9, −8/9, −37/18 < 0 on the
three nets (matches the smoke). By **Lemma F**: **H is not the square of
any width-2 one-hidden-layer net — 3/3 on the subsample.** This is the
correct, unconditional statement of what the smoke's det test proved: the
smoke's own framing (rational square root of W₂) was the weaker Lemma C
reading requiring a self-map hypothesis; the width-2-family reading needs
none. (The smoke's application of the test to f, and its choice of W₂ as
"nearest well-typed object" for the LIFT question, were both wrong — see
4.2.)

### 4.2 The lift objects F_h (the correctly-typed battery)

For a lift, EVERY piece slope (far or near) has det = det(W₃)·det(W₂)·(bits)
∈ {0, det(W₃)det(W₂)} (same multiplicativity; W₃ = [outw; h-row]). So the
sign census reduces to: is det(W₃)det(W₂) < 0, and is a nonzero-det slope
REALIZED? The latter requires the fully-active region
{u > 0 : W₂u + b₂ > 0} to be nonempty (u = x+b₁).

| net | det W₂ | fully-active region | h = x₁ | h = x₂ | h = x₁+x₂ |
|-----|--------|--------------------|--------|--------|-----------|
| rand02 | −29/9 | nonempty (witness u = (1/6, 19/3)) | det W₃ = 3/2 → product < 0: **KILL** (realized far slope J = [[−11/12,−119/36],[−1,5/3]], det −29/6; row 0 = f's recorded far slope ✓) | det W₃ = −11/6 → product > 0: inconclusive (realized det 319/54 > 0) | det W₃ = −1/3: inconclusive (29/27 > 0) |
| rand11 | −8/9 | **EMPTY** (row 0 of W₂ = (−4/3,−2/3), b₂₀ = −4/3: (W₂u+b₂)₀ < 0 ∀u ≥ 0) | all dets 0: inconclusive | all dets 0 | all dets 0 |
| rand25 | −37/18 | **EMPTY** (row 1 of W₂ = (−3/2,−1/6), b₂₁ = −1/6) | all dets 0 | all dets 0 | all dets 0 |

Machine facts: (i) all realized lift far slopes enumerated exactly —
rand02's nonzero-det slopes are exactly the all-active ones; rand11/rand25
lifts have ALL far slopes singular; (ii) **W₂ itself is a far slope of NO
lift on no net** — the smoke's test matrix was not any correctly-typed
object for the lift question; (iii) the hand infeasibility proofs for the
empty fully-active regions are 2-line sign arguments (recorded above),
which moreover prove every CELL slope of every lift is singular — so the
sign battery is inconclusive for rand11/rand25 at every level, for every
linear lift.

**Honest tally for the lifts: 1 kill (rand02, h = x₁) / 8 inconclusive.**
The smoke's "3/3 fail" belongs to the H-object, not to the lifts.

### 4.3 Under which re-typing is det(W₂) < 0 a genuine obstruction?

- Re-typing (a)/(b) with the **in-family width-2 factor class**: the
  correctly-typed objects are H (kill 3/3) and the lifts (kill 1/9); det W₂
  < 0 is the kill CONDITION for H (since W₂ is H's all-active far slope)
  but NOT a condition on the lifts at all (their slopes are W₃D₂W₂D₁).
- Re-typing (a)/(b) with **general PWL or width ≥ 3 G**: no determinant
  obstruction of any kind survives (Lemma D, width-3 witness); only the
  sign-mixing forcing of Lemma B and the wall conditions remain.
- Re-typing (c): the determinant question does not type-check (1×2 slopes).

## 5. Machine-check engine notes (for the prereg's independent re-derivation)

Two scratch bugs were found and fixed during development, recorded here
per the smoke-report convention: (1) the arc-midpoint enumerator's
primitive-direction helper canonicalized orientation, collapsing antipodal
boundary directions and losing arcs — fixed by preserving orientation and
adding ±d explicitly; (2) the first draft skipped far patterns with
vanishing leading coefficients instead of resolving them via the forced
constant (the M011 silence-channel rule) — fixed, and a self-test
hand-computes a forced-activity case. A third design error was caught by
the self-tests: the initial width-4 realization of (x₁,|x₂|) used
relu−relu(−·) = id instead of relu+relu(−·) = |·| (the self-test grid caught
it). Self-tests now cover: hand-computed far censuses (2 nets), the forced-
activity resolution, and every far slope is validated by an exact two-point
difference at a far point with confirmed preactivation signs.

## 6. Registered-design queue (for the orchestrator's prereg planning)

1. 28-net H-object census (Lemma F kills) — seconds scale, reuses this
   scratch engine or the frozen machinery.
2. 28-net × 3-lift far-slope census + the fully-active-region feasibility
   decision (needs an exact 2D strict-LP or the per-row hand rule automated).
3. Cell-level (not just far) sign census for the lifts via the frozen cell
   machinery (light extraction as in the smoke) — the machinery's certified
   wall set makes this a genuine battery leg.
4. The N1/N2 algebraic battery legs (wall-preimage line matching; slope
   factorization through a single unknown (W₁,W₂)) — design needed.
5. Lemma C square-root tests on the positive-dets inconclusive lifts
   (rand02 h = x₂, x₁+x₂) under an explicitly registered self-map
   hypothesis.
6. Second-hand verification of Lemmas A–F as written in §3 (they are
   routine but MUST be verified before any promotion; Lemma F is the
   promotion candidate).
7. The parity question: is there ANY proven wall-halving condition under
   the repaired reading? (The smoke's class-union halving is demoted to
   proxy; odd-W is not a theorem.)

## 7. Provenance

- Context records read first-hand: hypotheses/H013-iterative-root-
  factorization.md (all dated layers), audits/scratch-w2-smoke/
  W2-SMOKE-REPORT-2026-11-21.md (§H013 + method notes), math/notes/M010,
  M011 (four-class vocabulary + scope flags), GOAL.md §18/§27/§28.
- Machinery reused unmodified: exp-028 loader (importlib pattern of the
  smoke). All other engines are new scratch, self-tested (§5).
- No frozen record, hypothesis file, knowledge file, or STATE.md was
  touched by this lane. This file and its siblings are scratch artifacts
  for orchestrator review only.

---

**[DATED CORRECTIONS LAYER 2026-11-21 — λ84 second hand ACCEPTED
(audits/critique-l84-h013-lemma-f.md; 161-check independent battery
re-run first-hand at adjudication: 161/161, 5.12 s); adjudicated by
the orchestrator after first-hand re-verification of every catch.
No machine value in this analysis changes; no verdict changes.]**

**A1 (Lemma A, §3.1 proof):** the written proof's "finitely many,
covering ℝ²" is FALSE (the R(c,c') cover ℝ² ∖ (walls(G) ∪
G⁻¹(walls(G)))) and the degenerate constant-piece→wall case is
unhandled — both as λ84 states. The λ84 repair text is adopted WITH
ONE FURTHER CASE THE REPAIR ITSELF MISSED (the orchestrator's
meta-catch, verified by hand with an in-family instance): for a
NON-CONSTANT rank-1 piece whose image line lies ALONG a wall —
realizable in-family, e.g. W₂ = [[1,5],[0,1]], b₁ = (0,2),
c = (7,−2), whose D = e₀ piece maps onto {y₁ = −2} = wall 1 (the
conditions (W₁W₂)_{k,j} = 0-type; census form: (W₂)_{k,j} = 0 ∧
c_k = −b₁_k) — the preimage of that wall under the piece map is
the WHOLE 2D piece, not a segment, and G∘G develops 2D STRIP
pieces that meet NO full-dim R(c,c'). The statement survives: on
each strip the slope is A_{c'}A_i with A_{c'} the CLOSED-cell
pattern slope (G affine on closed cell closures; the
identically-zero-preact strata assigned bit 0, relu(0) = 0) —
still a product of two piece slopes of G. FINAL Lemma A proof
outline: (Case 1a) non-degenerate pieces — preimages are
lines/segments, complement open dense, slopes A_{c'}A_c on
full-dim R(c,c'); (Case 1b) rank-1 image-along-wall pieces —
strips, closed-cell pattern slopes A_{c'}A_i; (Case 2) constant
pieces — slope 0 = A_{c'}·A_P with A_P = 0 ∈ S(G). ∎

**F1 (§3.6 lines 184–185):** "det J > 0 iff both composition
factors are fully active" is FALSE at Δ = 0 (both fully active
still give det J = Δ² = 0). Correct statement: if Δ ≠ 0, det J > 0
iff both factors fully active; if Δ = 0 EVERY piece slope of G∘G
is singular. The obstruction claim ("any F with a det < 0 piece
slope is not such a square") needs NO nonempty-fully-active
hypothesis — that hypothesis is needed only when APPLYING the
battery to a given net, not for the lemma. (The folded amendment in
H013 omits the iff and is already clean.)

**E1 (§3.4 line 154):** the Lemma E example is NOT census-form —
a width-2 one-hidden-layer net has at most ONE rank-2 slope (any
D ≠ I zeroes a column of W₂DW₁ ⇒ rank ≤ 1), while the example's A
and B = A + ve₁ᵀ are both rank 2. It IS a genuine width-4
one-hidden-layer realization (relu(t)+relu(−t) = |t|
decomposition; machine-verified by λ84 on a 49-point exact grid —
the lane's L3 check used only the abstract two-piece evaluator).
Lemma E is unaffected (it is about general PWL G).

**D1 (§1 lines 17–18):** the literal "far cone" definition admits
unbounded regions with 1D (ray) recession cones (strips) that the
arc enumeration does not cover (concrete instance: the rand11
h=x₁ lift is constant on the strip {x₁ < −1/3, −1/3 < x₂ < 13/6}).
Intended reading, to be used everywhere: a far cone is an
unbounded region whose recession cone is 2D; the enumeration covers
exactly these. No sign verdict is affected: slope determinants are
pattern-determined (det ∈ {0, det W₃ det W₂} for ANY realized
pattern, strip or not), and the kill logic is piece-level (see the
S2 layer in the H013 record).

**Machine-battery notes adopted (λ84 §ii):** the enumeration is
confirmed genuinely exhaustive (arc partition), validations do
what the log claims; the L4 zero-suppression gap (first column of
W₁/W₂ never samples zero — singular nets covered only via
proportional rows) is real and CLOSED by λ84's independent battery
(173/600 singular-Δ nets, 0 violations); cosmetic items (dead code
line 134, the S1 self-test docstring, timing drift) recorded, not
blocking.
