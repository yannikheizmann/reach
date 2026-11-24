# M003 — The terminal fingerprint theorem (T-FP), the shallow
# correspondence lemmas (N1, DUPE, D1′, D1″, KM), and the C1′ program

Date: 2026-11-16 (revised after exp-006; deep frontier updated after
exp-007). Status: **T-FP, the lemmas, Theorem 4.2 (C1″-shallow — QDADD
canonicity for ALL shallow same-function pairs) and Theorem 4.3
(fixed-width rigidity — the Factoring Lemma REFUTED) are proved
(elementary). The move-group formulation C1′ is refuted as a general
claim (Thm 4.3 + Example 4.4); the direct formulation C1″ replaces it,
proved for shallow nets. UNCONDITIONAL C1″-deep is REFUTED (Example
4.5 + exp-007: same function, level-2 states 4 vs 2, all full-dim;
mechanism = swallowed hyperplane exiting B); T-FP is depth-unconditional;
the CONDITIONAL deep canonicity is now PROVED in the strong form
(Lemma 4.6 gauge-invariance at depth + Corollary 4.7 via BBM-P +
Corollary 4.8 via the GM identifiable regime — the conditions are
load-bearing: they excise the Example 4.5 stratum); the open remainder
is the weakest sufficient condition.**
All statements are for strictly-layered ReLU networks over exact ordered
fields; B = [−2,2]^d throughout (any full-dimensional closed box works).
Empirical cross-checks (exp-003, exp-004, exp-005, exp-006, exp-007 —
all pre-registered predictions confirmed exactly, with the exp-007
P-B5 naive-junk miss recorded in the experiment's analysis) are cited,
not used, in the proofs.

Companion to M002 (P1–P4, Lemma 5, G1, D1, Remark 8.1, Prop 8.2 —
whose notation we inherit).

## 0. The quotient structure (definitions)

For a full pattern p of N (a full activation-pattern assignment along a
feasible path), let P_p ⊆ R^d be its closed sign-constraint region
(globally defined via the masked forms; by the P1/P3 induction, f_N = m_p
on P_p, where m_p is the terminal state / output affine map of p), and
let `dim(p) := dim(P_p ∩ B)` (exact: implementable by the
implicit-equality vertex test `dim2d` of exp-004 — our regions ∩ box are
always bounded polyhedra).

- **Feasible** (as in the machinery): P_p ∩ B ≠ ∅ (closed nonemptiness).
- **Full-dimensional joint/state**: a joint (or a state, via a realizing
  path) is *full-dim* if it has a realizing path along which every
  accumulated joint has `dim = d`; otherwise *degenerate-only*.
- **QDADD(N)**: the box-DADD restricted to full-dim joints, full-dim
  states, and full-dim edges; terminal values retained.
- **Fingerprint** FP(N) := the set of full-dim terminal states of
  DADD(N) — equivalently (Lemma 1.2 below) of QDADD(N).

Two boundary lessons forced these definitions (both derived by hand,
both to be verified mechanically in exp-005):

**(L1) Thin-face exclusion.** A pattern region can be full-dimensional in
R^d yet intersect B only in a face (e.g., a lone unit σ(x₁−2): region
{x₁ ≥ 2}, intersection with B = the face {x₁ = 2}). Its terminal map
(x₁ ↦ x₁−2) is then determined by f OUTSIDE B, where two box-equal
functions may differ. Witnessing must therefore test `dim(P_p ∩ B) = d`,
not dim(P_p). With this, the σ(x₁−2) net and the zero net (equal on B)
both have FP = {zero map} ✓. exp-004's `full_dim_witness` computed
exactly `dim(P ∩ B) = 2` — its results are instances of the correct
definition.

**(L2) Junk lives only in degeneracy (so far).** Every discovered
failure of naive canonicity funnels through lower-dimensional
structure: the dupe pair's extra terminal states are degenerate-only
(exp-004); the KM move's joint-set differences live in thin/degenerate
combos (§3, KM); the σ(x₁−2) thin face is dim-1. No full-dim structure
has ever failed to correspond.

## 1. Theorem T-FP (terminal fingerprint — unconditional)

**Definition.** For a maximal affine region R of f_N (a maximal set on
which f_N is affine; R is relatively open, convex), say R is *B-substantial*
if dim(R ∩ B) = d.

**Theorem 1.1 (T-FP).** For every net N:
  FP(N) = { f_N|_R : R a maximal affine region of f_N, B-substantial }.
Consequently, if f_N = f_{N′} on B (any architectures, any widths, any
depths), then FP(N) = FP(N′).

**Lemma 1.2.** A terminal state m of DADD(N) is full-dim iff it is
reached by some full pattern p with dim(P_p ∩ B) = d. (Trivial from the
definitions and P3: the accumulated region of a realizing path equals
P_p ∩ B at the terminal level.)

**Proof of Theorem 1.1.**
(⊆) Let m ∈ FP(N), witnessed by p with dim(P_p ∩ B) = d. U :=
int(P_p ∩ B) is nonempty and open; f_N = m on U ⊆ B. Let R be the
maximal affine region of f_N containing U (well-defined: f_N is affine
with map m on the open set U; take the maximal such region). Then
m = f_N|_R as affine maps (both agree on U). Moreover
dim(R ∩ B) ≥ dim(U... precisely: U ⊆ R ∩ B and U is open, so R ∩ B has
nonempty interior, i.e., R is B-substantial. Hence
m ∈ {f_N|_R : R B-substantial}.

(⊇) Let R be a B-substantial maximal affine region. The union of the
pre-images of all unit boundary hyperplanes along all masked levels has
empty interior (finitely many hyperplanes), while int(R ∩ B) ≠ ∅; pick
x ∈ int(R ∩ B) avoiding all of them (all realized signs strict along
x's path). The realized pattern p_x of x then satisfies: an open ball
W ∋ x has W ⊆ P_{p_x} (strict signs persist locally) — so
dim(P_{p_x} ∩ B) = d, i.e., p_x is a full-dim witness, feasible (x
itself witnesses), and f_N = m_{p_x} on P_{p_x} ∋ W ⊆ R; two affine maps
(m_{p_x} and f_N|_R) agreeing on the open W are equal. So
f_N|_R = m_{p_x} ∈ FP(N). ∎

**Corollary 1.3 (soundness, exact and computable).** If FP(N) ≠ FP(N′)
then f_N ≠ f_{N′} on B. FP is computable exactly by the DADD machinery
(exp-004 utilities) in finitely many exact steps.

**Remark 1.4 (sound but NOT complete — the bound).** f = |x₁| and
g = −|x₁| (both ReLU-realizable, e.g. as [2,2,1] nets with forms
x₁, −x₁ and output weights (1,1) resp. (−1,−1)) have
FP(f) = FP(g) = {x₁, −x₁} (the both-active pattern's map (0,0) is
degenerate-only — dropped), yet f ≠ g on B. So FP-equality does not
imply function-equality: the fingerprint is a sound one-way
certificate. (To be mechanically instantiated in exp-005.)

**Remark 1.5 (novelty positioning — honest; updated after
VERIFY-003).** Closest prior:
Grillo–Montúfar (arXiv:2605.03601, Lemma 2.1) give a function-side
normal form in the generic regime (canonical polyhedral complex +
tropical facet weights + one affine piece per region) — as an INVARIANT
this is stronger (determines the function, up to one global affine
map) but requires their genericity package (supertransversal,
cancellation-free, LRA, cTPIC — verified verbatim, VERIFY-003 B1);
moreover their Prop 3.19 (breakpoint complex + weighted geometry
function-determined in the generic regime) is the generic-regime
analogue of T-FP. Computability (VERIFY-003 B3): their constructions
are effective in principle (complexes/weights computable from the
parameter) but the paper packages no algorithm — its identifiability
theorems are existential open-set arguments (citing Rolnick–Kording's
algorithm only for last-layer steps); Ramakrishnan's shallow minimal
form, by contrast, IS explicitly computable (his §6 code).
T-FP is weaker as an invariant (sound, not complete) but (a)
unconditional — no genericity, any depth/width, degenerate nets fine;
(b) exactly computable via the box-DADD machinery with effective
feasibility; (c) the degenerate/quotient analysis (which parts of the
naive terminal set are canonical, which are junk) appears new. The
diagram-level program (C1′, §4) extends beyond their function-side
normal form to the layered reachable-state structure, which they do
not treat. TADS declines canonicity.

## 2. Lemma N1 (negation-complement; iff form) — exp-004 T-pair

**Setup.** Shallow nets (H = 1) N = (A, b, v, C) and
N̄ = (−A, −b, v, C̄) (f = v σ(Ax + b) + C).

**Lemma 2.1 (N1).** The following are equivalent:
  (i) f_{N̄} = f_N on R^d;
  (ii) v·A = 0 and C̄ = v·b + C;
  (iii) the box-DADDs correspond under the map
       (σ, s) ↦ (−σ, 1−s):
       σ̄_1 = −σ_1 (level-1 states), feasible joint bit-sets correspond
       by bitwise complement, each corresponding joint's terminal state
       is IDENTICAL (terminal sets exactly equal).
Moreover (iii)'s correspondence is not a gauge element (the rows are
negatively rescaled; G1 allows λ > 0 only).

**Proof.** (i)⟺(ii): σ(−t) = σ(t) − t (case check), so
f_{N̄}(x) = v σ(−Ax−b) + C̄ = v σ(Ax+b) − v(Ax+b) + C̄. Equality with
f_N for all x ⟺ the affine remainder vanishes ⟺ vA = 0 ∧ C̄ − vb = C.
(ii)⟹(iii): σ̄_1 = (−A, −b) = −σ_1 ✓. Feasibility: the bit-constraint of
unit j with bit s_j on form g_j is the closed half-space {g_j ≥ 0}
(s_j = 1) resp. {g_j ≤ 0} (s_j = 0); under (g_j, s_j) ↦ (−g_j, 1−s_j)
the half-space is unchanged (−g_j ≥ 0 ⟺ g_j ≤ 0, and vice versa; box
untouched). Terminals: with diag(1−s) = I − diag(s),
  τ̄(−σ₁, 1−s) = v diag(1−s)(−A)x + v diag(1−s)(−b) + C̄
  = v diag(s)A x + v diag(s)b + (−vA)x + (C̄ − vb)
  = v diag(s)A x + v diag(s)b + C = τ(σ₁, s),
using exactly (ii). (iii)⟹(ii): the terminal states at the all-active
and all-inactive joints pin the same relations (evaluate the displayed
identity at s = 1 and s = 0). ∎

**Remark 2.2.** N1 is the σ(x)−σ(−x) mechanism of Ramakrishnan
(2604.14037), realized at the DIAGRAM level: the function-equality
conditions and the diagram-correspondence conditions coincide — the
DADD quotient has exactly the symmetry the function has. Verified
exactly on the twin parameters (exp-004). N1 composes with G1
(gauge-after-negation); the shallow correspondence group is generated
by G1 ∪ N1 ∪ DUPE ∪ free-parameter moves (D1, D1′, D1″, KM).

**Lemma 2.3 (N1′ — subset negation; the general form).** Shallow net
N = (A, b, v, C); subset S of units; define N′ by negating the forms
and biases of exactly the units in S (A′[i] = −A[i], b′[i] = −b[i] for
i ∈ S; unchanged otherwise), keeping v, and setting
C′ = C − Σ_{i∈S} v_i b_i. Then:
  (i) f_{N′} = f_N on R^d ⟺ Σ_{i∈S} v_i A[i] = 0 (and then C′ as
      given);
  (ii) under those conditions the box-DADDs correspond: level-1 rows
      negate on S, feasible joints correspond by bitwise complement
      on S (identity outside), and terminal states are EXACTLY EQUAL.
**Proof.** (i): on S use σ(−g) = σ(g) − g; the remainder is
(Σ_S v_i A[i])x + Σ_S v_i b_i + (C − C′), vanishing identically iff
(i). (ii): half-space correspondence as in N1 (bit s_i ↔ 1−s_i on S
gives the same closed half-space); terminal: linear part
Σ_{i∈S} v_i(1−s_i)(−A[i]) = Σ_S v_i s_i A[i] − (Σ_S v_i A[i]) = Σ_S
v_i s_i A[i] by (i); constant: Σ_S v_i(1−s_i)(−b_i) + C′ = Σ_S v_i s_i
b_i − Σ_S v_i b_i + C′ = Σ_S v_i s_i b_i + C ✓ equal to N's. ∎
(N1 = the case S = all units; exp-004's T-pair is the verified
instance. For Theorem 3 of Ramakrishnan the relevant same-function
pairs are exactly of this shape at reduced form — VERIFY-003 A4.)

## 3. The free-parameter lemmas (D1 recap; new: DUPE, D1′, D1″, KM, CA)

**Lemma 3.1 (DUPE — proportional-form weight moves).** Shallow net;
units i, j with proportional forms g_i = λ g_j (λ > 0; includes
identical, λ = 1). Then replacing output weights (v_i, v_j) by any
(v′_i, v′_j) with λ v_i + v_j = λ v′_i + v′_j preserves f on R^d
(σ(λg) = λσ(g)). Diagram effect: mixed patterns (s_i ≠ s_j) have region
{g_j = 0} ∩ B — degenerate (dim ≤ d−1); all full-dim patterns have
s_i = s_j, and their terminal maps depend on (v_i, v_j) only through
λv_i + v_j. Hence: QDADDs (states, full-dim edges, terminals) are
IDENTICAL; the naive DADD differs at most by degenerate-only terminal
states (each side's mixed-pattern maps are affine extensions off the
tie hyperplane — the M002 Remark 8.1 freedom). Verified exactly
(exp-004 D-pair: 8 vs 4 naive terminal states, 4 = 4 after quotient).

**Lemma 3.2 (D1′ — box-alive, output-dead).** Shallow net; unit j with
g_j > 0 on all of B (box-alive) and v_j = 0. Replacing (A[j], b[j]) by
any other box-alive form changes: level-1 state (row j only); nothing
else — bit j is forced to 1 in every feasible joint of both nets, its
constraint is B-slack (imposes nothing within B), and its terminal
contribution is v_j = 0. QDADDs identical except the free row;
terminals exactly equal.

**Lemma 3.3 (D1″ — zero immediate column, any depth).** At any depth,
if A_{h+1}[:, j] = 0 (the unit feeds nothing at the next layer) and the
unit's masked form is box-constant sign (box-dead: D1; box-alive:
D1′ argument), then its form-parameters are free: level-h states differ
in row j; levels ≥ h+1 and all terminals exactly equal; full-dim joint
structure over the other units' bits preserved.

**Lemma 3.4 (KM — output-dead kink moves).** Shallow net; unit j with
v_j = 0, form g_j arbitrary. Replacing g_j by ANY other form g′_j
(kink moved anywhere, even across B) preserves f on B. Diagram effect
at the naive level: the feasible JOINT SET changes (the bit-s_j combos
are re-carved; a combo can vanish or become thin). At the QDADD level:
preserved. Proof sketch: fix the other units' bits s_{−j} and let
R = R(s_{−j}) (full-dim case). The edge σ₁ → T (T = terminal of
s_{−j}, independent of s_j since v_j = 0) exists in QDADD(N) iff some
s_j gives a full-dim joint. R is full-dim convex; the hyperplane
{g′_j = 0} cannot make BOTH sides R ∩ {±g′_j ≥ 0} interior-empty
(R ⊆ hyperplane is excluded); so some bit value yields a full-dim
joint with the SAME terminal T. Conversely symmetric. Terminals are
untouched (v_j = 0). ∎ (Mechanical verification queued: exp-005 —
including the case where a FULL-DIM combo is killed and the edge
survives via the complementary bit.)

**Lemma 3.5 (CA — constant-unit absorption).** Shallow net; unit j
with A[j] = 0 (constant form g_j ≡ b_j). Replacing v_j by 0 and C by
C + v_j σ(b_j) preserves f on R^d. Diagram effect: terminal maps are
EXACTLY EQUAL — when b_j > 0 the unit is always active and
contributes v_j b_j to the constant part, which the new C′ = C + v_j b_j
absorbs identically; when b_j < 0 it is always inactive (contributes 0,
σ(b_j) = 0); when b_j = 0 both bit values are feasible everywhere,
contribute v_j·0, and merge. Level-1 states differ in row j; the unit's
constraint is either slack (b_j ≠ 0: bit forced, half-space = ∅ or
all of R^d within the box) or vacuous (b_j = 0: both bits feasible
everywhere). QDADD state graph + terminals preserved. ∎
(This is generator (c)/Lemma 11(2) of Ramakrishnan — VERIFY-003 A2;
needed as a separate generator because ∼ includes it.)

**Remark 3.6 (the general frontier: swallowed kinks).** At depth,
output-dead units whose kink is "swallowed" only via deeper CANCELLATION
(A_{h+1}[:,j] ≠ 0 but the downstream combination vanishes at the
output) change INTERMEDIATE states (the row propagates into level-(h+1)
masked forms) while leaving f and terminals untouched. This is exactly
BBM's condition-P(c) territory: intermediate-state canonicity
genuinely requires kink-propagation-type conditions. External
confirmation: Grillo–Montúfar's generic regime is defined by
supertransversality + cancellation-free (every facet's weight
decomposition has no cancellation — verbatim, 2605.03601 Def 3.1/Lemma
3.7) + LRA (no zero-weight facets on the domain) — precisely this
condition family (VERIFY-003 B1). NOT claimed here; flagged as the
deep-net open problem (exp-006 territory).

## 4. C1″ — the refined central claim (revised 2026-11-16 after
## exp-006: the move-group formulation C1′ is refuted; the direct
## formulation is proved for shallow nets)

**The invariant object.** QDADD(N) (§0) — full-dim reachable states,
full-dim edges, terminal affine maps. After exp-006 the correspondence
is defined DIRECTLY, not via move chains:

- **C1″ (abstract-graph canonicity).** f_N = f_{N′} on B (any
  architectures, any widths) implies QDADD(N) ≅ QDADD(N′) as abstract
  level-graded graphs with terminal VALUES exactly equal (source ↦
  source, terminal ↦ the terminal with the same affine map). State
  VALUES at non-terminal levels are NOT required to correspond.
- **Level 1 (proved): the terminal fingerprint FP(N)** —
  function-determined unconditionally (T-FP), sound not complete
  (Remark 1.4). For shallow nets this is the whole graph (Thm 4.2).
- **Level 2 (open formulation): the joint-labeled refinement.** A
  complete invariant must retain enough joint information to
  reconstruct f|_B (Remark 1.4's |x₁| vs −|x₁| pair has IDENTICAL
  QDADDs — same forms, same full-dim edges, same terminal set —
  differing only in the joint→terminal assignment), yet must drop
  garbage bits (KM moves change the joint sets of output-dead units).
  The reconciliation — a canonical choice of which test structure to
  retain, invariant under DUPE/KM (which change which units are
  output-dead) — is the precise open formulation problem.

**Theorem 4.1 (move-chains ⟹ correspondence — a sufficient-condition
toolkit, not the definition).** Let N, N′ be same-width shallow nets
with f_N = f_{N′} on ALL of R^d, and suppose the pair is connected by a
finite composition of the moves {gauge G1, DUPE 3.1, KM 3.4, CA 3.5,
N1′ 2.3 (and inverses)}. Then their QDADDs correspond at Level 1 with
EXACT terminal-state equality, and at Level 2 under the move-induced
joint correspondences. [Proof: each generator's lemma, composed; the
correspondences compose along the move chain.] This is the verified
mechanism behind every DOCUMENTED same-function pair (twins, dupes —
exp-004) — but Theorem 4.3 shows it cannot be the general route:
same-function pairs need not be move-connected at all.

**Theorem 4.2 (C1″-shallow — canonicity for ALL shallow same-function
pairs; immediate from T-FP).** Let N, N′ be shallow (H = 1) ReLU nets —
any widths, equal or not — with f_N = f_{N′} on B. Then:
  (i) QDADD(N) has exactly one level-1 state, and it is full-dim;
  (ii) the full-dim edge set of QDADD(N) is exactly
       {(σ₁, T) : T ∈ FP(N)} — the complete star onto the fingerprint;
  (iii) the terminal states with values are exactly equal:
        FP(N) = FP(N′) (= {f|_R : R B-substantial}).
Hence QDADD(N) ≅ QDADD(N′) as abstract level-graded graphs with
terminal values. Level-1 state VALUES are not claimed to correspond
(and cannot, in general — Example 4.4).

**Proof.** (i): a shallow net has the single masked-form tuple
σ₁ = (A, b). Pick x ∈ int(B) off all unit hyperplanes {g_j = 0}
(finitely many; int(B) ≠ ∅); the strict-sign pattern s(x) has
P_{s(x)} ⊇ an open ball around x, so the level-1 joint (σ₁, s(x)) is
full-dim. (ii): a QDADD edge out of σ₁ is a full-dim joint (σ₁, s)
with target τ(σ₁, s); full-dim means dim(P_s ∩ B) = d, so the target
is full-dim-witnessed, i.e. in FP(N) (Lemma 1.2). Conversely each
T ∈ FP(N) has a full-dim witness pattern s (Lemma 1.2) — its level-1
joint is that same (σ₁, s), full-dim — so the edge σ₁ → T exists.
(iii): T-FP, Theorem 1.1 with its consequence (the B-restriction is
handled inside T-FP: two affine maps agreeing on an open subset of B
are equal). Isomorphism: source ↦ source, T ↦ T. ∎

**Theorem 4.3 (fixed-width rigidity — the Factoring Lemma is FALSE).**
There exist θ₁, θ₂ ∈ Ω(2, 3, 1) with f_{θ₁} = f_{θ₂} on ALL of R²
which are NOT connected by any finite composition of the moves
{G1, DUPE 3.1, KM 3.4, CA 3.5, N1′ 2.3} (each of which preserves
width). Concretely: the orbit of θ₁ under the move set equals its
gauge orbit, and θ₂ lies outside it.

**Proof.** θ₁: A rows (1,0), (−1,0), (0,1); b = (0,0,0); v = (1,−1,1);
C = 0. (1) The products va_i := v_i·a_i are (1,0), (1,0), (0,1):
every nonempty subset sum has both coordinates ≥ 0 and at least one
> 0 — so N1′ is applicable only with S = ∅. (2) θ₁ has no dead rows
(v_i ≠ 0), no constant forms (a_i ≠ 0), and no positive-proportional
form pair: (1,0) vs (−1,0) forces λ = −1 < 0; (1,0), (0,1) and
(−1,0), (0,1) are non-proportional. (3) Applicability at θ₁: DUPE
needs a proportional pair — none (2); KM and DUPE-split need a dead
row — none, and only DUPE-merge could create one (2); CA needs a
constant form — none (2); N1′ needs a nonempty zero-sum subset — none
(1). Only G1 (gauge + permutation) applies. (4) G1 preserves all of
(1)–(2): the products va_i are gauge-invariant (v_i/λ_i · λ_i a_i),
and liveness, non-constancy, and the proportionality structure are
preserved (λ > 0). Induction on chain length: the orbit of θ₁ is
exactly its gauge orbit. (5) The sign-normalized direction multiset is
gauge-invariant: θ₁ has {(1,0)×2, (0,1)×1}; θ₂ (Example 4.4) has
{(0,1)×1, (1,1)×2}. Multisets differ, so θ₂ ∉ Orbit(θ₁). ∎
(The applicability facts (1)–(2), the direction multisets, and every
consequence cited below are mechanically verified in exp-006 —
predictions P-E1..P-E7, all confirmed exactly, exact arithmetic.)

**Example 4.4 (the E-pair — same function, QDADD-isomorphic,
move-DISCONNECTED; exp-006, all predictions confirmed).**
θ₂: A rows (0,−1), (−1,−1), (1,1); b = (0,0,0); v = (1,−1,1); C = 0.
Both nets compute f = x₁ + σ(x₂) on all of R²: θ₁ via
σ(x₁) − σ(−x₁) = x₁; θ₂ via σ(−x₂) + σ(x₁+x₂) − σ(−x₁−x₂)
= σ(−x₂) + (x₁+x₂) = x₁ + σ(x₂). Exact sampling confirms (P-E1), and
the difference net θ₁ ⊖ θ₂ (width 6) is already-reduced paired form
with aᵢ ∈ {(1,0), (0,1), (−1,−1)}, Σaᵢ = 0, all bᵢ = 0, C_r = 0 —
Ramakrishnan Thm 3 case 2 — and computes exactly zero on B (P-E7).
They are not gauge-related (P-E2). Their fingerprints are exactly
equal: FP = {((1,1),0), ((1,0),0)} (P-E3); by Theorem 4.2 their
QDADDs are isomorphic with equal terminal values (P-E5) — a
C1″-shallow instance. Their NAIVE terminal sets differ (6 = 6;
θ₁-only {(2,0),(0,1)}, θ₂-only {(2,2),(0,−1)}, shared junk
{(2,1),(0,0)} — P-E4): the naive DADD is not canonical, and junk
overlaps only partially across parameterizations (L2 sharpened). But
no move chain relates them (Theorem 4.3): the cancellation machinery
lives at DIFFERENT hyperplanes ({x₁=0} vs {x₁+x₂=0}) and the move set
is direction-rigid. Same function does not factor through moves.

**Example 4.5 (the swallowed-kink family — unconditional C1″-deep is
FALSE; exp-007 Part B, all pre-registered predictions confirmed, exact).**
Nets [2,2,3,1]: L1 u₁ = x₁+δ, u₂ = x₂; L2 rows (1,−1), (1,−1), (0,1)
(the first two DUPLICATE), b₂ = 0; out W = (1,−1,1), C = 0. For every
δ the function is σ(x₂) GLOBALLY: σ(u₁−u₂) − σ(u₁−u₂) + σ(σ(x₂)) =
σ(σ(x₂)) = σ(x₂). The u₁-kink is output-SWALLOWED via the duplicate
level-2 pair (A₂[:,1] ≠ 0, so D1″ does not apply — Remark 3.6's
scenario). On B = [−2,2]²:
- δ = 0 and δ = ½: hyperplane {x₁ = −δ} CROSSES B: 4 feasible
  level-1 patterns, 4 level-2 states (one per pattern; all
  full-dim-reachable); the two nets' level-2 keys biject (s₁ ↦ s₁) and
  their full-dim path sets are EQUAL (13 = 13) — the QDADD
  correspondence HOLDS across the in-box move.
- δ = 5: u₁ = x₁+5 ∈ [3,7] on B: bit s₁ FORCED; only 2 feasible
  level-1 patterns, hence **2 level-2 states** (all full-dim-reachable,
  3 full-dim paths) — versus 4 for δ = 0.
Same function (globally), NON-isomorphic QDADDs: the abstract
level-graded graphs differ at level 2 in full-dim structure. Hence:
same function does NOT determine intermediate QDADD structure at
depth — C1″-deep is FALSE without conditions. The control isolates the
mechanism: the failure is the BOX-REGIME change (swallowed hyperplane
exiting B, forcing a bit and collapsing the level-1 pattern
structure), NOT the swallowed-kink move itself (in-box: correspondence
holds). Three further mechanical facts (exp-007, P-B5): (i) the three
FINGERPRINTS are exactly equal — {((0,0),0), ((0,1),0)} = FP(σ(x₂)),
matching the shallow reference net: T-FP is function-canonical at
depth precisely where intermediates fail; (ii) the NAIVE terminal sets
differ (9 / 9 / 2 states) and the δ=½ junk carries the free bias
(±½ constants) — degenerate-path junk is parameterization-unstable at
depth, reinforcing the necessity of the full-dim quotient; (iii) the
δ=5 net's naive set equals its fingerprint exactly (the diagonal
junk-paths become B-infeasible when the hyperplane exits).

