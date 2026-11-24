# H013 — Iterative-root factorization: a net as an exact iterate of a shallower map

Status: **embryonic** (exploratory per GOAL.md §18 — not a research
result). PROMOTED at the orchestrator's wave-2 adversarial filter,
2026-11-21 (from creative worker wave 2, candidate W2-A;
audits/creative-wave2-2026-11-21.md — first-hand read; the §29 scan
below is worker-grade and PROVISIONAL — first-hand re-audit required
before any FINDING-level claim, rules 15–17).
Provenance: creative worker wave 2 (user-directive §28 quota).
Family: **dynamical-systems / algebraic (semigroup factorization)**
— outside the exact-representation family.

## Central insight

Treat f not as a region/arrangement object but as an element of the
semigroup of PWL self-maps of the certified box, and ask the
factorization question: does a shallower (half-depth) weight-tied
net g exist with g∘g = f exactly (an iterative square; generally
g^∘K = f)? The representation is the factorization witness (g, K).
When it exists, description size drops ~1/K with evaluation cost
neutral. Even when it never exists, the NEGATIVE structure is a
boundary-theory object in the M010/M011 playbook: forced signatures
of iterates (necessary wall-arrangement conditions) are plausible
theorems — e.g., what must f's four-class wall census look like if
f = g∘g with g in the same architecture family?

## Legs (priority order)

1. **Boundary theory (the honest likely leg):** census of which
   functions are exact iterates + necessary-condition theorems.
2. **Storage (pocket-scoped only):** bytes(g) vs bytes(f) = ~1/K
   for verified factors g.

## Cheapest falsifiable probe (seconds-scale, machinery-only)

Necessary-condition battery per cohort net, exact, no solving:
(a) wall-set self-similarity signature — f's certified wall set
must decompose into "half-generation" classes closed under the
g-image (combinatorial check on ≤17 walls); (b) slope-algebra
condition — every cell-slope J of f must factor through a ≤4-slope
set; weakest form: the far-field affine slope A admits a
ReLU-compatible rational square root (exact 2×2 canonical-form
test). Kill condition: all 28 nets fail the battery in seconds →
the storage leg is dead at cohort scale; only the boundary leg
remains (which must then produce a theorem or park).

## §29 scan (worker-grade, PROVISIONAL — re-audit before claims)

- Iterative square roots of functions (ETDS 2022, arXiv:2105.02171)
  — non-existence characterizations for general self-maps; set-
  theoretic, no architecture/PWL constraint. DELTA: unclaimed for
  ReLU-net families.
- Iterated Narrow Networks (arXiv:2611.02840, Nov 2026) — CONSTRUCTS
  weight-tied iterates for verification; never the inverse problem.
- Looped/weight-tided transformer line (arXiv:2610.24135;
  arXiv:2608.26556) — training-time looping; not exact factorization
  of a fixed net.
- Fixed points of iterated PWL nets (arXiv:2405.09878) — forward
  dynamics, no factorization.
- Neural ODE (Chen et al. 2018) — continuous-time limit; no discrete
  iterate identity.
Verdict: **scoped-novel at scan level** — the given-net exact
factorization question is unclaimed in every located neighbor.

## Not a rehash

No H-record or dead line touches composition factorization; the
K≤2/K≤3 census is sum-of-atoms, not composition-of-maps.

## Honesty line

Fastest falsification: the battery kills all 28 cohort nets in
seconds. Second falsifier: even when roots exist, bytes(g) ≥
bytes(f) (per-layer wall complexity of g). A falsifier firing is a
result, recorded with equal prominence.

**[DATED SCAN AMENDMENT 2026-11-21 (wave-2 novelty re-auditor —
SCAN-CONFIRMED; first-hand spot-check by the orchestrator;
report audits/novelty-reaudit-wave2-2026-11-21.md):** all six
citations verified accurate; fresh hunts (functional square
roots, semigroup/composition factorization, loop-folding, depth
halving) found nothing claiming given-net exact iterate
factorization. One nit folded: the ETDS reference's venue-year
conflation — cite as the interval-map iterative-roots literature
(arXiv:2105.02171 and predecessors), not a single 2022 result.
The scan is now first-hand-verified for FINDING-level use
(rules 15–17).]

