# M004 — The shallow canonical form on B (canonical PWL
# decomposition, minimal width, the E-pair corollary, and
# box-completeness of the move set)

Written 2026-11-16 after exp-010 (all mechanically verified there;
exact arithmetic). Scope: shallow nets f = Σⱼ wⱼσ(uⱼ) + C on the
box B = [−2,2]². The construction and proofs are dimension-generic;
the mechanical verification is d = 2, width ≤ 3 (grid width 2 + hand
instances to width 3).

## 1. The canonical decomposition theorem

**Theorem 1 (canonical PWL decomposition on B; exp-010 Claim K).**
For every shallow net N there is an exactly computable key
  KEY(N) = (Klist, g, c),
where Klist is a sorted list of pairs ((a, β), J) (a ∈ Z² primitive
with first nonzero entry positive, β ∈ Q, J ∈ Q∖{0}) and (g, c) ∈
Q²×Q, such that for all shallow nets N, N′:
  **KEY(N) = KEY(N′) ⟺ f_N = f_N′ on B.**
Concretely f_N = g·x + c + Σ_{((a,β),J) ∈ Klist} J·σ(a·x + β) on B.

**Construction.** Per unit j (weight wⱼ, form uⱼ = aⱼ·x + βⱼ;
wⱼ = 0 rows dropped):
1. Crossing test: uⱼ is CROSSING iff min_B uⱼ < 0 < max_B uⱼ
   (extrema at box corners, exact). Non-crossing units
   (affine-live: u > 0 on B; dead: u < 0 on B; constant: a = 0)
   never fire a kink on B and contribute only to the residual.
2. Primitive canonicalization: (aⱼ, βⱼ) ↦ t = (a′, β′) with a′
   integral primitive, first-nonzero entry positive, and signed
   scale λⱼ with uⱼ = λⱼ·t.
3. Jump formula: unit j contributes the kink Jⱼ = wⱼ·|λⱼ| in the
   t-coordinate, plus (iff λⱼ < 0) the affine remainder wⱼλⱼt.
   [λ > 0: wσ(λt) = wλσ(t) by positive homogeneity. λ < 0:
   σ(λt) = (−λ)σ(−t) and σ(−t) = σ(t) − t, so wσ(λt) =
   (−wλ)σ(t) + wλt; both cases give coefficient wⱼ|λⱼ| on σ(t).]
4. Group by hyperplane: J(H) = Σⱼ∈H Jⱼ. H is FUNCTIONAL iff
   crossing and J(H) ≠ 0. (Crossing groups with J(H) = 0
   contribute affine pieces only — e.g. σ(t) − σ(−t) = t.)
5. Residual: A = f_N − Σ_{functional H} J(H)σ(t_H), affine on B
   (every kink cancelled by construction); fit exactly at three
   points: g = ∇A, c = A(0).

**Proof of ⟸.** Both nets equal g·x + c + Σ Jσ(t_H) on B, which
the key determines. ∎

**Proof of ⟹.** Let f = f_N = f_N′ on B. (i) The non-affineness
locus of f|_B is exactly the union of the functional kink
hyperplanes of either key: a crossing unit with J(H) ≠ 0 creates a
gradient jump across H ∩ B (positive-measure on both sides), and
no other structure in Σwσ(u) can create non-affineness on B
(non-crossing units are affine on B; cancelled groups are affine:
their σ-sum has zero jump at every point of H). So the functional
hyperplane SETS coincide. (ii) The jump of f across a functional H
in the canonical t-coordinate is J(H) — determined by f. (iii) The
residual A = f − Σ Jσ(t_H) is then determined by f. ∎ (Standard
PWL geometry; mechanically stress-tested in exp-010 P-2a/P-2b:
2076/2076 within-key sampled-equal, 1206/1206 collision pairs
key-different.)

## 2. Canonical and minimal realizations

**Canonical form.** Units: one σ(t_H)·J(H) per functional H; plus
if g ≠ 0 one affine unit σ(g·x + (2‖g‖₁+1))·1 (kink box-external
by construction: |g·x| ≤ 2‖g‖₁ < 2‖g‖₁+1 on B); C = c −
(2‖g‖₁+1) if g ≠ 0, else c. Unique per function class; equals the
key as a net. Verified: 3280/3280 grid nets ≡_B their canonical
form (exp-010 P-1).