**Status after VERIFY-003 + exp-006 (2026-11-16, revised):**
Ramakrishnan's Theorem 3 (verified verbatim, first-hand) classifies the
GLOBAL shallow same-function relation via the difference net: same
function ⟺ same ∼-class OR the reduced difference net is the
σ(x)−σ(−x) paired form with Σa_i = 0 ∧ Σb_i + C = 0; ∼ is generated
by {duplicate merging, output-dead row freedom, constant absorption}
on top of the gauge H_n — i.e. EXACTLY our {DUPE, KM, CA, G1}.
Consequences, now final:

- **Move-connected pairs are a THEOREM** (his Thm 3 + Theorem 4.1 with
  {G1, DUPE, KM, CA}: the ∼-part; with N1′: pure-negation pairs — the
  twins are the verified instance).
- **The FACTORING LEMMA IS REFUTED** (Theorem 4.3 + Example 4.4): his
  case-2 governs the DIFFERENCE NET's class, NOT pair connectivity.
  The move-group formulation of Level-2 canonicity (C1′) is thereby
  dead as a general claim — a same-function pair can be
  move-disconnected, so "move-induced correspondence" cannot define
  canonicity.
- **Shallow canonicity is delivered DIRECTLY: Theorem 4.2
  (C1″-shallow) — ALL shallow same-function-on-B pairs, any widths,
  unconditionally.** No move analysis needed; T-FP carries it. This is
  the program's first full canonicity theorem at the diagram level.
