# NOTE 1 — The shallow canonicity / minimal-width arc

Consolidated mathematical note (2026-11-22). Audience: an outside mathematician/ML
researcher with no exposure to this project's internal machinery. Everything here is
traceable to a frozen artifact (paths in §7). Prior-work positions are taken verbatim
from the adversarial novelty re-audit of 2026-11-20 (audits/novelty-reaudit-2026-11-20.md)
and the bibliography (knowledge/sources.md).

## 0. Abstract (plain language)

A ReLU network computes a function that is affine ("flat") on each of finitely many
polyhedral pieces of input space. Many different networks — different weights, different
widths — compute exactly the same function, so "the function a network computes" is not
canonically attached to any one parameter set. This note consolidates three results that
fix that for small networks on a bounded box: (1) a *canonical form* — any two networks
computing the same function on the box compile to the *same object, byte for byte*
(dead units, duplicated units, ±-pairs, and never-firing units all dissolve); (2) the
compiled object has *exactly minimal width*: it uses the provably smallest number of
hidden units any shallow network needs for that function on that box; (3) the number of
"fold lines" (walls) of the function is *exactly* the minimum number of distinct
hyperplanes any exact decision structure — adaptive tree, DAG, routing table, or
network — must test. For interpretability this makes "the function itself" a
well-defined, implementation-independent object one can inspect, compare, and certify.
All results are proved and machine-checked — at toy scale (input dimension ≤ 3, a
handful of units), not at trained-network scale.

## 1. What goal this serves

**Goal property: INTERPRETABILITY (canonicality), at TOY scale.** Per the strand's
line-of-sight record (knowledge/FRONTIERS.md, F-A entry): the aim is the
function-identity-invariant, byte-canonical form plus the boundary theory of when
exactness is cheap — *not* inference efficiency at trained scale (the trained-scale
efficiency hypotheses were falsified in exp-024; no such claim is made here). Corpus
scale: grids of 3,280 shallow nets, a 414-net deep-toy corpus, a 952-net census
universe — honest toy numbers throughout.

## 2. Definitions

### 2.1 Basics

- **ReLU**: σ(v) := max(v, 0). **Shallow net**: N with f_N(x) = Σⱼ wⱼ σ(uⱼ(x)) + C, each
  uⱼ = aⱼ·x + βⱼ affine (one hidden layer; "width" = number of units). **Deep net**:
  several such layers composed. ReLU nets are continuous *piecewise-affine* (PWA)
  functions: f is affine on each cell of some finite hyperplane arrangement.
- **Box**: B = [−2, 2]² throughout the shallow results (any compact convex set with
  nonempty interior works; all d ≥ 1). Everything is *box-restricted*: N ≡ N′ iff
  f_N = f_N′ at every point of B.
- **Region / cell**: a maximal connected open set cut out by the relevant hyperplanes.
  Two granularities matter: an **activation-configuration region** (OpenBox's object,
  §5.0: the set where every unit has a fixed activation sign) vs a **piece** of f (a
  maximal connected open set on which f itself is affine). Adjacent configuration
  regions carrying the *same* affine law are one piece; this note's objects are pieces.
- **Wall**: a (d−1)-dimensional face shared by two pieces with *different* affine
  terms; each wall lies in a hyperplane {t₊ − t₋ = 0}. **W(f)** := the number of
  *distinct* wall hyperplanes. Example (machine-checked,
  math/m006_straddle_check.py): f = max(0, x₂, x₃) has 3 pieces and W(f) = 3
  (hyperplanes x₂ = 0, x₃ = 0, x₂ = x₃).

### 2.2 The canonical key KEY(N) — programme coinage, defined by use

For a shallow net on B, the **canonical key** is a finite exact-arithmetic object
KEY(N) = (Klist, g, c), computed with no sampling (math/notes/
M004-shallow-canonical-form-on-B.md §1):

1. **Box trichotomy** per unit (extrema at box corners, exact): uⱼ is *crossing*
   (min_B uⱼ < 0 < max_B uⱼ), *affine-live* (uⱼ ≥ 0 on B: σ(uⱼ) = uⱼ there), or *dead*
   (uⱼ ≤ 0 on B: contributes 0). On B = [−2,2]²: σ(x₁) crossing; σ(x₁+3) affine-live;
   σ(x₁−3) dead.
