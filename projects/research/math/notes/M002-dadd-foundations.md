# M002 — DADD foundations: exactness propositions P1–P4, confluence
# accounting, gauge covariance (G1), box-dead invariance (D1)

Date: 2026-11-16. Status: **proved** (elementary). All statements are for
strictly-layered ReLU networks over exact arithmetic (parameters in Q;
results hold over any ordered field). Empirical cross-checks are cited
where they exist; they are not part of any proof.

Correspondence to hypotheses/H001: P1–P4 below are H001's propositions;
Lemma 5 licenses the population-level "100% dead-branch confluence" claim
(exp-002b); Lemma G1 and Lemma D1 are the two invariance lemmas tested by
exp-003 (both confirmed, 24/24 and 3/3, 2026-11-16). Remark 8.1 records
the one genuine subtlety for C1's final formulation; Proposition 8.2 is
the provable function-level shadow of C1.

## 0. Setup and conventions

A **network** N is given by sizes (n_0, n_1, ..., n_{H+1}) with n_0 = d
input, hidden layers 1..H of widths w_h = n_h (h ≤ H), and output width
n_{H+1} = 1 (scalar output; all statements generalize verbatim), and
parameters A_h ∈ Q^{n_h × n_{h−1}}, b_h ∈ Q^{n_h} for h = 1..H+1. For
input x ∈ R^d the pre-activations are
  a_1(x) = A_1 x + b_1,   a_{h+1}(x) = A_{h+1} z_h(x) + b_{h+1},
  z_h(x) = relu(a_h(x)) = max(a_h(x), 0),
and f_N(x) = a_{H+1}(x). ReLU is applied at layers 1..H only; the output
layer is affine.

**Carried state at level h** (1 ≤ h ≤ H): σ = (M, v) with
M ∈ Q^{w_h × d}, v ∈ Q^{w_h}; its affine forms are g(x) = M x + v.
σ_1 = (A_1, b_1). **Transition at level h** (1 ≤ h ≤ H) with pattern
s ∈ {0,1}^{w_h}:
  τ_h(σ, s) = (A_{h+1} diag(s) M,  A_{h+1} diag(s) v + b_{h+1}).
For h = H, τ_H produces level-(H+1) **terminal states** = output affine
maps (row vectors (α, γ) with f(x) = α·x + γ on the realized region).

**Realized pattern** of layer h at x: s_h(x) ∈ {0,1}^{w_h} with
s_h(x)[j] = 1 ⟺ a_h(x)[j] ≥ 0 (tie convention: nonnegative ⇒ active).
A **pattern prefix** p = (s_1, ..., s_{h−1}) is realized by x if
s_l = s_l(x) for all l < h.

**Domain.** B = [−2, 2]^d (the representation scope, D4). All feasibility
is relative to B. Constraint encoding (as implemented in
run_pilot.py / run_exp002b.py): a pair (a, β) denotes the closed
half-space {x : a·x ≤ β}; the joint constraint of unit j (form g_j =
w·x + β_j... careful: form g_j(x) = M[j]·x + v[j]) with bit s is:
  s = 1 (active, g_j ≥ 0): (−M[j], v[j])   [−M[j]·x ≤ v[j] ⟺ g_j ≥ 0]
  s = 0 (inactive, g_j ≤ 0): (M[j], −v[j])  [M[j]·x ≤ −v[j] ⟺ g_j ≤ 0]
plus the box constraints x_k ≤ 2, −x_k ≤ 2. Note both bits' half-spaces
are closed and their union covers R^d (they agree on the tie hyperplane);
this affects feasibility only through degenerate (lower-dimensional)
regions — see Remark 8.1.

**DADD(N)** (box-restricted): nodes are the reachable carried states,
built level by level: level 1 = {σ_1}; a **joint** (σ, s) at level h is
**feasible** if some x ∈ B realizes a prefix reaching σ and satisfies the
bit-constraints of s on σ's forms at level h (equivalently: the
accumulated closed constraint system, as encoded above, has a point in
B — this is what the exact machinery decides, via the pairwise-intersection
lemma in d = 2); τ_h maps feasible joints to level-(h+1) states; states are
deduplicated by exact equality (M, v).