- **Varying-width connectivity (remark, open, not needed for C1″):**
  if nets may be padded with dead rows and DUPE-splits of freed dead
  rows into opposite-weight live pairs are allowed, the obvious
  obstruction (per-form-class live-weight profile) dies: N1′ applied
  with rescaled forms (e.g. S = {(2g,+1), (−g,+2)}) transfers net
  class-weight. No invariant is known that would keep θ₁ from θ₂
  under such padding; no claim either way.
- **Box caveat (scope honesty; RESOLVED by exp-011/M004 §5):** his
  classification is
  for GLOBAL equality (ρ: Ω → C⁰(R^m, R^k), verified).
  Same-function-on-B is strictly coarser; the box-generators (D1
  box-dead, D1′ box-alive-output-dead) lie OUTSIDE his theorem, and
  completeness of {G1, DUPE, KM, CA, N1′, D1, D1′} for BOX-equality was
  ours to prove or disprove. ANSWERED: that list is NOT complete —
  two further box-relators are required and sufficient (M004 §5:
  OR = orientation flip with affine-channel compensation; RAₖ =
  affine-channel re-anchoring; CA, N1′, D1′ subsumed), giving the
  box-completeness theorem for ≡_B at ALL widths (M004 Theorem 3;
  exp-011: 3280/3280 chains, 2076 pair replays, 0 failures; the
  E-pair itself is a 9-move box-chain). Note Theorem 4.2 already
  covers box-equal pairs at the QDADD level regardless.