2. **Primitive canonicalization** of each crossing unit: uⱼ = λⱼ·t with t = a′·x + β′,
   a′ integral primitive, first nonzero entry positive. This kills rescaling freedom:
   σ(2x₁) and σ(x₁) both ↦ t = x₁ (λ = 2 resp. 1).
3. **Jump formula**: the unit contributes a *kink* Jⱼ = wⱼ·|λⱼ| on σ(t), plus (iff
   λⱼ < 0) the affine remainder wⱼλⱼt (from σ(−t) = σ(t) − t). Example: −σ(−x₁) has
   t = x₁, λ = −1, w = −1: J = −1, remainder +x₁.
4. **Group by hyperplane**: J(H) = Σ Jⱼ over units with the same t. H is **functional**
   iff crossing *and* J(H) ≠ 0. A crossing group with J(H) = 0 contributes only affine
   pieces — the identity σ(t) − σ(−t) = t is the canonical example.
5. **Residual**: A = f_N − Σ_{functional H} J(H)·σ(t_H) is affine on B by construction;
   read g (gradient) and c by exact evaluation at three points.

**Klist** = the sorted list of pairs ((a′, β′), J(H)) over functional hyperplanes; (g, c)
is the residual. The key *is* a decomposition: f = g·x + c + Σ J(H)·σ(t_H) on B.

- **Canonical form / function-identity invariance**: a compiled representation R(·) is
  *canonical* iff R(N) = R(N′) exactly when f_N = f_N′ on B — the object depends only on
  the *function*, not the parameterization. **Byte-canonical**: artifacts are serialized
  deterministically, so equal keys ⇒ byte-identical files.
- **Minimal width**: the smallest number of hidden units of ANY shallow net computing f
  on B. **flip-span** (coinage): the residual gradients coverable by *flipping* kink
  units (a flip t ↦ −t keeps the kink J and adds the affine remainder −Jt); formally
  {Σ_{i∈S} (−Jᵢaᵢ) : S ⊆ functional kinks}. Mini-example: x₁ on B has zero functional
  hyperplanes (the pair σ(x₁), −σ(−x₁) cancels: J = 0) and g = (1,0); its flip-span is
  {0}, so width_min = 0 + 1 = 1 — and indeed the width-1 net −σ(3−x₁) + 3 computes x₁
  exactly on B (σ(3−x₁) = 3−x₁ there since 3−x₁ ∈ [1,5] > 0).

### 2.3 Sign-pattern structures (the M006 model)

A **sign-pattern structure** for f on B: a finite set Q of nonzero affine *queries* ℓ,
plus a finite output mechanism whose output is an affine function determined by the
realized sign pattern of Q. Covered subcases (math/notes/
M006-query-hyperplane-complexity.md §1): (a) adaptive decision **trees** and **DAGs**
(internal nodes test sign(ℓ_v); leaves carry affine functions); (b) *oblivious pattern
routing* — the programme's compiled **REGION** representation (evaluate all queries, look
up the affine term by strict-sign pattern; one term per piece); (c) **cell-table
routing** (the **CELLS** representation); (d) **ReLU nets**, whose queries are the
*masked-form hyperplanes*: for every unit and every activation pattern of the preceding
layers, the affine function that unit's pre-activation becomes under that pattern. Q
**refines** f if f is affine on every cell of the arrangement cut out by Q on B;
|Q|_H := the number of *distinct* query hyperplanes.

## 3. The results

**Result 1 — the canonical key (shallow canonicity theorem).** For every shallow net
on B there is an exactly computable key with **KEY(N) = KEY(N′) ⟺ f_N = f_N′ on B.**
STATUS: **PROVED** (M004 §1: ⟸ is the displayed decomposition; ⟹ shows the key's three
components — functional-hyperplane set, per-hyperplane jump, residual — are each
determined by f). Also **MACHINE-VERIFIED-ON-CORPUS**: exp-010 (experiments/
exp-010-shallow-canonical-form/), on the 3,280-net width-2 grid (exp-007 Part D): P-1
all 3,280 nets equal-on-B their canonical form; P-2a 2,076/2,076 same-key sampled-equal
pairs; P-2b 1,206/1,206 sampled-*different* pairs have different keys, where a 49-point
sampled signature has 1,206 collisions on the same grid (the key has zero); P-2c
2,016/2,016 previously "verified" pairs recomputed, 0 key mismatches.