## 1. Proposition P1 (state sufficiency)

**Statement.** Fix h ∈ [H] and a prefix p = (s_1, ..., s_{h−1}). Define
σ̂_1 = (A_1, b_1) and σ̂_{l+1} = τ_l(σ̂_l, s_l) for l = 1..h−1
(σ̂ depends on p only). Then for every x realizing p and every
l ∈ {h, ..., H+1}:
  a_l(x) = M̂_l x + v̂_l   (where σ̂_l = (M̂_l, v̂_l); for l = H+1 this
  says f_N(x) = α̂·x + γ̂).
Hence the restriction of f_N to the set of inputs realizing p is given by
the recursion from σ̂_h alone: the prefix influences the future only
through σ̂_h.

**Proof.** Induction on l from 1. For any x (no hypothesis needed at
l = 1): a_1(x) = A_1 x + b_1 = σ̂_1(x). Step: assume for some l ≥ 1 that
a_l(x) = M̂_l x + v̂_l. Then, because relu(t) = t for t ≥ 0 and 0 for
t < 0, we have z_l(x) = diag(s_l(x)) a_l(x) componentwise (if
s_l(x)[j] = 1 then a_l[j] ≥ 0 and z = a; if 0 then a < 0 and z = 0).
Therefore
  a_{l+1}(x) = A_{l+1} diag(s_l(x)) (M̂_l x + v̂_l) + b_{l+1}
             = (τ_l(σ̂_l, s_l(x)))(x).
Running this with the realized patterns of x gives a_l(x) = σ̂_l(x) for
all l ≥ h, where σ̂_l for l > h is built from p followed by the realized
patterns — in particular the claim at l = h, H+1. Since σ̂_h is a function
of p alone, two inputs realizing the same prefix share the same σ̂_h and
the same future recursion. ∎

## 2. Proposition P2 (rank-one delta decomposition)

**Statement.** For any level h, state σ = (M, v), pattern s:
  τ_h(σ, s) = (0, b_{h+1}) + Σ_{j : s[j] = 1} (ΔM_j, Δv_j),
  ΔM_j = A_{h+1}[:, j] ⊗ M[j, :],   Δv_j = A_{h+1}[:, j] · v[j],
where ⊗ is the outer product (row i of ΔM_j is A_{h+1}[i, j]·M[j, :]).
The increment of a joint (σ, s) is the sum of the per-active-unit deltas —
edge-local, additive bookkeeping.

**Proof.** diag(s) = Σ_j s[j] e_j e_j^⊤. By bilinearity,
A_{h+1} diag(s) M = Σ_j s[j] (A_{h+1} e_j)(e_j^⊤ M), and e_j^⊤ M = M[j, :]
— zero terms for s[j] = 0. Same for v. ∎

## 3. Proposition P3 (exactness of the DADD)

**Statement.** (i) For every x ∈ B, the realized path
(σ̂_1; s_1(x), ..., s_H(x)) has every joint feasible, and its terminal
state (α̂, γ̂) satisfies f_N(x) = α̂·x + γ̂. (ii) **Merge
well-definedness:** the feasible joints, transitions, and terminal maps
below a level-h state σ are determined by (σ, A_{h+1..H+1},
b_{h+1..H+1}, B) alone. Consequently deduplication by exact state
equality is lossless and DADD(N) computes f_N on B exactly, with descent
cost = one forward pass (the level-h tests are the rows of σ̂_h evaluated
at x, which by P1 are the true pre-activations; each active test adds one
rank-one delta by P2).

**Proof.** (i) x witnesses feasibility of its realized path: at each
level, x ∈ B satisfies the accumulated bit-constraints (active rows have
a_l[j] ≥ 0 hence satisfy (−w, v); inactive have a_l[j] < 0 hence satisfy
(w, −v)) — nonemptiness holds with witness x. The terminal identity is
P1. (ii) τ_h and the constraint generation read only (σ, s, A_{h+1},
b_{h+1}) and the accumulated constraints; semantically, "joint (σ, s)
feasible" means: some x ∈ B realizes a path to σ and meets the s-bits on
σ's forms — a property of σ, s, B and the (path-generated) constraint
sets, whose union is what the implementation stores. Induction over
levels: the sub-structure below σ is generated by the same rules from σ
regardless of the path reaching σ. ∎