**The deep frontier after exp-007 (2026-11-16, all predictions
verified, exact).**
- **T-FP is depth-unconditional** (the proof of Thm 1.1 never used
  shallowness; Example 4.5 is a depth-2 mechanical instance: three
  parameterizations, one fingerprint, equal to the shallow
  reference). The TERMINAL level of the DADD is a computable,
  function-canonical invariant at every depth.
- **Unconditional intermediate-state canonicity is REFUTED**
  (Example 4.5): same function does not determine the intermediate
  QDADD. The DADD's intermediate levels are canonical for the
  PARAMETERIZATION'S INTERNAL COMPUTATION (move-class-canonical —
  Theorem 4.1's toolkit), not for the function. This two-level
  semantics — terminals track the function, intermediates track the
  computation — is the honest content of the H001 arc at depth.
- **Positive depth instance:** the N1 negation-complement transplanted
  to level 2 (exp-007 Part A: [2,2,3,1], v·A₂ = 0, C′ = v·b₂ + C)
  closes level-by-level: level-1 states identical, level-2 states
  negated, joints complemented, per-path dims identical, terminal sets
  exactly equal (7/7 predictions). Regime-preserving moves with
  layer-local conditions preserve the QDADD correspondence at depth —
  the E-pair lesson (direct correspondence, not move-chains) is not
  the whole story: at depth, conditions matter.