**[DATED SMOKE NOTE 2026-11-21 (W2 probe-smoke worker — EXPLORATORY;
report audits/scratch-w2-smoke/): DESIGN CATCH on this record's
battery.** Leg (b) as proposed is ILL-TYPED: a [2,2,2,1] net is
ℝ² → ℝ, so g∘g = f cannot type-check for any g — the iterative-
square question needs a re-typed object (e.g. an ℝ² → ℝ² LIFT
completion F = (f, h), or general vector-output nets). The
nearest well-typed 2×2 object is the W2 matrix: its rational
square-root test (canonical-form, self-tested incl. the
derogatory case) fails on all three subsample nets via NEGATIVE
DETERMINANTS — det(B²) = det(B)² ≥ 0 kills the same-cone reading.
Wall-set leg (a) ran as typed: wall censuses stay within the four
M010 classes; odd-W nets (rand02 W=7, rand11 W=3) admit NO
wall-set halving; rand25 (W=4) does. The boundary-theory leg is
now the record's primary leg; a design-repair lane is in flight
(re-typed battery + the determinant-obstruction lemma with full
cone-crossing case analysis — products A₂A₁ of two slopes of g
can have either det sign, so the naive det ≥ 0 condition does
NOT extend across cones; the lemma needs care before any claim).]