## 4. Proposition P4 (dead-branch confluence)

**Statement.** For any level h and any state σ:
  τ_h(σ, 0) = (A_{h+1}·0, A_{h+1}·0 + b_{h+1}) = (0, b_{h+1}),
independent of σ. Hence all states of level h with a feasible
all-inactive continuation conflate at that branch into the single state
(0, b_{h+1}) — the shared "default" from which the continuation is the
forced chain of (0, b) states with forced bits 0 wherever b_{l+1} < 0.

**Proof.** Immediate from the transition formula. ∎
(Empirics: exp-002b; see Lemma 5 for the converse direction that this is
the *only* merging in that population.)

## 5. Lemma (confluence accounting) — licenses the population claim

Fix level h. Let J = set of feasible joints, J = |J|; let
D = |{(σ, 0) ∈ J}| (states with feasible all-inactive continuation);
let S = |{τ_h(σ, s) : (σ, s) ∈ J}| (distinct next states).

**Statement.** S = J − D + [D > 0]  ⟺  every collision at level h is a
dead-branch collision, i.e., whenever two distinct feasible joints have
the same image under τ_h, both are all-inactive joints.

**Proof.** Partition J by image: conflation C = J − S =
Σ_t (|fiber(t)| − 1). By P4 the D dead joints form a single fiber (of the
state (0, b_{h+1})) of size D. (⟸) Assume all collisions are dead. If
D ≥ 1: the dead fiber contributes D − 1 to C; any other fiber is a
singleton (else it would be a non-dead collision) and no live joint lies
in the dead fiber (same reason); so C = D − 1, i.e.
S = J − D + 1. If D = 0 there are no collisions at all, C = 0, S = J.
(⟹) Assume S = J − D + [D > 0], i.e., C = D − [D > 0]. If D ≥ 1: the
dead fiber already accounts for all of C, so every other fiber is a
singleton and the dead fiber contains exactly the D dead joints; any
collision among live joints or between a live and a dead joint would make
C ≥ D. If D = 0: C = 0, all fibers are singletons. ∎

**Corollary 5.1.** The exact identity S = J − D + [D > 0] was verified on
all 54 levels of all 24 exp-002b nets (`verify_deadbranch_all.py`,
`results-deadbranch.json`, all_identity_ok = true). By the lemma, dead-
branch confluence is *exactly* 100% of the exact merging in that
population — upgrading the group-level diagnosis (4 nets) to the full
population. ∎

## 6. Lemma G1 (gauge covariance) — tested by exp-003 (24/24)

**Setup.** Gauge data: for each hidden layer h ∈ [H], a rescaling
λ^{(h)} ∈ R_{>0}^{w_h} and a permutation π^{(h)} ∈ S_{w_h}. Let N′ have
parameters
  A′_1[π^{(1)}(j), :] = λ^{(1)}_j A_1[j, :],  b′_1[π^{(1)}(j)] = λ^{(1)}_j b_1[j];
  A′_h[π^{(h)}(i), π^{(h−1)}(j)] = λ^{(h)}_i A_h[i, j] / λ^{(h−1)}_j,
    b′_h[π^{(h)}(i)] = λ^{(h)}_i b_h[i]   (2 ≤ h ≤ H);
  A′_{H+1}[i, π^{(H)}(j)] = A_{H+1}[i, j] / λ^{(H)}_j,  b′_{H+1} = b_{H+1}.
Define φ_h(M, v) := (Λ^{(h)} P^{(h)} M, Λ^{(h)} P^{(h)} v) for h ≤ H
(Λ = diag λ^{(h)}, P = permutation matrix of π^{(h)}), and bits
correspondence s ↦ s′, s′[π^{(h)}(j)] = s[j].