- **Refined conditional claim (C1″-deep-cond): RESOLVED in the strong
  form below** — same function on B + BBM conditions P
  (box-adapted) ⟹ isomorphic QDADDs (Corollary 4.7); same function +
  GM identifiable regime ⟹ isomorphic QDADDs (Corollary 4.8). These
  conditions are now known to be LOAD-BEARING: they exclude the
  Example 4.5 mechanism (swallowed kinks) a priori. The precise
  weakest condition (kink visibility alone? regime preservation?)
  is open; the natural next probe is a cancellation-free
  same-function deep pair search.

**Lemma 4.6 (gauge-invariance of the deep QDADD — the bridge lemma;
proved, and mechanically verified at depth by exp-008, all
predictions).** Let N be a strictly-layered ReLU net and g a GAUGE
ELEMENT in the sense of BBM Def 3 (our G1): for each hidden level h a
permutation φ_h of the level-h units and STRICTLY POSITIVE scalars
λ_h (trivial at input and output levels). The gauged net N′ = g·N:
N′'s level-h unit j is N's unit φ_h(j) with its producer row and bias
rescaled by λ_{h,j} > 0, and every consumer column compensated
(column j = N's column φ_h(j) divided by λ_{h,j}; output biases
unscaled). Then:
(i) f_{N′} = f_N on all of R^d (BBM Prop 4; σ(λu) = λσ(u) for
    λ > 0, induction over levels).