**Minimized form (corrected mid-exp-010; see §4).** A kink unit
flipped (t ↦ −t, weight J unchanged) keeps its jump J = w|λ| and
adds the affine remainder −Jt. So a subset S of kink units covers
the residual gradient g iff
  Σ_{i∈S} Jᵢaᵢ = −g,   with C = c + Σ_{i∈S} Jᵢβᵢ.
Choose S deterministically (first in (size, lexicographic) order);
add the affine unit only when no S works. Verified: 3280/3280 ≡_B
originals (exp-010 P-1b); the flip recovers e.g. {σ(x₁), σ(−x₂)}
from its own key exactly.

**Theorem 2 (exact minimal width; corrected statement).** The
minimal width of any shallow representation of f on B is
  **width_min(f) = #functional(f) + [g ∉ flip-span],**
where flip-span = {Σ_{i∈S} (−Jᵢaᵢ) : S ⊆ functional kinks}
(equivalently: −g is or is not a signed subset sum of the kink
normals weighted by jumps; the flip condition in the exp-010 code is
∃S ⊆ functionals with Σ_{i∈S} Jᵢaᵢ = −g).

[Erratum E-M004-1 (2026-11-18, self-caught during exp-019
registration while hand-deriving d=3 width instances): the
displayed set originally read {Σ_{i∈S} Jᵢaᵢ} — sign-slipped
relative to the exp-010 code semantics (target −g, verified
3280/3280 there) and to this proof's own Σ_{flipped} −Jᵢtᵢ
remainders. The two displays differ as sets (e.g. one kink with
J = 1, a = e₁ spans {0, e₁} vs {0, −e₁}); the gloss "signed
subset sum" carries the intended meaning and every exp-010
mechanical result is unaffected — the operative condition was
always the code's.]
*Proof.* Lower bound: each functional hyperplane needs a distinct
unit (units have one hyperplane each; a unit whose hyperplane is
not functional contributes no kink; extra units on a functional H
would change J(H)); if g ∉ flip-span, the kink units' combined
affine remainders (confined to the flip-span: any orientation
assignment contributes Σ_{flipped} −Jᵢtᵢ) cannot cover g, so at
least one further unit is needed — dead/constant units contribute
nothing, affine-live units are exactly the affine carriers.
Upper bound: the minimized form achieves it. ∎

**Erratum (recorded honestly).** The exp-010 pre-registration
stated a stronger, WRONG minimality lemma ("single units have zero
residual; canonical width = #functional + [g ≠ 0] is minimal").
The run refuted it: 1388/2639 grid classes have canonical width 3
from width-2 nets (canonical width distribution {0: 3, 1: 148,
2: 1100, 3: 1388}). The mechanism is exactly the λ < 0 affine
remainder of Theorem 1's jump formula. The corrected statements
above (flip-absorption, Theorem 2) re-verify on the full grid:
minimized width distribution {0: 3, 1: 236, 2: 2400} — no class
exceeds the grid width, consistent with Theorem 2 throughout
(1476 classes shrunk: 1388 of 3→2, 88 of 2→1).

## 3. Corollaries and positioning

**Corollary 3 (E-pair unification).** The exp-006 rigid pair
  θ₁ = σ(x₁) − σ(−x₁) + σ(x₂),
  θ₂ = σ(−x₂) + σ(x₁+x₂) − σ(−x₁−x₂)   (both = x₁ + σ(x₂))
canonicalizes IDENTICALLY: both ↦ {σ(x₂)w1, σ(x₁+3)w1}, C = −3
(θ₁'s H{x₁=0} group: J = 1 + (−1)|−1| = 0, cancelled; θ₂'s
H{x₁+x₂=0} group: J = 0, cancelled; both residuals A = x₁).
M003 Theorem 4.3 (fixed-width move rigidity) STANDS — rigidity is
a property of the fixed-width move graph; the canonical form is a
direct width-changing construction. Both are true: the E-pair is
move-rigid at width 3 and canonically identical at the function
level.

**Corollary 4 (x₁-witness resolution).** The M003 §5 open-2
non-confluence witness — the irreducible in-box pair
σ(x₁)−σ(−x₁) vs the irreducible width-1 external form
−σ(3−x₁)+3 — is resolved: all four parameterizations of x₁ on B
canonicalize to {σ(x₁+3)w1}, C = −3. The reducing move set
{D1, D1′, DUPE, KM} alone is indeed not confluent on box-classes;
the canonical construction supplies what the move list lacks
(externalization + affine re-anchoring), without needing to
enumerate relators.

**Positioning: the shallow/deep asymmetry of the programme.**
- SHALLOW: a function-determined canonical PARAMETER form exists
  (Theorems 1–2): the fiber of f|_B collapses to one canonical
  point (one minimal point per flip-convention). Parameter space
  is, modulo exact computable reduction, a copy of function space.
- DEEP: no such collapse exists (M003 Example 4.5: same function,
  non-isomorphic QDADDs; exp-009: ≥ 3 QDADD classes in one fiber
  with a sharp |w| > 3/2 boundary). Intermediate levels record
  the parameterization's internal computation; only the terminal
  fingerprint is function-canonical at depth (two-level
  semantics).
The DADD/QDADD program is precisely the measurement of how far a
given architecture sits from the shallow ideal.

**E4 accounting (scoped).** Function identity on B: canonical-key
comparison, O(width) exact arithmetic + 3 forward evaluations, ZERO
collisions — vs the 49-point grid signature's 1206 collisions on
the same 3280-net grid (exp-010 P-2b). Storage: class
representatives (zero class: 112 nets ↦ one empty form).
Interpretability: the canonical form is f's kink/jump/residual
structure made explicit.

## 4. Status

- Theorem 1: proved (§1); mechanically verified both directions at
  grid scale (exp-010 P-1/P-2a/P-2b/P-2c, P-3).
- Theorem 2: proved (§2, corrected); grid-consistent (P-1b, P-5);
  the lower-bound argument is proof-grade, the grid cannot
  falsify it (all grid nets are width 2).
- Corollaries 3–4: mechanically confirmed exactly (exp-010 P-4).
- Open/queued: (i) RESOLVED (exp-011): explicit move-chains exist
  and are complete — see §5 (Theorem 3); (ii) d > 2
  mechanical verification (construction unchanged; corner-extrema
  and 3-point fits generalize); (iii) the deep analogue: which
  function-level data determines a MINIMAL canonical QDADD at
  depth (the exp-009 joint-level frontier); (iv) the flip-span
  subset-sum is exponential in #kinks in the worst case — fine at
  toy scale, note for scaling.

## 5. The box-completeness theorem (exp-011, 2026-11-16)

The direct construction above is now realized as an explicit
sequence of individually-sound MOVES, and the resulting move set
is complete for ≡_B. Two new box-relators (both sound on B only —
they change the global function off B):

**Lemma 5.1 (RAₖ — affine-channel re-anchoring).** Let S be the
box-affine-live rows of a shallow net (u ≥ 0 on B, so σ(u) = u
there; includes constant forms) and A = Σ_{j∈S} wⱼuⱼ the
channel's total on-B function (affine). Replacing S ∪ {C} by any
S′ ∪ {C′} with all rows of S′ box-affine-live and
Σ_{j∈S′} w′ⱼu′ⱼ ≡_B A + const (C′ absorbs the constant) preserves
f on B. Note RAₖ cannot change the channel's gradient — it only
re-realizes it; any affine total g·x + c is realizable (the
canonical carrier σ(g·x + 2‖g‖₁+1)·1 with C = c − (2‖g‖₁+1), or
∅ with C = c when g = 0). ∎
(CA 3.5 = the zero-gradient special case.)

**Lemma 5.2 (OR — orientation re-normalization).** One crossing
row (u, w): flip (u, w) ↦ (−u, w) while re-realizing the affine
channel with total increased by exactly w·u. Sound: σ(u) =
σ(−u) + u pointwise, so wσ(u) = wσ(−u) + wu on B; the channel's
prescribed increase w·u is affine, hence realizable. ∎
(N1′ 2.3 = flip each row of S by OR and re-realize; applicable
exactly when Σ_{i∈S} wᵢuᵢ is constant, which C absorbs.)

**Theorem 3 (box-completeness, shallow).** Let
  **M = {G1 (positive rescale + permutation), DUPE, KM± (zero-
  weight rows), D1± (box-dead rows), RAₖ, OR}**
  act on shallow nets of ALL widths (vertices), edges = single
  sound-on-B moves. Any two shallow nets N, N′ with f_N = f_N′ on
B are connected by a finite M-chain. (CA, N1′, D1′ are subsumed
and not needed as generators.)
*Proof.* The exp-011 extractor constructs, for every shallow net,
an explicit M-chain to its canonical form: KM (zero rows) → D1
(dead rows) → RAₖ (affine channel collapsed to the canonical
carrier or ∅) → G1 (crossing forms to primitive ±t) → DUPE+KM
(identical forms merged) → OR (each −t row flipped to +t with the
channel gaining its remainder −Jt) → DUPE+KM (post-flip merges;
cancelled hyperplanes vanish, their remainders already in the
channel) → PERM (canonical order). Each phase is one of the
recorded moves or Lemmas 5.1–5.2; the endpoint is exactly the
§2 canonical form because the channel's accumulated OR-gains are
exactly the λ < 0 remainders of Theorem 1's jump formula (and in
minimized mode their undoing Σ_S Jᵢtᵢ). By Theorem 1,
f_N = f_N′ on B ⟺ KEY(N) = KEY(N′) ⟺ same canonical form. Every
M-move is invertible as an M-move (G1, DUPE, KM, RAₖ, OR by the
same move; D1⁻¹ = box-dead row addition). Concatenate
N → C(N) = C(N′) → N′. ∎

**Mechanical verification (exp-011).** 3280/3280 grid chains to
the canonical form and 3280/3280 to the minimized form, every
intermediate state exactly ≡_B (key comparison; NO sampling
anywhere), endpoints bit-exact against exp-010's independent
construction; 2076 same-key pairs (all multi-member classes,
capped 30 pairs/class) replayed end-to-end as concatenated chains
with 0 failures; 11 hand instances (width ≤ 3, incl.
non-primitive-λ and constant-form cases) match pre-registered
chains exactly. Two pre-registered census counts were MISSES,
both diagnosed as bookkeeping errors in the prediction (not code
errors) and reconciled exactly (OR 2528 = 16 × 158: opposite-sign
i=j pairs cancel at the merge phase before any flip; KM 288 =
192 + 96: every merge KMs the zeroed second row). Recorded
honestly in the exp-011 analysis.

**Reconciliation with M003 Theorem 4.3 (the exp-006 rigidity).**
The E-pair θ₁, θ₂ is connected by an explicit 9-move M-chain
(θ₁'s 4 + reversed θ₂'s 5), all states ≡_B, endpoint
parameter-bit-exact θ₂ — while remaining RIGID in M003 4.3's
fixed-width-3, globally-sound move graph. Both are true: the
chains pass through width 4 (the affine carrier) and through
box-only relators (OR/RAₖ), i.e. outside the slice and the sound-
ness class where rigidity lives. This closes M003 §5 open-2's
remaining piece (move-chain completeness) constructively: the
earlier list {G1, DUPE, KM, CA, N1′, D1, D1′} is NOT complete for
box-equality (the x₁-witness needs OR; external re-anchoring
needs RAₖ); M above is.

**E4 addendum.** The chains are certificates: same-function-on-B
claims between stored nets are checkable by replaying moves with
exact key comparisons — O(W log W) extraction, O(W) per move,
zero sampling, zero collisions (vs exp-010's signature
collisions).

**Dated amendment 2026-11-22 (the ⟹ step-(i) sketch — from the
Lean Phase B statement-map audit; orchestrator-verified).** The
pilot's binding statement map (research-lean `docs/T1-statement-map.md`,
commit b056e71, clarification CL8) flags that Theorem 1's ⟹ step
(i) — "no other structure in Σwσ(u) can create non-affineness on B"
— defers to "Standard PWL geometry" and is a sketch at this point.
The formalization supplies the actual argument (the map's L-K1/L-K2:
a second-difference reduction to Σ Jᵢ|aᵢ·v| = 0, plus the linear
independence of the folded forms v ↦ |aᵢ·v| over pairwise
non-parallel integer normals — via the perpendicular-vector
isolation and a sign-fixing perturbation). The claim itself was
re-derived and verified mathematically sound while designing
L-K1/L-K2: no error found; the note's PROOF is the sketch, not the
claim. Also re-verified during the map-writing: the E-M004-1
corrected displays agree ({Σ(−Jᵢaᵢ)} ∋ g ⟺ ∃S: Σ Jᵢaᵢ = −g) — no
residual discrepancy. Reported as a first-class finding per the
Lean directive. The pilot's statement maps also record that
Theorem 2 must NOT be strengthened toward the refuted stronger
lemma (lines 107–117 below).