**Statement.** (a) f_{N′} = f_N on R^d. (b) τ′_h(φ_h(σ), s′) =
φ_{h+1}(τ_h(σ, s)) for h < H, and τ′_H(φ_H(σ), s′) = τ_H(σ, s) for
h = H (the terminal covariance is the identity). (c) Joint feasibility
corresponds: (σ, s) feasible for N ⟺ (φ_h(σ), s′) feasible for N′.
Consequently DADD(N′) is the φ-relabeled DADD(N) — reachable state sets,
joint sets, and transitions correspond exactly level by level — and the
**terminal state sets are exactly equal** (not merely isomorphic): the
multiset of output affine maps is a parameterization-independent
fingerprint within the gauge class.

**Proof.** (a) Induction on h with the claim a′_h[π^{(h)}(i)] =
λ^{(h)}_i a_h[i] (h ≤ H), a′_{H+1} = a_{H+1}. Base: a′_1[π^{(1)}(j)] =
λ^{(1)}_j (A_1 x + b_1)[j] by the definition of A′_1, b′_1. Step:
relu(λ t) = λ relu(t) for λ > 0 (case check t < 0: 0 = λ·0; t ≥ 0:
λ t ≥ 0). Hence z′_h[π^{(h)}(j)] = λ^{(h)}_j z_h[j], and
  a′_{h+1}[π^{(h+1)}(i)] = Σ_{j} A′_{h+1}[π^{(h+1)}(i), π^{(h)}(j)]
    · z′_h[π^{(h)}(j)] + b′_{h+1}[π^{(h+1)}(i)]
  = Σ_j (λ^{(h+1)}_i A_{h+1}[i, j]/λ^{(h)}_j)(λ^{(h)}_j z_h[j])
    + λ^{(h+1)}_i b_{h+1}[i] = λ^{(h+1)}_i a_{h+1}[i].
Terminal: b′_{H+1} = b_{H+1} and the λ's cancel as above with no
rescaling of the output row: a′_{H+1}[i] = a_{H+1}[i]. So f_{N′} = f_N.
(b) φ_1(σ_1) = σ′_1 by construction. Inductively, with M′ = A′_{h+1}
diag(s′) (Λ^{(h)} P^{(h)} M), the row-π^{(h+1)}(i) entry is
  Σ_j A′_{h+1}[π^{(h+1)}(i), π^{(h)}(j)] · s[j] · λ^{(h)}_j M[j, :]
  = λ^{(h+1)}_i Σ_j A_{h+1}[i, j] s[j] M[j, :],
i.e. M′ = φ_{h+1}(A_{h+1} diag(s) M) row by row; identically for v with
the bias term. For h = H there is no λ^{(H+1)}: the λ's cancel and the
output rows are unchanged, giving τ′_H(φ_H(σ), s′) = τ_H(σ, s) exactly.
(c) The bit-constraint of unit j is generated from row j of the state;
φ maps row j to the positively-rescaled, permuted row, and the half-space
{(a, β)} is invariant under (a, β) ↦ (λ a, λ β) for λ > 0. Box
constraints are untouched. By induction over levels the accumulated
constraint sets correspond, so feasibility corresponds, and (with (b))
reachability corresponds. ∎

## 7. Lemma D1 (box-dead invariance, layer 1) — tested by exp-003 (3/3)

**Setup.** Unit j of layer 1 is **box-dead** in N if its form
g_j(x) = A_1[j]·x + b_1[j] < 0 for all x ∈ B (exact corner test suffices:
max of a linear form over B is attained at a corner). Let N′ differ from
N only in (A_1[j], b_1[j]) → (a′, β′), another box-dead form.

**Statement.** (a) f_{N′} = f_N on B. (b) Every feasible level-1 joint of
N and of N′ has bit j = 0; the feasible level-1 bit sets coincide.
(c) τ_1(σ_1, s) = τ′_1(σ′_1, s) for every such joint — the level-2 states
are *exactly equal* — and consequently every reachable state, joint,
transition, and terminal map at levels ≥ 2 is identical between N and N′.

**Proof.** (a) z_1[j](x) = relu(g_j(x)) = 0 on B for N, and likewise for
N′; all pre-activations at layers ≥ 2 are functions of the full z_1
vector, which agrees between N and N′ on B; induction over layers gives
f_{N′} = f_N on B. (b) The bit-1 constraint of unit j is {g_j ≥ 0},
empty on B for both nets; the remaining units' constraints are unchanged.
(c) τ_1(σ_1, s) = A_2 diag(s) σ_1 + b_2: with s[j] = 0 the j-th row of
σ_1 is annihilated in every term of the sum (P2), so the transition is
independent of row j; σ_1 and σ′_1 agree on all other rows. Induction:
levels ≥ 2 depend only on level-2 states and on A_2, ..., A_{H+1},
b_2, ..., b_{H+1}, which are shared. ∎