(ii) For every level h and pattern-path p = (s₁,…,s_{h−1}) of N with
    the relabeled path p′ = (φ₁s₁,…,φ_{h−1}s_{h−1}) of N′ (bit
    relabeling only — NO flips, because λ > 0): the level-h
    masked-form state of N′ at p′ is T_h applied to that of N at p,
    where T_h = (rows scaled by λ_h and permuted by φ_h) if level h
    is gauged and T_h = IDENTITY otherwise — the lower-level gauge
    CANCELS at the interface. In particular if level h is not gauged,
    the level-h state keys are LITERALLY EQUAL at corresponding
    paths.
(iii) Accumulated regions are literally identical at corresponding
    (path, bits): {λ_j g_{φ(j)} ≥ 0} = {g_{φ(j)} ≥ 0}.
(iv) Terminal state keys and terminal maps are literally equal.
Hence QDADD(N) ≅ QDADD(N′) with equal terminal values, and
FP(N) = FP(N′).

Proof. (i) is standard. For (ii)–(iv), induct on levels with the
interface computation: suppose the level-h masked forms correspond
via (M′, v′) = (ΛΦM, ΛΦv). The level-(h+1) masked forms at
(p′, φ(s)) vs (p, s) have i-th row
W′[i,:]·diag(φ(s))·M′ = Σ_j W[i,φ(j)]/λ_j · s_{φ(j)} · λ_j M[φ(j),:]
= Σ_j W[i,φ(j)]·s_{φ(j)}·M[φ(j),:] = W·diag(s)·M —
the λ's cancel between the compensated consumer column and the
rescaled producer row, and the permutation un-permutes between the
column index and the bit index; the bias term is identical (level
biases are untouched by a level-h gauge), with T_{h+1} applied on top
if level h+1 is itself gauged. (iii) is positivity of λ. (iv): the
output consumers compensate the same way, and C is unscaled. ∎
Mechanical instance: exp-008 ([2,3,2,1]; level-1 gauge λ = (2,3,½),
φ = swap; compound level-2 gauge λ = (3,¼)): level-2 keys literally
equal under the level-1 gauge (7 = 7), renamed as expected under the
level-2 gauge, all accumulated regions/dims identical (14 = 14 full
patterns), terminal keys literally equal (naive sets 10 = 10 = 10,
junk included), fingerprints equal. (The first run failed P-1
function equality — a net-literal typo, caught by the pre-registered
check; fixed and re-run: all predictions.)

**Corollary 4.7 (C1″-deep-P — conditional canonicity at depth, BBM
route).** Let N, N′ be strictly-layered ReLU nets with IDENTICAL
layer widths, both satisfying the box-adapted conditions P of BBM
(Def 5 with Ω := B: (a) full row rank at every hidden layer — which
forces non-increasing widths toward the output in their indexing;
(b) every hidden hyperplane meets the interior of the next level's
reachable set; (c) every kink is propagated to the output; (d) no
hyperplane is swallowed). If f_N = f_N′ on B, then QDADD(N) ≅
QDADD(N′) as abstract level-graded graphs, with terminal state keys
and maps literally equal at corresponding paths. Proof: BBM Thm 7
(verified firsthand, VERIFY-002; conditions P are equivalence-invariant,
their Prop 6) gives N′ = g·N for a Def-3 gauge element g; apply
Lemma 4.6. ∎ (Dependencies: external BBM Thm 7 + our Lemma 4.6.)

**Corollary 4.8 (C1″-deep-generic — GM route).** For every
architecture with hidden widths nᵢ ≥ 2 there is a nonempty open set
of parameters satisfying GM's generic regime on a full-dimensional
polytope (their Thm 4.10) and an open set of OUTRIGHT identifiable
parameters (their Thm 4.13: any same-function parameter, of any
genericity, is gauge-equivalent). If N is identifiable (in their
Thm 4.13 set) and N′ computes the same function (in GM's convention
as recorded in VERIFY-003 B2 — global equality in their setting,
which is stronger than box-equality and thus still within scope),
then QDADD(N) ≅ QDADD(N′) with equal terminal values. Same proof
shape: GM gives gauge-equivalence; Lemma 4.6 converts it. ∎