**Result 2 — byte-canonical compilation (the "canonicity gap", shallow case).** Two
shallow nets computing the same function on B compile to *byte-identical* objects: dead
rows, duplicated rows, ±-pairs, cancelled hyperplanes and never-firing units are all
resolved by the key, and the compiled net is a deterministic function of the key.
STATUS: **PROVED** as a corollary of Result 1 (equal functions ⇒ equal keys ⇒ equal
deterministic serialization); **MACHINE-VERIFIED-ON-CORPUS** (exp-011, experiments/
exp-011-move-chain-completeness/): 3,280/3,280 explicit move-chains net → canonical
form, every intermediate state exactly ≡_B, endpoints *bit-exact* against exp-010's
independent construction; 2,076 same-key pairs replayed end-to-end, 0 failures; 11 hand
instances to width 3 match pre-registered chains exactly. The *gap statement itself*
(the literature positioning) is the re-audit's retitled claim: "No function-identity-
exact, box-restricted, degenerate-regime, byte-canonical COMPUTABLE form for
continuous-input piecewise-linear functions is known" — verdict **scoped-novel**
(audits/novelty-reaudit-2026-11-20.md, Claim 1). Results 1–4 close the gap for shallow
nets; at depth it is NOT closed (Result 5).

**Result 3 — exact minimal width.** **width_min(f) = #functional(f) + [g ∉ flip-span]**
on B: one unit per functional hyperplane, plus one affine-carrier unit iff the residual
gradient is not coverable by flips. STATUS: **PROVED** (M004 §2: lower bound — each
functional hyperplane needs a distinct unit, extra units on one would change J(H), and
an unflippable g needs a further unit; upper bound — the *minimized form* achieves it).
**MACHINE-VERIFIED-ON-CORPUS** for consistency (exp-010 P-1b/P-5: all 3,280 grid nets
≡_B their minimized form; the grid is all-width-2 so it cannot falsify the bound; 1,388
of 2,639 grid classes have canonical width 3 that flips shrink to 2). Recorded
honestly: the pre-registered *stronger* lemma ("canonical width = #functional + [g ≠ 0]
is minimal") was WRONG and was refuted by the run; the corrected Theorem 2 re-verifies
on the full grid (minimized width distribution {0: 3, 1: 236, 2: 2400}); a sign-slip in
the flip-span display was self-caught (erratum E-M004-1; the operative condition was
always the code's). At d = 3: Theorems 1–2 verified (exp-019, 12 embedded nets).

**Result 4 — box-completeness of the move set.** Let **M = {G1 (positive rescale +
permutation), DUPE (merge identical forms), KM± (zero-weight rows), D1± (box-dead
rows), RAₖ (affine-channel re-anchoring), OR (orientation re-normalization)}** act on
shallow nets of ALL widths. Any two shallow nets equal on B are connected by a finite
M-chain. RAₖ and OR are sound *on B only* — they change the global function off B.
STATUS: **PROVED** (M004 §5: an explicit extractor chain KM → D1 → RAₖ → G1 → DUPE+KM
→ OR → DUPE+KM → PERM ends exactly at the canonical form, because the channel's
accumulated OR-gains are exactly the λ<0 remainders of the jump formula) and
**MACHINE-VERIFIED-ON-CORPUS** (exp-011: the 3,280 chains above; the E-pair of §4 is
connected by an explicit 9-move chain). Ramakrishnan's published global classification
(S-02) is the global-soundness special case; the box-relators are what it lacks.

**Result 5 — the deep boundary (honest negative).** At depth ≥ 2 the canonical
*parameter* collapse FAILS: one function fiber carries several non-isomorphic
intermediate representations (M003 Example 4.5; exp-009: ≥ 3 QDADD classes inside the
single fiber of σ(x₂); M005 phase diagrams: exactly 5 (w-family) / 8 (ν-family)
structural classes per fiber with explicit algebraic walls). "QDADD" = the programme's
intermediate-layer structural invariant; the details are outside this note's scope.
The compiled object survives at depth only as the *terminal fingerprint* (T-FP: pieces
+ walls + terms — function-canonical at every depth), not as a canonical parameter
form. STATUS: **PROVED / corpus-established** at the audited toy scope (math/notes/
M003-terminal-fingerprint-and-correspondences.md; math/notes/M005-qdadd-phase-diagram.md;
experiments/exp-009-wfamily-non-necessity/). **MACHINE-VERIFIED-ON-CORPUS** for
byte-identity of the *function-side* object at depth: exp-018 (experiments/
exp-018-exact-rep-efficiency/), 414 nets of architecture [2,2,{2,3},1] at d = 2
collapse to 5 canonical function objects; three probe-strata variants D1 ≡ D2 ≡ D3
byte-identical (dead rows invisible at the function level).

**Result 6 — the M006 query-hyperplane optimality theorem.** For every continuous PWA f
on B:

- **Theorem 1 (lower bound):** every sign-pattern structure exact for f uses ≥ W(f)
  distinct query hyperplanes. STATUS: **PROVED** (M006 §3: a wall-face interior point
  must lie on some query hyperplane — else f is affine on a neighborhood of it — and a
  finite union of proper hyperplane traces cannot cover a (d−1)-dimensional relative
  interior, so the witnessing query's hyperplane *is* the wall hyperplane).
- **Theorem 2 (attainment):** the wall set itself refines f, so **W(f) = min |Q|_H**
  over all refining query sets — both sides unconditional, all d ≥ 1. STATUS:
  **PROVED** (M006 §9, via the fan-walk lemma: every non-affine point of f lies on a
  wall hyperplane; plus segment gluing).
- **Prop 2a/2b (leaf bounds):** #leaves ≥ #distinct affine terms (all structures) and
  ≥ #pieces (convex-leaf structures). STATUS: **PROVED** (M006 §4). Leaf *attainment* is
  characterized, not automatic: a piece can straddle a wall hyperplane.
  Machine-checked witness max(0, x₂, x₃): 3 pieces, W = 3, 6 oblivious patterns,
  minimal adaptive tree exactly 4 leaves (no 3-leaf tree exists; over DAGs the minimum
  is 3 = #terms) — math/m006_straddle_check.py, exact, ALL PASS; the no-3-leaf claim
  independently re-derived and exhaustively searched (audits/scratch-critic/
  e23b_m006_report.md: 2,270,700 candidate trees, zero exact).
- **Corroboration (not evidence — the theorems need no machine input):** 952/952 nets
  of the exp-021 census universe satisfy every instance of the inequalities in exact
  arithmetic (math/m006_corroboration.py / .txt; the map.md Front-D record counts
  3,808/3,808 inequality instances; nets carry 2–7 masked-form query hyperplanes vs the
  wall form's 1–2 walls).

## 4. A fully worked example (two parameterizations, one object)

Both nets live on B = [−2, 2]² (the "E-pair" of exp-006, the programme's sharpest
same-function test objects):

- **θ₁** = σ(x₁) − σ(−x₁) + σ(x₂)  (3 units)
- **θ₂** = σ(−x₂) + σ(x₁+x₂) − σ(−x₁−x₂)  (3 units)

Both compute f = x₁ + σ(x₂). Run the key construction (§2.2):

*θ₁*: σ(x₁): t = x₁, λ = 1, J = 1. −σ(−x₁): t = x₁, λ = −1, J = −1, remainder +x₁.
σ(x₂): t = x₂, J = 1. Group H{x₁=0}: J = 1 + (−1) = 0 → *cancelled*, contributes the
affine remainder x₁. Group H{x₂=0}: J = 1 → *functional*. Residual A = f − σ(x₂) = x₁,
so g = (1,0), c = 0. **KEY(θ₁) = ( [((0,1,0), 1)], (1,0), 0 ).**

*θ₂*: σ(−x₂): t = x₂, λ = −1, J = 1, remainder −x₂. σ(x₁+x₂): t = x₁+x₂, J = 1.
−σ(−x₁−x₂): t = x₁+x₂, λ = −1, J = −1, remainder +(x₁+x₂). Group H{x₂=0}: J = 1 →
functional. Group H{x₁+x₂=0}: J = 1 + (−1) = 0 → cancelled. Residual A = −x₂ + (x₁+x₂)
= x₁, so g = (1,0), c = 0. **KEY(θ₂) = ( [((0,1,0), 1)], (1,0), 0 ) — identical.**

*Canonical compilation* of that key: one kink unit σ(x₂)·1; g ≠ 0, so one
affine-carrier unit σ(x₁+3)·1 (kink hyperplane box-external since |x₁| ≤ 2 < 3, so it
is affine-live on B: σ(x₁+3) = x₁+3); C = c − (2‖g‖₁+1) = −3. The canonical net is
**{σ(x₂)·1, σ(x₁+3)·1}, C = −3**, and on B it evaluates to σ(x₂) + (x₁+3) − 3 = x₁ +
σ(x₂). Both θ₁ and θ₂ compile to this *same object* — equal keys, byte-identical
serialized forms (exp-010 P-4 confirmed both exactly; exp-011 exhibits an explicit
9-move chain θ₁ → θ₂ through the canonical form, every intermediate state ≡_B,
endpoint bit-exact). Note what dissolved: the cancelled ±-pair in θ₁, the cancelled
pair in θ₂, and both nets' fake "x₁-kink" (J = 0 — no kink survives), while the true
structure — one wall {x₂ = 0}, residual gradient (1,0) — is exposed. Minimal width
here: #functional = 1; g = (1,0) ∉ flip-span {(0,0), (0,−1)} (the only kink is σ(x₂),
J = 1, a = (0,1)); so width_min = 2 — achieved by the canonical net; no width-1 net
computes x₁ + σ(x₂) on B.

Companion example (M004 Corollary 4): all four recorded parameterizations of x₁ on B
— including σ(x₁) − σ(−x₁) (2 units) and −σ(3−x₁)+3 (1 unit) — canonicalize to the
identical object {σ(x₁+3)·1}, C = −3, with Klist empty (x₁ has no functional kink on
B): width_min = 1.

## 5. Nearest prior work (per load-bearing claim, with the exact delta)

### 5.0 The OpenBox repositioning (binding on every claim)

Exact region extraction *exists* and is mature: **OpenBox — Chu, Hu, Hu, Wang, Pei,
"Exact and Consistent Interpretation for Piecewise Linear Neural Networks: A Closed
Form Solution", KDD 2018** (S-10) gives exact, closed-form, per-net extraction
(PLNN ≡ local linear classifiers on convex configuration polytopes, Thm 4.1;
active-set enumeration, Algorithm 1), and **Preto–Finger, LSFA 2024 / EPTCS 421
(2025)** (S-11) own the regional/lattice/logical translation line. This programme
claims *neither*. The claimed contribution, stated exactly and no stronger:
**canonicality** (a function-identity-invariant, byte-canonical object: same function
⇒ byte-identical artifact; dead paths, duplicates, always-on units, ±-pairs resolved;
box-restricted where needed), **exact function-identity** as the equivalence standard
(not approximation, not activation-pattern identity), and **minimal-width theory**
(M004) plus the **query-hyperplane optimality theorem** (M006) for the canonical
object. OpenBox's regions are activation-configuration polytopes — adjacent regions
with the same effective affine law are never merged — and the artifact is
net-determined: two functionally-equal nets give different LLC sets; no canonicity,
minimality, or function-identity claims (re-audit Claim 0, CONTRADICTED-and-corrected
as previously recorded).

### 5.1 The canonicity gap (Result 2's positioning) — verdict scoped-novel

1. **Chua–Deng 1988** (canonical piecewise-linear representation, classical line
   [C-24], as rendered in IEEE TIT 2026, DOI 10.1109/tit.2026.3705562): a canonical PL
   form exists — but *univariate only*; not function-identity-canonical across nets;
   not box-restricted; not a computable byte-canonical multivariate object.
2. **"Minimal Representations of Tropical Rational Functions"** (arXiv:2205.05647,
   S-12): canonical balancing for conewise-linear functions on ℝ², called "the
   canonical representation" by its authors; unique minimal in d = 1 and (under
   fan-irreducibility) in d = 2. Delta: canonicity is *up-to-linear* (Prop 9), not
   function-identity-exact; fan/conewise scope; a mathematical normal form, not a
   computable byte-canonical data structure with census machinery, certified boxes,
   and degenerate-regime handling; minimality measure is monomial complexity, not width.
3. **Grillo–Montúfar 2026** (S-03): generic-regime function-side normal form
   (canonical polyhedral complex + tropical facet weights). Delta: generic regime
   only, packaged existentially, no algorithm.
4. Also standard and cited: convex CPWL functions admit a unique coarsest compatible
   complex (arXiv:2410.04907 [C-26]); and **TADS** (Schlüter et al. 2023, S-08) — the
   nearest exact-DAG prior — *explicitly disclaims canonicity* three times ("we cannot
   guarantee canonicity"; "canonicity is unrealistic").

The retitled gap was found unclaimed in the audited literature (re-audit Claim 1).
Results 1–4 close it for shallow nets; depth is open (Result 5).

### 5.2 Shallow canonical form + minimal width (Results 1–4) — verdict scoped-novel

1. **Ramakrishnan, "A Complete Symmetry Classification of Shallow ReLU Networks"**
   (arXiv:2604.14037, S-02): a computable shallow minimal form θ_min with θ_min =
   θ′_min ⟺ same function — the only full canonicity result found. Delta:
   *parameter space*, shallow, global (no box restriction), no byte-canonical
   function-side object, no census machinery; Theorem 3 makes his classification the
   global-soundness special case of a strictly larger box-move set.
2. **arXiv:2205.05647** (S-12, above): delta here — the minimality measure is
   monomial complexity ≠ hidden-unit width; scope conditional (d = 2 under
   irreducibility); not function-identity-exact; not computable-canonical.
3. **The exact-representation width/depth line**: Hertrich, Rolnick et al., "Towards
   Lower Bounds on the Depth of ReLU Neural Networks" (NeurIPS 2021) — width p^{O(n²)}
   for exact depth-minimal representation; Chen et al. (NeurIPS 2022) — width
   quadratic in piece count; the minimum-width-for-universal-approximation line
   (ICLR 2024, max{d_x, d_y, 2}). Delta: all are worst-case, non-canonical size bounds
   for representing a given CPWL function or for *approximation*; none gives a
   canonical form whose width is provably minimal *for the function's equivalence
   class* on a restricted box, with a complete move set and byte-identity
   corroboration.

The surviving novelty (scoped, re-audit Claim 2): canonicity combined with exact
minimal width for the function-identity class on a restricted box, at every audited
depth/dimension, with box-completeness of the move set. No asymptotic or worst-case
claim is made.

### 5.3 M006 (Result 6) — verdict scoped-novel

1. **The point-location linear-decision-tree line**: Meiser (Inf. Comput. 1993,
   O(d⁵ log n)); Kane–Lovett–Moran(+Zheng) (FOCS 2017 / arXiv:1804.08237,
   O(d⁴ log d log n)); Ezra–Sharir (DCG 2019, Õ(d² log n)); near-optimal Õ(d log n)
   (FOCS 2020) — all [D-23]. They minimize tree *depth* for computing the full sign
   vector of an arrangement, using exponentially many *distinct* off-arrangement query
   hyperplanes. Delta: their measure is depth (queries per input); M006's measure is
   the number of *distinct* query hyperplanes in the whole structure. The two do not
   conflict; the classical line is the closest neighbor and is cited as mandatory
   context.
2. **KLMZ17's restricted-query Ω(|H|) example** (as rendered in arXiv:1804.08237):
   comparison queries restricted to labels can require depth Ω(|H|). Delta: a depth
   lower bound for a *restricted* family; M006 Theorem 1 is a distinct-hyperplane
   *necessity* for the *unrestricted* convex-leaf model at the function level.
3. **The elementary classical lemma** (implicit in the arrangement-partition
   literature): a hyperplane cannot be covered by finitely many other hyperplanes, so
   any convex-cell refinement of an arrangement must use every arrangement hyperplane.
   M006 Theorem 1's core is this lemma applied at generic wall points — classical in
   essence and cited as such. The unclaimed deltas: (i) the *function-level*
   formulation (necessity for the *coarsened* functional wall set, adjacent equal-law
   regions merged — not just the full activation arrangement); (ii) the
   *exact-equality* characterization W(f) = min #distinct query hyperplanes across
   the broad fixed model (trees, DAGs, oblivious routing, cell tables, nets with
   masked-form queries); (iii) the fan-walk sufficiency theorem; (iv) the
   adaptive-vs-oblivious leaf separation (Prop 2a/2b + the max(0, x₂, x₃) witness).

## 6. Honest scope and limitations

- **Toy scale, stated plainly.** The proofs of M004 Theorems 1–3 are dimension- and
  width-generic; the *mechanical* verification is d = 2 (B = [−2,2]²), grid width 2
  (3,280 nets, exp-007 Part D) plus 11 hand instances to width 3; d = 3 on 12 embedded
  nets (exp-019). M006's theorems are proved for all d ≥ 1; its corroboration corpus
  is the 952-net exp-021 universe. The deep byte-identity corpus is 414 nets of one
  toy architecture [2,2,{2,3},1] (exp-018). Nothing is claimed for trained
  production-scale networks.
- **Net families covered**: width-2 shallow grids, hand-designed degenerate instances
  (±-pairs, duplicates, dead rows, always-on units), the [2,2,{2,3},1] deep-toy
  family, the [2,2,2,1]-cohort-derived exp-021 census universe. Trained nets appear
  only in other strands (exp-024), where the trained-scale *efficiency* hypotheses
  were falsified — no efficiency claim is made here.
- **Depth is open, negatively.** The canonical *parameter* collapse fails at depth
  ≥ 2 (Result 5): one function fiber carries multiple non-isomorphic intermediate
  representations; function-level data determines only the fingerprint. Deep
  canonicity — a byte-canonical minimal parameter form at depth — is the open
  problem; the boundary laws (M007) are a separate note.
- **M006's model limits**: affine sign tests only (curved decision boundaries are
  outside the model); no op-count or storage lower bound (the bound constrains
  routing structure, not evaluation cost or bytes); per-function, not per-class —
  worst-case size asymptotics for net families (OBDD-style exponential gaps) remain
  open; the minimal adaptive leaf complexity is characterized only syntactically
  (M006 §7, §9.2, §9.5).
- **Algorithmic caveat**: the flip-span subset-sum test is exponential in #kinks in
  the worst case (fine at toy scale; M004 §4(iv)).
- Errata are recorded, not hidden: the refuted stronger minimality lemma and
  E-M004-1 (M004 §2/§4); the E22/E23 precision audits of M006 (its §8/§9.3/§9.4,
  conclusions unchanged).

## 7. Artifact appendix

Proofs and theorem statements:
- math/notes/M004-shallow-canonical-form-on-B.md — Theorems 1–3, Corollaries 3–4,
  erratum E-M004-1 and the refuted minimality lemma; the key construction and proofs.
- math/notes/M006-query-hyperplane-complexity.md — Theorems 1–2, Prop 2a/2b, the
  straddle correction (§9.2), audit layers (§8, §9.3, §9.4), the §9.5 portfolio
  sample + its (λ57) second-hand adjudication.
- math/notes/M003-terminal-fingerprint-and-correspondences.md,
  math/notes/M005-qdadd-phase-diagram.md — the deep-side boundary (Result 5; T-FP).

Machine corpora and certificates:
- experiments/exp-010-shallow-canonical-form/ — README.md (pre-registered hand
  derivations incl. the §4 example), run_exp010.py, analysis.md
  (P-1/P-1b/P-2a/P-2b/P-2c/P-3/P-4/P-5), results/results.json.
- experiments/exp-011-move-chain-completeness/ — analysis.md, README.md,
  run_exp011.py, results/results.json (3,280 chains, bit-exact endpoints; the
  9-move E-pair chain).
- experiments/exp-009-wfamily-non-necessity/ — the third QDADD class in the fiber
  of σ(x₂) (README.md P-A4).
- experiments/exp-018-exact-rep-efficiency/ — analysis.md, run_exp018.py, reps.py
  (414→5 canonical objects; D1≡D2≡D3 byte-identical).
- experiments/exp-019-d3-extension/ — analysis.md, d3mach.py (M004 at d = 3; the
  E-M004-1 catch).
- experiments/exp-021-region-at-d3/ — the 952-net census universe.
- math/m006_corroboration.py + math/m006_corroboration.txt (952/952);
  math/m006_straddle_check.py + .txt (the straddle witness).
- audits/scratch-critic/e22a_report.md, e23a_s1_report.md, e23b_m006_report.md —
  the independent M006 audit chunks.

Novelty/prior-work records:
- audits/novelty-reaudit-2026-11-20.md — Claims 0–3 (the per-claim ≥3 nearest works +
  deltas + verdicts quoted in §5) and the §29 repositioning.
- knowledge/frontiers/NOVELTY-SCAN-LOG.md — scan lines [C0]–[C3].
- knowledge/map.md — §1 (the retitled canonicity gap), §5 (M004/M006 scope
  annotations), Front D (the M006 record).
- knowledge/sources.md — S-02, S-03, S-08, S-10, S-11, S-12; [C-24], [C-26], [D-23];
  the [A-26] exact-enumeration line.
- knowledge/FRONTIERS.md — F-A entry + the LINE-OF-SIGHT TABLE (the
  interpretability-at-toy-scale goal line; the exp-024 re-scope).

— End of note. No [UNVERIFIED-SOURCE] flags were needed: every load-bearing number and
citation above was located in the artifacts listed here.

---

**DATED AMENDMENT 2026-11-22 (orchestrator; found via the P-M2 survey
lane, verified first-hand at the abstract):** new nearest-neighbor for
the function-identity STORAGE direction — Koike-Akino, "Neural
Compression over Equivalence Classes: Exact Gauges and Functional
Rate-Distortion" (arXiv:2611.07233, submitted 4 Nov 2026): compresses
by searching over exact function-preserving transformations with an
unchanged physical compressor; exact gauge families serve as the
zero-distortion reference. Exact delta vs NOTE-1: that line exploits
the function-equivalence class for storage via existing codecs and
builds NO canonical form — no byte-canonical object, no
same-function ⇒ byte-identical artifact claim, no minimal-width
theory — so NOTE-1's canonicity claims remain unclaimed there; but
any future storage-efficiency framing of our results MUST cite it
(mandatory per the P-M2 lane's verdict). The exact-reparameterization
classification it relies on is Phuong–Lampert (ICLR 2020): for
non-increasing-width architectures, permutation + scaling are the
only function-preserving weight transformations (verified first-hand
at the OpenReview abstract).

## Dated amendment 2026-11-22 — the parameter field (from the Lean
## Phase B statement-map audit; orchestrator-verified)

The Lean pilot's binding statement map
(research-lean `docs/T1-statement-map.md`, commit b056e71,
clarification CL1) found that this note and M004 never state the
parameter field of the net family — but M004 Theorem 1's OWN key
types (a ∈ ℤ² primitive, β ∈ ℚ, J ∈ ℚ∖{0}, (g,c) ∈ ℚ²×ℚ) are only
attainable if unit parameters are commensurable: an
ℝ-parameterized net can have irrational jump values, making the
stated key type unattainable. The forced reading (not a choice):
unit parameters a, b, w and constant C over ℚ, functions evaluated
on ℝ². This matches MANDATE §20 ("exact rational equality — not
floats") and the exp-007/exp-010 corpus (integer/rational
parameters). The pilot formalizes the ℚ reading. Reported as a
first-class finding per the Lean directive (discrepancies → dated
corrections to the hand records, both directions); no mathematical
content of the theorems changes. Audit status at time of writing:
Phase C milestone 1 builds green; no mathematical errors found in
NOTE-1/M004 claims so far.