Note D1 is a **non-gauge** invariance: (a′, β′) is not in general a
rescaled/permuted copy of the original row. Together G1 + D1 show the
DADD quotients out exactly the parameters the function ignores
(never-active-unit incoming weights) and tracks the rest only up to the
natural gauge. Training produced box-dead units in 2 of 4 exp-003 trained
nets — the degeneracy is not exotic.

## 8. Remarks toward C1 (not proved here)

**Remark 8.1 (degenerate pattern regions — the genuine subtlety).**
The feasibility machinery decides nonemptiness of *closed* systems, so a
full pattern p with P_p ∩ B a single point or a lower-dimensional face is
feasible. Its terminal state (α_p, γ_p) agrees with f on P_p only; an
affine map agreeing with f on a lower-dimensional set is **not**
determined by f (extension freedom). Hence the terminal state *set* of
DADD(N) can contain non-function-determined entries when degenerate
feasible patterns exist (e.g., two layer-1 units with forms exactly
negatives of one another make the pattern (1,1) feasible with region
{g = 0}). Consequences for C1: either (i) assume **general position** —
(GP): every nonempty pattern region of N is full-dimensional — under
which Proposition 8.2 holds; or (ii) formulate canonicity as an
isomorphism of labeled transition systems with a correspondence rule for
degenerate states. G1/D1 are immune (exact correspondences regardless of
degeneracy). No degenerate nonempty pattern regions arose in any
experiment to date (generic weights; the pilot's degenerate net has an
always-*on* unit, whose regions are full-dimensional).

**Proposition 8.2 (terminal fingerprint under general position).**
Assume (GP) w.r.t. all feasible patterns of N. Then every terminal state
(α, γ) of DADD(N) is the unique affine map agreeing with f_N on a
full-dimensional subset of R^d, and
  {terminal states} = { f_N|_R : R a maximal affine region of f_N with
  R ∩ B ≠ ∅ },
a **pure function-level invariant** (independent of parameterization
entirely, not just modulo gauge).

**Proof.** Let p be a feasible full pattern with region P = P_p (closed,
convex, by (GP) either empty or full-dimensional) and terminal state
m_p. By P1/P3, m_p agrees with f on P; if P is full-dimensional, m_p is
the unique such affine map, so m_p is determined by f alone. The
interior of P lies in a single maximal affine region R_P (f is affine
with map m_p on the open set int P), and m_p = f|_{R_P} with
R_P ∩ B ⊇ P ∩ B ≠ ∅. Conversely, let R be a maximal affine region with
R ∩ B ≠ ∅ and pick x ∈ R ∩ B. Since R is open and P_x (the region of
x's realized pattern) is a full-dimensional closed convex set containing
x, the ball B_ε(x) ⊆ R meets int(P_x); hence f agrees with m_{P_x} on an
open subset of R, forcing m_{P_x} = f|_R (affine maps agreeing on an
open set are equal). So f|_R appears among the terminal states. ∎

**Status summary.**
- Proved here: P1, P2, P3, P4, Lemma 5 (+ Cor. 5.1 given the exact runs),
  G1, D1, Prop 8.2 (under (GP)).
- Empirically confirmed and now lemma-backed: 100% dead-branch confluence
  (population), gauge-consistency of the DADD quotient, box-dead
  insensitivity (exp-003).
- Open (C1): same-function parameterizations beyond gauge ∪ box-dead —
  the identifiability question (litnote probe in flight) — and the
  treatment of degenerate feasible patterns (Remark 8.1). C1's risk list
  is now: (i) equivalence classes larger than gauge ∪ box-dead;
  (ii) ~~gauge-classes with differing reachable sets~~ (removed by
  G1 + exp-003); (iii) degenerate-pattern terminal states (Remark 8.1,
  handled by (GP) or isomorphism-formulation).