**Remark 4.9 (coherence with the refutation; sharpness).** Example
4.5's swallowed-kink family lies OUTSIDE both corollaries: it
violates BBM P.a (the [2,2,3,1] widths increase toward the output;
A₂ is not full row rank) and P.c / GM cancellation-freeness (the u₁
kink is swallowed by duplicate level-2 rows). The unconditional
refutation (Example 4.5) and the conditional canonicity theorems
(4.7, 4.8) are therefore CONSISTENT: the conditions are precisely
what excises the counterexample stratum. Sharpness: the conditions
cannot be dropped entirely (Ex 4.5); whether strictly weaker
conditions (e.g. regime-preservation alone) suffice is open. As
Remark 4.10 records, exp-009 sharpened this twice over.

**Remark 4.10 (exp-009: the conditions are NOT necessary; the
operative geometry is JOINT-level).** Let N(w, δ) generalize
Example 4.5's family: A₁ = [[w,0],[0,1]], b₁ = (δ,0), A₂ =
[[1,−1],[1,−1],[0,1]], b₂ = 0, out W = (1,−1,1), C = 0 (w ≠ 0, any
sign; all members compute σ(x₂) globally and all violate BBM P.a,
P.c and GM cancellation-freeness — the same violations as Ex 4.5).
Mechanically verified (exp-009, pre-registered, exact, core
predictions confirmed):
1. **Non-necessity.** N(1,0), N(2,0), N(−1,0) have IDENTICAL
   full-dim path index sets (13 = 13 = 13; joint grading per
   level-1 pattern (2,1,2,8)) and equal full-dim terminal values
   {0, x₂}: their QDADDs correspond index-wise. Correspondence can
   therefore hold for same-function pairs entirely OUTSIDE the
   identifiable strata: the conditions of Cor 4.7/4.8 are
   sufficient and load-bearing (Ex 4.5) but NOT necessary. The
   non-generic stratum is HETEROGENEOUS: within the single fiber
   of σ(x₂), correspondence holds across {N(w,0)} and fails for
   N(1,0) vs N(1,5). Remark 4.9's open question is sharpened to:
   characterize the JOINT-level condition separating corresponding
   from non-corresponding pairs in the non-generic stratum.
   **[Advanced to a complete answer at family scale by exp-012 /
   M005 (2026-11-16): the condition is GRADE-PROFILE EQUALITY under
   the unit matchings (M005 Prop 2), and for the w-family it is
   computable in full — the QDADD phase diagram (M005 Thm 1): 5
   classes over the whole (w,δ) plane (all of which compute σ(x₂)),
   walls |δ| = 2|w| and δ = 2+2|w|, correspondence = same cell,
   verified 187/187 + 120 within-class pairs, 0 failures. The fiber
   realizes exactly 5 classes; the silent side (δ ≤ −2|w|) is
   uniform — the masked rows forget (w,δ) at s₁ = 0. REFINED by
   exp-013 (M005 §6, Prop 2′): the matchings must carry per-unit
   SIGN data — the ν-family exhibits correspondences (bit-complement
   of the dupe rows) that NO unit matching induces (Hamming-weight
   obstruction, exhaustively verified), the depth-2 shadow of the
   N1/2.3 bitwise-complement correspondences; a second phase
   diagram (8 classes, sign walls + the zero-form bloom) confirms
   the constructibility principle on a second family.]**
2. **Unit-level regime-preservation is the WRONG formulation.**
   N(1,5) and N(2,5) have identical unit-level box-regimes (same
   forced level-1 bit; both hyperplanes {x₁ = −5} resp. {x₁ =
   −5/2} box-external) yet NON-isomorphic QDADDs (3 vs 4
   full-dim paths). The difference is invisible at the raw-unit
   level and visible only at the level-2 masked joint: N(2,5)'s
   (1,1)-state masked form (2,−1)@5 has joint hyperplane
   {2x₁−x₂+5 = 0} CLIPPING B (full-dim corner triangle
   {x₂ > 2x₁+5} near (−2,2), witnessed by the full-dim path
   (s₁=(1,1), t=(0,0,1))), while N(1,5)'s (1,−1)@5 joint
   {x₁−x₂+5 = 0} misses B. Any regime-preservation condition
   must be formulated per MASKED FORM (per state), not per
   parameterization unit.
3. **Quantitative threshold.** Within the family, the joint
   {wx₁−x₂+5 ≥ 0} clips {x₂ ≥ 0} ∩ B iff **|w| > 3/2** (at |w| =
   3/2 it touches the corner point (−2,2): degenerate, no
   full-dim cut; N(3/2,5) has 3 paths). Consequently the fiber
   of σ(x₂) contains at least THREE pairwise-non-isomorphic
   QDADD classes — the 4-state class {N(w,0)}, the 3-path 2-state
   class {N(1,5), N(−1,5), N(3/2,5)} and the 4-path 2-state
   class {N(2,5)} — all sharing the single terminal fingerprint
   {0, x₂}. The deep QDADD thus REFINES the function in a
   computable, quantitative way (a sharp two-parameter boundary
   at toy scale): intermediate structure is a genuine
   parameterization-trace, neither noise nor a function
   invariant (two-level semantics confirmed).
Pre-registered misses (recorded in exp-009/analysis.md): the δ=5
naive-terminal-size prediction (the t₃ = 0 junk variants are empty —
the junk line meets {x₂ = 0} at x₁ = −5/w ∉ B; the actual jump is
2 → 4 at |w| ≥ 3/2, not 2 → 6) and the pre-run correction of the
README's "t₁ ≠ t₂ is empty" claim (those paths are degenerate
LINES, not empty; bit-0 constraints are closed).

## 5. Status summary (updated after exp-006 + exp-007 + exp-009, 2026-11-16)

- Proved here: T-FP 1.1 (+ Lemma 1.2, Cor 1.3), N1 2.1 (iff), N1′ 2.3
  (subset negation — the general form), DUPE 3.1, D1′ 3.2, D1″ 3.3,
  KM 3.4, CA 3.5, Theorem 4.1 (move-chains ⟹ QDADD correspondence),
  **Theorem 4.2 (C1″-shallow — QDADD abstract-graph canonicity for ALL
  shallow same-function-on-B pairs, any widths: the program's first
  full canonicity theorem at the diagram level)**, **Theorem 4.3
  (fixed-width rigidity — the Factoring Lemma refuted)**, **Lemma 4.6
  (gauge-invariance of the deep QDADD — the bridge lemma: BBM-Def-3
  gauge elements leave all levels below the gauged one literally
  unchanged)**, **Corollary 4.7 (C1″-deep-P: conditional canonicity at
  depth via BBM Thm 7)**, **Corollary 4.8 (C1″-deep-generic: via GM
  Thms 4.10/4.13)**; boundary
  lessons L1, L2 documented. T-FP is depth-unconditional (proof never
  used shallowness; Example 4.5 gives the depth-2 mechanical instance).