**[DATED AMENDMENT 2026-11-21 — H013 DESIGN-REPAIR (lane sessionID
ses_e02592545ffetKvqrGiY6rdEv6; the text below is the lane's
AMENDMENT-DRAFT appended after ORCHESTRATOR REVIEW: Lemma F's proof
re-derived BY HAND by the orchestrator — det(W₂DW₁) = Δ·d₁d₂ ∈ {0, Δ}
with D a 0/1 activity diagonal, and composition multiplies two such
determinants, so det J ∈ {0, Δ²} ≥ 0 — sound; the FULL machine
battery re-run FIRST-HAND by the orchestrator (6.99 s: L4 = 400
random width-2 nets, 1807 validated far slopes, 0 violations; L5 =
the width-3 evasion witness det = −192 reproduced; H-kill 3/3
reproduced; rand02 lift h = x₁ KILL reproduced; rand11/rand25
empty-fully-active-region infeasibility proofs reproduced). Proof
statuses below remain PROVEN-locally / machine-evidenced until the
λ84 second hand verifies them; the demotion of the smoke's odd-W
halving proxy is ACCEPTED (no proven force under the repaired
reading).]**

## 1. Re-typed battery (replacing leg (b) as written)

The smoke's catch stands: a [2,2,2,1] net is ℝ²→ℝ, so g∘g = f
cannot type-check. Re-typing ranking (full case analysis:
audits/scratch-h013-repair/H013-REPAIR-CASE-ANALYSIS.md):

**(a) LIFT completion — PRIMARY.** F = (f, h): ℝ²→ℝ² with affine h
∈ {x₁, x₂, x₁+x₂, …}: with h linear, F is ITSELF a [2,2,2,2]
census-form net (W₃ = rows (outw, h-weights)), same W₁ = I, b₁,
W₂, b₂ — the factor question "F = G∘G for a half-depth G" is
well-typed, stays inside the architecture family, and preserves
the storage motivation (bytes(G) vs bytes(F) ≈ 1/K with
f = π₁∘G∘G). The lift leaves the wall set intact (N0), so the
smoke's leg (a) wall census transfers verbatim.
**(b) General [2,2,2,2] vector-output nets — scoped variant**
(no cohort exists today; a kill at this level would be a
family-level theorem; exp-024 substrate would be the natural
source if ever needed).
**(c) Diagonal readout f = π∘G∘G — weakest; the EVASION LIMIT**
(under it the determinant question does not even type-check).

## 2. The determinant obstruction, corrected

The naive "det(B²) ≥ 0 kills factorization" does NOT extend across
cones in general — the smoke note's warning is CORRECT and now
machine-confirmed:

- **Lemma A (slope factorization)** — every piece slope of G∘G is
  a product A_{c₂}A_{c₁} of two slopes of G. PROVEN-locally.
- **Lemma B (sign closure)** — all slopes of G det ≥ 0 ⇒ all
  slopes of G∘G det ≥ 0; contrapositive: a negative-det slope of
  F = G∘G forces G to be SIGN-MIXED. PROVEN-locally.
- **Lemma D (cone-crossing REFUTES the naive condition)** —
  G(x) = (x₁,|x₂|) is a width-4 one-hidden-layer ReLU net with
  G∘G = G (idempotent) whose far slope on x₂<0 is diag(1,−1),
  det = −1, a genuine crossing. So det < 0 obstructs NOTHING for
  unrestricted G. PROVEN-locally + machine-evidenced (exact).
- **Lemma E (2-cycle trace pairing)** — if G's far action
  exchanges two far cones cyclically, the two induced far slopes
  are AB and BA, hence equal trace and determinant. PROVEN-locally
  + machine example.
- **Lemma C (same-cone special case)** — if both composition
  factors are the SAME piece of G, then J = A², det J ≥ 0, and over
  ℚ the 2×2 canonical-form rational-square-root test applies.
  Valid ONLY under this hypothesis, which is not derivable from F
  alone. PROVEN-locally (conditional). [This is where the smoke's
  square-root test lives.]
- **Lemma F (width-2 in-family determinant obstruction) — the
  repair's main positive piece.** If G is a one-hidden-layer
  width-2 ReLU map G(x) = W₂ relu(W₁x+b₁)+c (arbitrary 2×2 W₁;
  census form is W₁ = I), then every piece slope J of G∘G
  satisfies **det J = Δ²·ε with Δ = det(W₁)·det(W₂) and
  ε ∈ {0,1}**; in particular det J ≥ 0. Proof: slopes of G are
  W₂DW₁ with D a 0/1 diagonal (det = Δ·d₁d₂ ∈ {0,Δ}); compose via
  Lemma A. **Hence: any PWL F: ℝ²→ℝ² with ANY piece slope of
  det < 0 is not the square of any width-2 one-hidden-layer ReLU
  net — cone-crossing CANNOT evade this within the family (the
  0/1 activity diagonals force all factor dets to share the sign
  of Δ).** PROVEN-locally + machine-corroborated (L4: 400 random
  width-2 nets, 1807 validated far slopes, zero violations of
  det ∈ {0, Δ²}).
- **Scope edge (essential honesty)**: Lemma F is genuinely
  width-2-scoped. At width ≥ 3, Cauchy–Binet makes det(W₂DW₁) a
  signed sum over unit pairs and the obstruction evaporates —
  machine-evidenced by an EXPLICIT width-3 witness (G∘G far slope
  det = −192; exact matrices in the scratch JSON). Any prereg
  negative result must scope its factor class: "no width-2
  one-hidden-layer G" ≠ "no ReLU G" ≠ "no PWL G".

## 3. Corrected necessary conditions (the re-typed battery)

On F (any reading, F: ℝ²→ℝ² PWL), for F = G∘G:
- **(N0) Lift invariance**: walls(F_h) = walls(f) for affine h.
  PROVEN-locally (trivial).
- **(N1) Wall containment**: walls(F) ⊆ walls(G) ∪ G⁻¹(walls(G));
  for width-2 G, walls(G) ≤ 2 lines and each preimage segment lies
  on a line from a ≤ 4-element normal set per wall — the M010
  four-class census then CONSTRAINS candidate G algebraically.
  Registered design (needs candidate G), not yet seconds-scale.
- **(N2) Slope factorization** (Lemma A): every far slope of F
  factors through two slopes of G; in-family, through
  {W₂DW₁}×{W₂D'W₁} with a single unknown (W₁, W₂) — a strong
  algebraic battery leg (registered design).
- **(N3) Sign** (Lemmas B/F): in-family (width-2 G): det ≥ 0 on
  EVERY piece slope of F, far or near — machine-checkable in
  seconds via the frozen cell machinery. General G: only Lemma
  B's sign-mixing forcing.
- **(N4) Same-cone special case** (Lemma C): rational-square-root
  test, valid only under a registered self-map hypothesis.
- **(N5) Trace pairing** (Lemma E) in the 2-cycle case.
- **DEMOTED**: the smoke's odd-W "class-union halving" proxy has
  NO proven force under the repaired reading (preimage walls need
  not halve); kept as proxy only.

## 4. Cohort consequences (machine-evidenced, subsample rand02/11/25)

- **The H-object (what the smoke actually tested)**: H =
  W₂relu(x+b₁)+b₂ has far slopes {W₂D : D realized} with dets in
  {0, det W₂}; the all-active far cone is always realized, so
  W₂ with det < 0 is always a far slope of H. det W₂ = −29/9,
  −8/9, −37/18 < 0 on the three nets. By **Lemma F: H is not the
  square of any width-2 one-hidden-layer net — 3/3 on the
  subsample, UNCONDITIONALLY** (stronger than the smoke's
  square-root framing, which was the same-cone Lemma C reading).
- **Lifts**: W₂ is a far slope of NO lift (lift slopes are
  W₃D₂W₂D₁ — W₂ alone never appears), so the smoke's det test
  does NOT obstruct lift factorization. Honest lift tally:
  **1 KILL (rand02, h = x₁ — negative-det far slope realized) /
  8 inconclusive**; rand11 and rand25 have PROVABLY EMPTY
  fully-active regions (row-of-W₂/b₂ sign proofs), so every lift
  slope of those nets is singular (det = 0) and the sign battery
  is inconclusive at every level.

**[DATED VERIFICATION LAYER 2026-11-21 — λ84 ACCEPT (second hand;
audits/critique-l84-h013-lemma-f.md; its 161-check independent
battery re-run first-hand at adjudication: 161/161, 5.12 s). The
orchestrator re-verified every catch by hand, INCLUDING one
meta-catch on the second hand: λ84's Lemma-A repair text itself
missed the rank-1 image-along-wall sub-case (realizable in-family;
strips meeting no full-dim R(c,c')) — closed by the closed-cell
pattern argument; full dated corrections in
audits/scratch-h013-repair/H013-REPAIR-CASE-ANALYSIS.md.lemma
record. OUTCOMES:]**

1. **Lemma F PROMOTED TO PROVEN** (durable record
   math/notes/M012-width2-determinant-obstruction-squares.md; map
   entry in knowledge/map.md). Three hands: the repair lane's
   proof, the orchestrator's hand re-derivation, and λ84's
   self-contained proof (independently hand-verified by the
   orchestrator at adjudication — the constant-pattern-region
   refinement with the zero-preact convention, which handles the
   degenerate constant-piece case uniformly); machine-corroborated
   twice (L4: 400 nets / 1807 far slopes / 0 violations; λ84: 600
   nets / 2516 far slopes incl. 173 singular-Δ / 0 violations).
2. **W1 correction to this record's §4 (supersedes the over-general
   parenthetical):** "W₂ alone never appears" is FALSE as a general
   claim — any net with outw = (1,0) lifted with h = x₂ (or
   outw = (0,1) with h = x₁) has W₃ = I, hence all-active lift slope
   W₂ itself (runnable counterexample machine-realized by λ84 on
   rand02's W₂ with det −29/9). The cohort fact stands
   machine-checked: on the subsample's 9 (net, lift) combinations
   W₂ is a far slope of NO lift (λ84 reproduced; the exception
   never occurs there). The smoke's det test therefore does not
   obstruct THESE cohort lifts — but could be the right matrix for a
   W₃ = I lift.
3. **S1 (strengthening, verified by hand by the orchestrator +
   λ84 corroboration 60 nets / 155 slopes / 0 violations):** the
   determinant obstruction is DEPTH-AGNOSTIC — every piece slope of
   a width-2 ALL-SQUARE-layer ReLU net (any depth) has
   det ∈ {0, ∏ det W_i} (one sign class; the 0/1 diagonals, not the
   depth, close the Cauchy–Binet loophole), so squares have
   det ∈ {0, (∏ det W_i)²} ≥ 0. The H-kill (3/3) and the rand02
   h = x₁ lift-kill now ALSO exclude census-form [2,2,2,2] factors
   — the kills are STRONGER than claimed.
4. **S2 (strengthening, verified by hand by the orchestrator):**
   the Tier-1 lift kill is EXACTLY decidable at the piece level:
   a negative-det piece slope exists ⟺ det(W₃)det(W₂) < 0 AND the
   fully-active region {u > 0 : W₂u + b₂ > 0} is nonempty (a
   bounded-but-nonempty region kills at the piece level even when
   the far census reads all-zero). The future prereg's battery uses
   this (the C3-style exact feasibility decision + the det sign IS
   the Tier-1 verdict; the far census becomes optional
   corroboration). The 8 inconclusive subsample verdicts are
   correct at the piece level (rand02's other lifts have positive
   det product; rand11/25 have every CELL slope singular by the
   row-sign proofs).
5. **Lemmas A–E statuses:** B, C, D, E VERIFIED by λ84's from-scratch
   derivations (C's ℚ 2×2 square-root characterization re-derived
   from first principles + 5008 cross-checks; D's width-4 realization
   machine-confirmed; E's values byte-identical). A: statement TRUE,
   written proof REPAIRED (dated corrections layer — the false cover
   claim, the constant-piece case, and the orchestrator's rank-1
   sub-case all closed). AM1: the draft-only "per Lemma F"
   mis-attribution never entered this record's fold (verified).
6. **SMOKE-REC (dated note, also at the smoke report):** the smoke's
   recorded 1×2 "far-field slopes" are the ALGEBRAIC all-active rows
   outw·W₂ with no realization check — realized only for rand02;
   for rand11/rand25 the all-active rows are UNREALIZABLE (the
   emptiness proofs). Nothing registered rests on them.

**[DATED RESULTS LAYER 2026-11-21 — exp-052 (the Tier-1 census)
landed, λ88 ACCEPT (D020): the E branch (OBSTRUCTION-BITES) fired —
κ = 39/84 certified kills, 4× the frozen bar (κ ≥ 9; the subsample
extrapolation 9.3 badly underestimated the 46% cohort kill rate).
Verdicts: 39 KILL / 37 INCONCLUSIVE-POSITIVE / 8
INCONCLUSIVE-EMPTY / 0 SINGULAR. Regions: 22 NONEMPTY (verified
witnesses) / 6 EMPTY (row-sign ×4: rand11/14/15/25; FM
1D-contraction ×2: rand04/rand18). H-object secondary census: τ =
11/28 nets with det(W₂) < 0 — eleven unconditional M012
theorem-instances. 0.008 s cohort compute; 74/74 battery-first;
clean launch (the first census of the wave without an attempt-1
crash). Second hand λ88: structurally disjoint ℚ[ε] infinitesimal
FM engine, 715/715 verifier checks re-run first-hand by the
orchestrator; all 84 verdicts + certificates independently
reproduced; the 16-pattern piece-slope sweep confirms no hidden
negative pieces; CATCH-1 (an orchestrator prose typo) erratum'd.
**Per the frozen §6-E consequence: Tier 1 is a REGISTERED BATTERY
LEG; the factorization QUESTION REMAINS OPEN** (the one-sidedness
law binds: a KILL excludes factorization in-family; an
INCONCLUSIVE excludes nothing — the 45 inconclusive combos are
not evidence of squares). Follow-ups need their own preregs: the
general-affine-h lift family, the N1/N2 boundary legs, K ≥ 3
iterative roots (all outside M012's scope flags). The §29 status
stays worker-grade.]**