- Proved earlier (M002): P1–P4, Lemma 5, G1, D1, Prop 8.2 (superseded
  in generality by T-FP; Prop 8.2 = T-FP under the (GP) assumption).
- Verified empirically (all pre-registered, exact): G1 (24/24), D1
  (3/3), N1 + DUPE + degenerate quotient (exp-004, all predictions);
  thin-face, KM trio (joint sets 8/6/4 vs preserved QDADD), |x₁| bound,
  FP replay (exp-005, all predictions); **the E-pair — same function,
  non-gauge, FP equal, naive junk differs, QDADD star-isomorphic,
  rigidity preconditions (no zero-sum subsets, no dupe pairs, no dead
  rows) — all 7 predictions (exp-006)**; **deep twin at level 2 (N1
  closes level-by-level, 7/7 predictions) and the swallowed-kink
  family (regime-change refutation + in-box control, plus naive-junk
  instability with ±½ constants) — exp-007 Parts A/B**; **T-FP +
  junk-only-differences self-check at scale: 2013 verified
  same-function-on-B width-2 pairs, 0 fingerprint violations, 28/28
  naive differences degenerate-only, 3568 FP-equal cross-function
  pairs (soundness bound is common) — exp-007 Part D**; **gauge-at-depth:
  level-2 state keys literally equal under a level-1 gauge (7 = 7),
  renamed under a level-2 gauge, accumulated regions identical
  (14 = 14 full patterns), terminal keys literally equal (10 = 10 = 10
  naive, junk included), fingerprints equal — exp-008, all predictions
  (after a net-literal typo was caught by the pre-registered P-1
  function-equality check and fixed)**; **the w-family N(w,δ) —
  non-necessity specimens (N(1,0)/N(2,0)/N(−1,0) correspond index-wise
  despite violating BBM P.a/P.c + GM cancellation-freeness), the
  refutation robust under weight change (N(2,5) ≇ N(1,0)), the exact
  corner-clipping threshold |w| > 3/2 (3/4/3/3 full-dim paths), three
  QDADD classes in one function fiber, the joint-level (not unit-level)
  geometry lesson, one naive-size prediction MISS (2→4 not 2→6) and one
  pre-run README correction (degenerate lines, not empty) — exp-009,
  7/7 core predictions + Remark 4.10**.
- Verified firsthand from primary sources (VERIFY-002, VERIFY-003):
  BBM Thm 7 + conditions P; Ramakrishnan twins + Thm 1–4 + ∼
  generators + Prop 14 + Cor 18 (complete iff-classification; our
  generator list matches exactly); Grillo–Montúfar Lemma 2.1 +
  generic regime + Thms 4.10/4.11/4.13 + Prop 3.19 (existential,
  generic-regime; computability status recorded).
- **REFUTED (negative results, preserved): (a) the Factoring Lemma** —
  same-function does NOT imply move-connectivity at fixed width
  (Theorem 4.3 + Example 4.4). Consequence: C1′ (move-group
  formulation of Level-2 canonicity) is dead as a general claim; C1″
  (direct abstract-graph formulation) is the central claim, proved for
  shallow nets (Thm 4.2). **(b) Unconditional C1″-deep** — same
  function does NOT determine intermediate QDADD structure at depth
  (Example 4.5: level-2 state counts 4 vs 2, all full-dim; failure
  mechanism = swallowed hyperplane exiting B). Consequence: the DADD's
  two-level semantics — terminals function-canonical (T-FP,
  unconditional, all depths), intermediates move-class-canonical only
  (the parameterization's internal computation).
- Open (precise): (1) C1″-deep-cond — RESOLVED in the strong form
  (Corollary 4.7 via BBM-P; Corollary 4.8 via the GM identifiable
  regime); the weakest-condition question is PARTIALLY RESOLVED by
  exp-009 (Remark 4.10) and now ANSWERED AT FAMILY SCALE by
  exp-012/M005: the joint-level condition is grade-profile equality
  (M005 Prop 2), with the w-family's complete phase diagram (M005
  Thm 1: 5 classes, explicit algebraic walls, correspondence = same
  cell — specimens {N(w,0)} ⊂ C_I, N(1,5) ∈ C_IIb, N(2,5) ∈ C_IIa,
  N(1,0) vs N(1,5) and N(1,5) vs N(2,5) fail ACROSS walls);
  REMAINING: the general-architecture wall structure and Prop 2's
  permutation-matching generality (no evidence yet — flagged); (2)
  box-completeness of the move list for same-function-on-B (his
  classification is global-only; Theorem 4.2 already covers the QDADD
  level regardless; the x₁-witness — the irreducible in-box pair
  σ(x₁)−σ(−x₁) vs the irreducible width-1 external form
  −σ(3−x₁)+3, same function on B — shows the reducing moves alone
  are NOT confluent on box-classes; RESOLVED AT THE FUNCTION LEVEL
  by exp-010/M004 Corollary 4: all parameterizations of x₁ on B
  canonicalize identically; the remaining question was
  MOVE-CHAIN completeness — RESOLVED by exp-011/M004 §5 Theorem 3:
  explicit chains exist (extractor; 3280/3280 + hand instances,
  every state exactly ≡_B, endpoints bit-exact) and the completed
  move set M = {G1, DUPE, KM±, D1±, RAₖ, OR} is COMPLETE for
  ≡_B at all widths — the reducing moves alone were indeed
  insufficient, and the two missing relators are now identified
  and proved; the E-pair is a 9-move box-chain, constructively
  reconciling with Theorem 4.3's fixed-width rigidity);
  (3) the Level-2 joint-information reconciliation
  (|x₁| bound + KM garbage bits); (4) varying-width connectivity
  (remark-grade; the live-weight profile obstruction dies under
  N1′-with-rescaling; RESOLVED at the box level by exp-011:
  varying-width box-chains connect everything; the remark's
  global-soundness version remains open, no claim).
- Queued: E2 exact-region DAG sizes vs Hanin–Rolnick; the
  general-architecture extension of the phase diagram (M005 Remark 3
  principle: wall structure beyond the w-family; Prop 2's
  permutation-matching generality); d > 2 mechanical verification
  of M004.
