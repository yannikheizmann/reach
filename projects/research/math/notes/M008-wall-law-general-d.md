# M008 — The wall law at general depth-2 input dimension

**Status:** all theorems PROVED (self-audited at registration; no
machine corroboration existed for d ≥ 3 at registration time —
see §7). **[2026-11-18 update: d = 3 machine corroboration now
EXISTS — the run-1 scanner (math/m008_d3_scanner.py +
-run1.txt) is ALL PASS on four registered d = 3 lines, exactly as
pre-registered in §7; details in the §7 run-1 results block. The
original status line above is preserved.]**
**[2026-11-18 update 2: d = 4 machine corroboration now EXISTS —
run 2 (math/m008_d4_scanner.py + -run2.txt, first-hand verified
by math/m008_d4_verify.py + m008_d4_scanner-run2-verify.txt) is
ALL PASS on the registered D4-A extrusion line and D4-B
simplex-5 event probe, with one dated correction to a
registration parenthetical; the first live size-5 certificates
are machine-witnessed (the Size Lemma's rank-≥4 prediction).
Details in the §7 run-2 results block.]** **[2026-11-18 update 3: run 3 (math/m008_d5_scanner.py +
-run3.txt, first-hand verified by math/m008_d5_verify.py +
m008_d5_scanner-run3-verify.txt) is ALL PASS, 0 corrections —
the first live size-6 certificates (simplex-6, d=5) with the
registered 18-count classification exact; the Size Lemma's
bound is TIGHT at rank 5. Details in the §7 run-3 results
block.]** This note
generalizes M007 (the d = 2 wall taxonomy) to depth-2 ReLU nets
[2→n₁→n₂→1] on the box B = [−2, 2]^d for ANY fixed d ≥ 2. M007
remains the d = 2 instance, with its machine instruments (the
v3 certificate scanner and the liveness probe, both ALL PASS)
corroborating exactly the d = 2 case. Conventions are M007's:
bit-masked forms (dead feeders contribute nothing), non-strict
constraint semantics, the non-structural Λ_zero reading with
structural zeros excised from the lists (M007 §11(2)), constant
forms are not walls (M007 §11(3)).

## 1. Setup

Level-1 units u_i = r_i·x + b_i; at parent pattern s ∈ {0,1}^{n₁}
the level-2 unit j has masked form ż_j^s = Σ_{i: s_i=1} w_{ji}u_i
+ b_j. Masks: parent s (list G_s = oriented u-constraints + the
2d box halfspaces) and path (s, t) (the parent list plus the
oriented ż_j^s constraints, j with t_j = 1... bit-masked per the
settled machinery convention). R_M(θ) = {x ∈ B : σg(x) ≥ 0 ∀
(g,σ) ∈ G_M(θ)}: convex, compact. Effective normal of a nonzero
form: w = σ∇g. K(θ) = the class key (parent dims, path dims
(present/absent by feasibility), FD set, terminal-merge
partition); FD at general d: parent dim = d ∧ path dim = d.
θ₀ is a WALL iff some K-component is not locally constant at θ₀.

## 2. Prop 0^d (semialgebraicity; ports verbatim)

K and all certificate loci below are defined by finitely many
polynomial inequalities/equalities in (θ, x) with x-quantifiers;
Tarski–Seidenberg makes every locus and every class-value set
semialgebraic in θ. Along any one-parameter curve the walls are
finite (a semialgebraic subset of a curve is a finite union of
points and intervals, and K takes finitely many values). This is
M007 Prop 0 with the ambient dimension changed; proof unchanged.

## 3. Lemma 1^d (the unified Squeeze Lemma) — PROVED

At d = 2 M007 needed two certificate types (coincident opposed
pairs; confining concurrent triples) plus the §11(6) repair of
the minimal-set extraction. The general-d statement unifies them
and needs no extraction at all.

**Lemma 1^d.** Let θ be any parameter value, M any mask, G its
constraint list, R = R_M(θ) ≠ ∅. Then dim R ≤ d − 1 iff some
point x ∈ R has a set S of tight nonzero listed forms whose
effective normals w_g (g ∈ S) positively span their own linear
span V := span{w_g : g ∈ S}, with dim V ≥ 1. In that case
dim R ≤ d − dim V, and for x in the relative interior of R the
tight effective normals span exactly the normal space of
aff(R), with dim V = d − dim R (the full codimension).

*Proof.* (⇐) Let x ∈ R, S tight at x with {w_g} positively
spanning V, dim V ≥ 1. Feasible directions at x: T_x :=
{δ : w_g·δ ≥ 0 ∀ g ∈ S} (the other constraints only shrink
T_x). For δ ∈ T_x, its V-component δ_V satisfies w_g·δ_V ≥ 0
for all g (the V^⊥-component is orthogonal to every w_g), and
since the w_g positively span V, every u ∈ V is a nonnegative
combination Σ c_g w_g; then u·δ_V = Σ c_g (w_g·δ_V) ≥ 0 for
all u ∈ V, hence −δ_V·δ_V ≥ 0, so δ_V = 0. Thus T_x ⊆ V^⊥.
For any y ∈ R, convexity puts the segment [x, y] in R, and each
g ∈ S is affine and nonnegative on it with g(x) = 0, so
w_g·(y − x) = σ_g g(y) ≥ 0; hence y − x ∈ T_x ⊆ V^⊥. So
R ⊆ x + V^⊥ and dim R ≤ d − dim V ≤ d − 1.

(⇒) Suppose dim R = r ≤ d − 1; take x ∈ relint(R). For every
direction a of lin(aff R), both x ± εa ∈ R for small ε > 0, so
every listed constraint satisfies σg(x ± εa) ≥ 0, and by
affineness σg is CONSTANT on aff(R); in particular every tight
nonzero form at x has ∇(σg) ⊥ lin(aff R): the tight effective
normals all lie in N := lin(aff R)^⊥ (dim d − r ≥ 1). The
feasible N-directions {u ∈ N : w_g·u ≥ 0 ∀ tight g} equal
T_x ∩ N, and T_x = lin(aff R) at a relative-interior point
(directions along aff(R) are feasible both ways; directions
with an N-component leave R immediately since R ⊆ aff(R)), so
T_x ∩ N = {0}. A finite set of vectors in N ≅ ℝ^{d−r} whose
feasible cone is trivial is not contained in any closed
halfplane of N (else that halfplane's interior normal would be
feasible), hence positively spans N (polar/separation, as at
d = 2). Take S := all tight nonzero forms at x: span = N,
dim V = d − r. ∎

**Remark (the d = 2 reduction; why d = 2 never sees the
cross).** At d = 2: codim 1 gives dim V = 1 — positive spanning
of a line needs exactly an antiparallel pair {w, −μw}, and two
nonzero forms tight at a common point with antiparallel normals
have coincident zero lines, hence are proportional with opposed
orientations: M007 certificate (a). Codim 2 gives dim V = 2 —
positive spanning needs ≥ 3 vectors, and the minimal-set
analysis (M007 §11(6)) shows the extracting subset has size 3
(pairwise non-parallel: certificate (b)) or size 4 (the cross,
which carries an antiparallel pair and reduces to (a)). So
Lemma 1^d restricted to d = 2 is exactly M007 Lemma 1, with
§11(6) as the repair of its original extraction step.

**Remark (minimal certificate sizes).** By the theory of
positive bases (Davis), a minimal positively-spanning subset of
a k-dimensional space has k+1 .. 2k elements. So the "typed"
certificate families at codim k can be taken to have at most
2k ≤ 2d members — the corrected bound recorded in M007 §9(2).
The unified statement above avoids the extraction: any
positively-spanning tight subset S certifies.

**Remark (Size Lemma — minimal rank-≥2 certificates are
SHARP at ≤ max(4, rank+1); ADDED 2026-11-18 during the run-1
d = 3 probe, self-audited; no prior text touched).** Let S be
a finite set of nonzero vectors with a strictly positive
dependence (S positively spans its span) and rank(S) ≥ 2. If
|S| ≥ 5 then S contains a proper subset T ⊊ S with
|T| ≤ 4, a strictly positive dependence, and rank(T) ≥ 2.

*Proof.* V := the d×|S| matrix of the vectors;
K := ker(V) ∩ ℝ≥0^{|S|}. The positive dependence λ is
all-positive, and every all-positive point of K has a small
neighborhood in ker(V) still inside K, so K is
full-dimensional in ker(V) (dim K = |S| − rank(V) ≥ 5 − 3 = 2
at d = 3; in general the argument needs |S| ≥ rank(V)+2) and
λ ∈ relint K. K is pointed. Every extremal ray r of K is not
all-positive (all-positive ⟹ relint), so r has a zero
coordinate: supp(r) ⊊ S, and r is strictly positive on
supp(r), giving a positive dependence there (rank(supp) ≥ 1).
λ is a strictly positive combination of all extremal rays, so
every vector of S lies on some extremal-support line. If some
extremal support has rank ≥ 2, it is the required T (size
≥ 3 since rank-2 positive spanning needs 3). Otherwise every
extremal support has rank ≤ 1: proportional vectors with
mixed signs, hence containing an opposed pair with a positive
dependence. rank(S) ≥ 2 forces two independent support lines;
one opposed pair from each (4 members; proper since |S| ≥ 5)
positively spans their rank-2 span. ∎

*Consequences for the run-1 d = 3 scanner (whose minimality
rule records S iff S positively spans, rank(S) ≥ 2, size
3..min(2·rank_N, 6), and no proper subset with those
properties):* (a) at d = 3 the recorded minimal conc
certificates have size EXACTLY 3 or 4 — the size-5/6
enumeration is provably dead code at d = 3 (kept for d ≥ 4,
where a rank-4 normal space admits minimal size-5
certificates); the general-d statement is "minimal sizes ≤
max(4, rank+1)". (b) This is the general-d sharpening of
M007 §11(6) (the d = 2 case: sizes 3 and 4, the size-4 one
being the cross that carries antiparallel pairs). (c) Honest
probe record (2026-11-18): two attempts to realize a size-5
d = 3 certificate failed exactly as the lemma predicts. First
(z-rows as unit weights: ż₀ = u₀, ż₁ = u₁+u₂; path
(111,(0,0)) pinches to the origin): the tight 5-set
{u₀,u₁,u₂,ż₀,ż₁} is correctly NOT recorded — its minimal
witness is the triple {u₁, u₂, ż₁} (normals e₂, e₃,
−(e₂+e₃)), plus the list-level pair (u₀, ż₀) (the machine
behavior matches the registered rule; verified by hand).
Second (mis-built with input-coefficient z-rows — my
construction error, caught immediately): the machine analyzed
the actual net correctly (path dim 1; minimal conc
{u₁, ż₀, ż₁} rank 2; pair (u₂, ż₁), opposed-proportional —
hand-verified). Run-1's size spectrum {3, 4} is therefore
COMPLETE coverage of the possible, not a gap.

## 4. Theorem 1^d (the wall law) — PROVED

Define, for the fixed architecture at general d:

- **Λ_zero**: some listed form of some mask is identically zero
  at θ, non-structurally (structural zeros excised from the
  lists, M007 §11(2));
- **Λ_conc**: ∪ over masks M and form-subsets S (finitely many)
  of {θ : ∃x ∈ R_M(θ) with every g ∈ S tight at x and the
  effective normals of S positively spanning their span, rank
  ≥ 1} — by Lemma 1^d this is exactly "some nonempty region has
  dim ≤ d − 1" in certificate form (the d = 2 pair/triple
  taxonomy is its codim-1/codim-2 shadow);
- **Λ_term**: two FD paths' terminal (bit-masked output) forms
  are equal at θ.

Λ := Λ_zero ∪ Λ_conc ∪ Λ_term: a finite union of semialgebraic
sets (Prop 0^d). With the REGION-GROUNDED Λ_conc above, Λ is
closed — unlike the bare typed Λ_conc of the d = 2 note, which
is not (M007 §11(7): three concurrent lines can merge in the
limit, losing the certificate without landing in any Λ piece).
The closedness argument here needs a dependence-support step,
not a naive "positive spanning is closed" (that is FALSE:
{e₁, e₂, −e₁+εₙe₂} positively spans ℝ² for εₙ < 0 but the
limit {e₁, e₂, −e₁} does not):

*Closedness.* Let θₙ ∈ Λ_conc via (M, S, xₙ), θₙ → θ₀,
xₙ → x* (compactness). Tightness and feasibility pass to the
limit: x* ∈ R_M(θ₀), all g ∈ S tight at x*. Pass to a
subsequence with S fixed (finitely many S). For each n, the
positive spanning gives 0 ∈ relint conv{w_g(θₙ)}, hence a
STRICTLY POSITIVE cone dependence over some subset Tₙ ⊆ S
(the hull-vertex representation; finitely many subsets — pass
to T fixed): 0 = Σ_{g∈T} c_gⁿ w_g(θₙ), all c_gⁿ > 0. Normalize
max cⁿ = 1 and pass to a convergent subsequence: 0 =
Σ c_g⁰ w_g(θ₀) with c_g⁰ ≥ 0, max = 1, support T⁺ := {g :
c_g⁰ > 0} ≠ ∅. If some g ∈ T⁺ has w_g(θ₀) = 0, that form is
constant at θ₀ and tight at x*, hence ≡ 0 at θ₀: θ₀ ∈
Λ_zero. Otherwise 0 = Σ_{g∈T⁺} c_g⁰ w_g(θ₀) is a strictly
positive dependence, which forces positive spanning of the
span: −w_g = (1/c_g⁰)Σ_{h≠g} c_h⁰ w_h ∈ cone for every g, so
the cone contains ±w_g for all g, hence contains
span{w_g : g ∈ T⁺} (a convex cone containing a set and its
negatives contains its span); T⁺ has ≥ 2 members (a single
nonzero vector has no positive dependence). So θ₀ ∈ Λ_conc
via (M, T⁺, x*). Λ_zero and Λ_term are closed as at d = 2
(limit of identically-zero forms is identically zero; terminal
equality is closed). ∎

**Theorem 1^d.** K is locally constant (in Θ) at every point of
Θ ∖ Λ; hence K is constant on every connected component of
Θ ∖ Λ, and every wall of K lies in Λ.

*Proof.* Fix θ₀ ∈ Θ ∖ Λ. Then no listed form of any mask is
≡ 0 at θ₀ (else θ₀ ∈ Λ_zero), and no nonempty region has
dim ≤ d − 1 (Lemma 1^d(⇒) would fire Λ_conc): every nonempty
region is full-dimensional.

Step 1 (nonemptiness is locally constant in Θ). If R_M(θ₀) ≠ ∅,
it is full-dimensional (a nonempty region with dim ≤ d − 1
would fire Λ_conc by Lemma 1^d(⇒), putting θ₀ ∈ Λ); pick an
interior witness x*. Every listed form is nonzero at θ₀, and a
constraint tight at an interior point of a polyhedron is
vacuous there, hence a zero form — excluded. So x* is strict
for ALL listed forms and the box; the finitely many strict
margins persist for all θ near θ₀ (in Θ, not just in Θ ∖ Λ),
so R_M(θ) stays full-dimensional near θ₀. If R_M(θ₀) = ∅ and
R_M(θₙ) ≠ ∅ for θₙ → θ₀, compactness gives x* ∈ R_M(θ₀) —
contradiction.

Step 2 (dims and FD locally constant). By Step 1 every mask's
nonemptiness, and (for nonempty masks) full-dimensionality via
the strict witness, persist near θ₀. FD = (parent dim d ∧ path
dim d) is thus locally constant.

Step 3 (partition locally constant). At θ₀ no two FD paths
have equal terminals (else θ₀ ∈ Λ_term). Finitely many FD
terminal pairs, each with a positive coefficient gap that
persists nearby; the FD set is locally constant by Step 2. So
the grouping is locally constant.

So every K-component is locally constant at θ₀ in the full Θ
sense: walls avoid Θ ∖ Λ, and restriction to components gives
the constancy claim. ∎

## 5. Prop 2^d (structural inertness) — PROVED (as a Theorem-L^d
corollary)

**Proposition 2^d.** If every certificate at θ₀ has its
witnessed quantity locally constant at θ₀, then K is locally
constant at θ₀ (θ₀ is not a wall).

*Proof.* Immediate contrapositive of Theorem L^d(⇒): a wall
forces a certificate with a witnessed quantity not locally
constant. ∎

**Remark (per-type persistence; a note on M007 §5's sketch).**
The per-type "identical persistence" sufficient conditions of
M007 Prop 2 — (i) a zero form holding identically nearby: the
branch constraint is vacuous nearby, both branch regions equal
the parent's region modulo the OTHER listed forms; (ii) a pair
holding identically nearby: the region is confined to the
hyperplane throughout, so FD (which needs full dimension) is
constant nearby; (iii) a confining configuration holding
identically nearby: uniform-ε isolation (Lemma 2^d's locality)
blocks revivals/decays at the confinement site; (iv) persistent
terminal equality: the partition is unchanged nearby — all
port to general d with dimension-free arguments. The one step
that needs care, at every d, is the DIM-CONSTANCY part of (i)
and (ii): persistence alone bounds the dim (≤ d − codim) but
does not pin its value; a dim flip at θ₀ would force, by
Lemma 1^d(⇒) at the flip point, a further certificate at θ₀,
and if that further identity also persists identically it pins
the value throughout a neighborhood — this is exactly the
Theorem-L^d(⇒) logic, which is why the clean statement above
is the corollary form. M007 §5's parenthetical ("level-1
parents have only BOX co-constraints, whose identities are
trivially constant") is imprecise — parent lists contain the
oriented u-constraints, and parent dims are not trivially
constant (an opposed u-pair at a parent mask is a genuine
Θ-configuration; its dim behavior follows the same
flip-needs-a-certificate logic, not box-triviality). The
proposition itself is unaffected: at d = 2 it is the
contrapositive of M007 Theorem L (§6.6), proved after §5 was
written.

## 6. Theorem L^d (liveness) — PROVED

Definitions as in M007 §6.6, with the conc/pair split replaced
by the unified certificate: a Λ_conc certificate (M, S, x) has
witnessed quantity dim R_M; a zero certificate's witnessed
quantity is the two branch-mask dims; a term certificate's is
the group's FD/equality structure. LIVE = witnessed quantity
not locally constant at θ₀.

**Lemma 2^d (confinement and locality).** If x ∈ R_M(θ₀) has a
tight positively-spanning subset with span V (dim V = k), then
R_M(θ₀) ⊆ x + V^⊥ (Lemma 1^d(⇐)); in particular k = d confines
R_M(θ₀) = {x}. Moreover for every r > 0 there is a neighborhood
U of θ₀ with R_M(θ) ⊆ B(x, r) for θ ∈ U: the uniform-margin
argument of M007 Lemma 2 (min of σg over the compact set
{|y − x| ≥ r} is < −μ; perturbations < μ/2) is dimension-free.

**Lemma 3^d (effective openness).** M007 Lemma 3 verbatim with
"dim 2" → "dim d": (i) nonemptiness is closed; (ii) dim R_M = d
gives a strict witness for all listed forms nonzero at θ₀;
(iii) with no listed non-structural zero, dim R_M = d persists
nearby.

**Theorem L^d.** θ₀ is a wall iff some certificate at θ₀ is
live; the live certificate can be taken tight at a region point
(Λ_conc: the positively-spanning tight subset at a
relative-interior point when the dim at θ₀ is ≤ d − 1, or at
the isolated point when dim 0; zero: in the changing branch's
list; term: among FD paths at θ₀).

*Proof.* (⇐) Each liveness clause is a K-component not locally
constant. (⇒) Wall ⟹ some K-component differs at a sequence
θₙ → θ₀; finitely many components and indices give a fixed
witness subsequence. Case 1 (a dim at mask M): emptiness at θ₀
is impossible (Lemma 3^d(i) contrapositive). If dim R_M(θ₀) ≤
d − 1: Lemma 1^d(⇒) at a relative-interior point gives the
tight positively-spanning certificate at M — live. If
dim R_M(θ₀) = d: Lemma 3^d(ii)–(iii) force a listed
non-structural zero at θ₀ (else the dim is locally constant);
its zero certificate is live via dim R_M itself. Case 2 (an FD
membership): reduces to a dim change (FD = two dim conditions
equal to d). Case 3 (the partition, FD constant on the
subsequence): terminals are continuous, equality is closed, so
"grouped nearby" forces "grouped at θ₀"; a partition change is
always grouped-at-θ₀-separate-nearby: a term certificate, live.
∎

**Corollary L1^d (confinement sufficiency, side-free).** If
some x ∈ R_M(θ₀) has a tight subset with positively-spanning
normals of span V = ℝ^d (so R_M(θ₀) = {x}) and the
singleton-ness is not locally persistent, then θ₀ is a wall.

## 7. Honest status and residues

1. **What is machine-checked:** only d = 2 (M007: scanner
   run-3 ALL PASS over 8 registered lines; liveness probe run-1
   ALL PASS over 40 registered events). NOTHING at d ≥ 3 has
   machine corroboration yet. The d ≥ 3 claims in this note
   are theorem-only, self-audited at registration.
2. **d = 3 instrument (natural next experiment):** a small
   d = 3 adaptation of the scanner: registered lines with
   walls expected at codim-1 (pair-type: coincident opposed
   masked forms, including non-proportional full forms whose
   PROJECTIONS are opposed — a genuinely d ≥ 3 certificate
   type with no d = 2 analogue), codim-2 (edge-type), and
   isolated vertices (the ℝ³ cross). Prediction to register
   BEFORE any run: the d = 3 wall set of each line is exactly
   Λ^d, and every wall hosts a live certificate in the unified
   sense.
3. **Typed taxonomy at d ≥ 3 (residue):** the minimal
   positively-spanning subset classification (Davis' positive
   bases: sizes k+1..2k, simplex and cross types) gives the
   codim-k certificate types; at d = 3, codim 1 has the pair
   type AND non-proportional opposed-projection pairs (new),
   codim 2 has triples and crosses (size 4) that do NOT reduce
   to pairs — unlike d = 2. Formal liveness/side-free tests
   per type: open, as at d = 2.
4. **Theorem L^d residues:** the same as M007 §6.6's closing
   remark — liveness is defined by local constancy (sampled or
   structural analysis), and fully-local tests exist only for
   the confinement cases.
5. **Depth > 2:** out of scope for this note; the wall law is
   stated for depth-2 nets at any input dimension.

### §7 correction + run-1 registration (2026-11-18; probe
### BEFORE registration caught this)

**Correction to items (2) and (3) above.** The registered
d = 3 certificate family "codim-1 pairs, including
non-proportional full forms whose PROJECTIONS are opposed
(a genuinely d ≥ 3 type with no d = 2 analogue)" is WRONG,
and the error is internal to this note: by the §3 remark
(pair case), two nonzero forms tight at a common point with
opposed effective normals have coincident zero hyperplanes
and are therefore proportional with opposed orientations —
at EVERY input dimension. A rank-1 tight positively-spanning
set always contains an antiparallel pair of FULL normals, and
the common-tight point kills the offset, so the codim-1
certificate type is exactly the coincident-opposed
proportional pair at all d. "Non-proportional
opposed-projection pairs" do not exist. The genuinely new
d ≥ 3 types (vs d = 2) are instead:

- **conc3 (common-line triple, codim 2):** three
  pairwise-non-proportional forms whose zero planes share a
  common LINE, tight at a relative-interior point of a
  dim-(d−2) region, with effective normals positively
  spanning the rank-2 normal space. No d = 2 analogue: at
  d = 2 the codim-2 regions are points, and the size-3
  certificate is the concurrent triple, but the d = 3
  version confines a SEGMENT/edge region — a certificate
  geometry (planes through a line) that cannot occur at
  d = 2, where three pairwise-non-proportional lines
  through one point already force dim 0.
- **conc4 simplex (common-point quadruple, codim 3):** four
  pairwise-non-proportional forms tight at an isolated
  region point with normals positively spanning ℝ³, with NO
  proportional pair inside (e.g. ±e₁, ±e₂, ±e₃ is a cross
  that reduces to pairs; e₁, e₂, e₃, −(1,1,1) does not).
- **cross types** (size 2k minimal bases containing
  antiparallel pairs) exist at all d ≥ 2 and reduce to pair
  certificates for wall-typing purposes, but at d = 3 a
  rank-2 cross of size 4 (e.g. ±e₁, ±e₂ through a line)
  still genuinely witnesses a codim-2 pinch and is worth
  machine-typing.

**Run-1 registration (pre-registered BEFORE any registered
run; machinery probe must pass first).** Four d = 3 lines on
B = [−2,2]³, exact bit-masked model (bit 1: form ≥ 0), FD =
(parent dim 3 ∧ path dim 3), terminals grouped by exact
equality; the scanner's conc certificates are
region-grounded (tight at the vertex-centroid relint point
of a degenerate mask, minimal positively-spanning subsets of
sizes 3..6 recorded; pairs list-level, v3 convention;
region-grounded size-2 certificates are proportional pairs
by the §3 remark, so list-level coverage is complete):

- **D3-1 (bloom/dupe analogue).** [3,2,1,1]: u₀ = x₁,
  u₁ = x₂; ż = u₀ − νu₁ = x₁ − νx₂; out (1), b_out = 0.
  Grid fine(−2,2,32). REGISTERED: walls exactly {0}
  (brackets 2); non-persisting types ⊇ {pair, zero, term}.
  Mechanisms (hand-derived): non-structural zero ż|_{s=(0,1)}
  ≡ 0 at ν = 0 (branch dims 3→2/2→3); the pair (u₀, ż) at
  mask (11, 0) exists only at ν = 0 (λ = 1 there); the
  (11,0) path dim sequence (1, 2, 3) across 0 with a
  persistent size-3 pair-free conc on ν < 0; structural
  squeeze at (10,0) (x₁ = 0, all ν — Prop 2^d inert).
- **D3-2 (extruded L-P).** [3,3,1,1]: u₀ = x₁, u₁ = x₂,
  u₂ = x₁+x₂−c; ż = u₀; out (1), 0. Grid fine(−6,6,48).
  REGISTERED: walls exactly {−4,−2,0,2,4} (brackets 10) —
  by the extrusion argument (all forms x₃-free; every
  region = slice × [−2,2]; dims shift +1; FD and terminal
  structure identical to the d = 2 L-P line; no new walls).
  Every wall hosts a non-persisting conc with rank 2, size
  3, pair-free (the common-line triple — the new type);
  types ⊇ {conc, term} per wall.
- **D3-3 (simplex-4 corners).** [3,3,1,1]: u₀ = x₁,
  u₁ = x₂, u₂ = x₁+x₂+x₃−c; ż = u₀; out (1), 0. Grid
  fine(−8,8,64). REGISTERED: walls exactly {−6,−4,−2,2,4,6}
  (brackets 12) — each is a parent sign-pattern pinching to
  an isolated box corner (sum-max/min argument: s₂ = 1
  pinches at c = max-sum(s), s₂ = 0 at c = min-sum(s);
  max-sums {2,4,4,6}, min-sums {−6,−4,−4,−2}). Every wall
  hosts a non-persisting conc with rank 3, size 4, pair-free
  (the simplex-4 — the new type); types ⊇ {conc, term}.
- **D3-4 (cross bloom).** [3,3,2,1]: u₀ = x₁, u₁ = x₂,
  u₂ = x₃; ż₀ = u₀ − νu₂, ż₁ = u₁ − νu₂; out (1,1), 0.
  Grid fine(−2,2,32). REGISTERED: walls exactly {0}
  (brackets 2); the mask (111, (0,0)) pinches (3, 1, 0)
  across ν = 0 with the rank-2 size-4 CROSS certificate
  {u₀, u₁, ż₀, ż₁} (±e₁, ±e₂ through the x₃-ray) tight at
  relint at ν = 0, containing proportional pairs (u₀, ż₀),
  (u₁, ż₁) that exist only at ν = 0; non-structural zeros
  ż_j|_{s₀=0,s₂=1} ≡ 0 at ν = 0; types ⊇ {pair, zero, conc,
  term}; the cross conc has null-space dimension 2 (the
  all-positive-dependence test needs the general LP, not
  the 1-dim sign check).

Cross-cutting registrations: P1 at every wall (non-empty
non-persisting certificate set — Theorem L^d's machine
manifestation); NO shadows and NO P2 exceptions predicted on
any line (conc certificates are region-grounded, so a
non-persisting conc at θ₀ forces a dim change at that mask,
i.e. a K-change: region-grounded certificates cannot
shadow; term changes are K-changes because K contains the
partition); completeness check: every nonempty mask with
dim ≤ 2 hosts at least one recorded pair/conc certificate
(Lemma 1^d (⇒) + the Davis bound: minimal bases at d = 3
have size ≤ 6, and size-2 bases are proportional pairs,
covered list-level); d = 2 validation gate: the general-d
machinery must reproduce the exp-022 struct_key EXACTLY
(including the machinery's pooled-feasibility paths quirk,
under which paths may contain dim-None entries) on all 8
registered v3 lines at every grid point, and dim must agree
with d3mach.dim3d on every d = 3 line mask. Any gate or
probe failure blocks the registered run.

### §7 run-1 RESULTS (2026-11-18; math/m008_d3_scanner.py +
### -run1.txt, preserved verbatim; ALL PASS, 0 corrections)

Every pre-registered prediction held, with zero corrections to
the hand registration:

- **Probe (phase 0) ALL PASS.** P-A pos_span unit tests 10/10
  (including the two exact Fourier–Motzkin cases, null dim 2);
  P-B dim unit tests 11/11 (d = 2 and d = 3, incl. vacuous and
  infeasible constant forms); P-C my general-d dim vs the
  audit-closed d3mach.dim3d: 500 masks over the four lines at
  probe parameters, 0 mismatches; P-D the d = 2 validation
  gate: pooled-mode structure reproduces exp-022 struct_key
  EXACTLY on all 8 registered v3 lines — 320 nets (grids +
  wall points), 0 mismatches, including the machinery's
  pooled-feasibility quirk (dim-None path entries at
  pooled-feasible but directly-empty joints, e.g. L-P c = 6).
- **D3-1: walls exactly {0}, brackets 2; types {pair, zero,
  term}; P2 0 exceptions; completeness 0.** The non-persisting
  pair is (u₀, z₀) at mask (11, 0) — exists only at ν = 0.
- **D3-2: walls exactly {−4,−2,0,2,4}, brackets 10; every wall
  hosts a non-persisting conc with rank 2, size 3, pair-free,
  null dim 1 (the common-line triple — the new type), plus
  term; P2 0; completeness 0.** The extrusion prediction
  (d = 3 wall set = the d = 2 L-P wall set) confirmed. Sample
  witnesses: c = −4 → {bx1p, bx2p, u₂} at parents (0,0,0)
  (the (−2,−2)-corner edge); c = 0 → {u₀, u₁, u₂} at parents
  (0,0,1) AND (1,1,0) (both apex-exit events; the second was
  not in my hand enumeration — the wall SET was registered
  and matched); c = 4 → {bx1n, bx2n, u₂} at parent (1,1,1).
- **D3-3: walls exactly {−6,−4,−2,2,4,6}, brackets 12; every
  wall hosts a non-persisting conc with rank 3, size 4,
  pair-free, null dim 1 (the simplex-4 — the new type), plus
  term; P2 0; completeness 0.** Witnesses: c = 6 → parent
  (1,1,1) = the isolated point (2,2,2) with tight
  {bx1n, bx2n, bx3n, u₂}, normals (−1,0,0),(0,−1,0),(0,0,−1),
  (1,1,1) positively spanning ℝ³ (spot-checked first-hand:
  dim 0, the single vertex, pos_span True); c = 2 →
  {bx3n, u₀, u₁, u₂} at parent (0,0,1).
- **D3-4: walls exactly {0}, brackets 2; 29 non-persisting
  certificates, types {pair, zero, conc, term}; the
  cross-4 {u₀, u₁, z₀, z₁} at mask (111, (0,0)) recorded
  with rank 2, size 4, pairfree FALSE, null dim 2 — the
  Fourier–Motzkin path exercised on a genuine witness; P2 0;
  completeness 0.**
- **Cost (honest accounting):** total 42.2 s CPU (phase 0
  9.8 s, phase 1 32.4 s); 28,536 dim computations; 2,378
  pos_span calls. Apple M1, single process, exact Fractions,
  no randomness.

What this corroborates, precisely: Theorem 1^d and Theorem
L^d at d = 3 on four designed one-parameter lines — every
K-change locus is a wall with a live non-persisting
certificate (P1), certificates do not create phantom K-changes
(no unmatched brackets, P2 clean, no shadows), and the unified
certificate machinery (region-grounded tight sets at relint)
detects every degenerate mask (completeness, Lemma 1^d (⇒) +
Davis bounds). NOT corroborated: multi-parameter d = 3
families, d ≥ 4, depth > 2, and the side-free liveness tests
(§7(4) residues stay open).

### §7 run-2 registration (2026-11-18, BEFORE any run-2; d = 4)

**D4-A (extruded L-P at d = 4).** [4,3,1,1]: u₀ = x₁,
u₁ = x₂, u₂ = x₁+x₂−c (x₃, x₄-independent); ż = u₀; out (1),
0. Grid fine(−17/4, 17/4, 34) (h = 1/4). REGISTERED: walls
exactly {−4,−2,0,2,4} (brackets 10) — by the same extrusion
argument machine-confirmed at d = 3 (run-1 D3-2): all forms
x₃,x₄-free; every region = slice × [−2,2]²; dims +2; FD ⟺
slice-FD; terminals identical. Every wall hosts a
non-persisting conc with rank 2, size 3, pair-free (the
extruded common-line triple: e.g. wall −4 → {bx1p, bx2p, u₂}
at parent (0,0,0) pinching to the (−2,−2)-corner × the
(x₃,x₄)-square, dim 2; wall −2 → {bx1p, u₁, u₂} at parent
(0,1,0) pinching to (−2,0) × square; wall 0 → {u₀, u₁, u₂}
at parents (1,1,0)/(0,0,1) apex events); types ⊇ {conc,
term} per wall; P1 nonempty; P2 0 exceptions; completeness 0;
no shadows.

**D4-B (simplex-5 event probe; the Size Lemma's live
prediction at rank 4).** [4,5,1,1]: u₀ = x₁, u₁ = x₂,
u₂ = x₃, u₃ = x₄, u₄ = x₁+x₂+x₃+x₄−c; ż = u₀; out (1), 0.
REGISTERED at c ∈ {7/4, 2, 9/4}: at c = 2 the four parents
with exactly one positive σᵢ (i ≤ 3) and σ₄ = +1 —
(P,(1,0,0,0,1)) and its coordinate permutations — pinch to
isolated points (e.g. (2,0,0,0); dim 0), each hosting a conc
certificate with attrs (rank 4, size 5, pair-free TRUE,
nulldim 1): normals {−e₁,−e₂,−e₃,−e₄,(1,1,1,1)}, the
SIMPLEX-5 — the first genuinely recordable size-5 certificate
(sizes 5 are dead at d = 3 by the Size Lemma; live exactly at
rank ≥ 4). No proper subset spans (any 4-subset forces μ = 0
via a missing coordinate). At c = 7/4 the same parents are
dim 4 (no concs); at c = 9/4 they are empty; NO size-5
certificates anywhere at c ∈ {7/4, 9/4}; completeness 0 at
all three c. Counting: ≥ 4 parent-mask size-5 concs at c = 2
(the pinched parents' surviving path masks (s,t=1) host the
same tight sets; t=0 paths are empty); the total is reported.

**Run-2 probe gates (must pass first).** R2-A pos_span d = 4
unit tests (incl. the simplex-5 normal set TRUE and its
4-subsets FALSE); R2-B dim_pts d = 4 unit tests (box⁴,
1/2/3-coordinate squeezes, the origin simplex-5 pinch, point,
empty, vacuous/infeasible constants); R2-C extrusion
consistency: for c ∈ {−9/4, −1, 3/4, 2}: every mask of the
run-1 D3-2 net vs its d = 4 extrusion: dim4 = dim3 + 1
wherever the d = 3 region is nonempty, None ⟺ None (cross-
dimension validation against the run-1-verified machinery).
Any gate failure blocks the registered run.


### §7 run-2 RESULTS (2026-11-18; math/m008_d4_scanner.py +
### -run2.txt, preserved verbatim; ALL PASS, 1 parenthetical
### correction. First-hand verification: math/m008_d4_verify.py +
### m008_d4_scanner-run2-verify.txt, ALL PASS)

- **Probe (phase 0) ALL PASS:** R2-A 10/10 (incl. the
  simplex-5 set TRUE and its 4-subsets FALSE — the registered
  "no proper subset spans" claim, machine-checked);
  R2-B 11/11; R2-C extrusion consistency 96 masks,
  0 mismatches (dim₄ = dim₃ + 1, None ⟺ None). Probe
  history (honest record): the FIRST launch blocked the run
  with 2 FAILs, both bugs in MY probe test cases — preserved
  in m008_d4_scanner-run2-probe-fail.txt; the machinery
  answered correctly for the sets actually specified
  (hand-verified).
- **D4-B (simplex-5 event probe): every registered prediction
  HELD.** One-positive parent dims 4 → 0 → None across
  c ∈ {7/4, 2, 9/4}; size-5 concs 0 / 14 / 0; completeness 0
  at all three c. The 4 parent-mask certificates are the
  SIMPLEX-5s: e.g. parent (1,0,0,0,1) pinches to the isolated
  point (2,0,0,0), ids {bx1n, u₁, u₂, u₃, u₄}, inward normals
  {−e₁, −e₂, −e₃, −e₄, (1,1,1,1)} positively spanning ℝ⁴,
  attrs (rank 4, size 5, pair-free, nulldim 1) — **the first
  live size-5 certificates: the Size Lemma's rank-≥4
  prediction machine-confirmed** (size 5 is dead code at
  d = 3, live exactly at rank ≥ 4).
- **CORRECTION (dated 2026-11-18) to the registration
  parenthetical "t=0 paths are empty": WRONG.** The
  machine-verified classification of the 14
  (m008_d4_verify.py V1, set-equality against the hand
  derivation): **4** parent masks + **4** t=1 path masks at
  those parents (z₀ = x₁ ≥ 0 redundant at (1,0,0,0,1); z₀ ≡ 0
  vacuous at the other three — same tight sets as their
  parents) + **3** t=0 path masks at the s₀=0 one-positive
  parents (z₀ ≡ 0 vacuous — same tight sets; the parenthetical
  is right only at (1,0,0,0,1), where the t=0 path is empty)
  + **3** t=0 path masks at the two-positive s₀=1 parents
  (1,1,0,0,1), (1,0,1,0,1), (1,0,0,1,1): each pinches to a NEW
  isolated point, e.g. (1,1,0,0,1) → (0,2,0,0), where {u₀, z₀}
  is an opposed-proportional pair and only the z₀ side
  positively spans — **z₀ REPLACES u₀**: ids
  {z₀, bx2n, u₂, u₃, u₄}, a genuinely new simplex-5
  construction beyond the registered four. The registered
  count "≥ 4 parent-mask size-5 concs at c = 2" held (exactly
  4); the parenthetical did not.
- **D4-A (extruded L-P): every registered prediction HELD,
  0 corrections.** Walls exactly {−4,−2,0,2,4}, brackets 10;
  every wall hosts a non-persisting conc with rank 2, size 3,
  pair-free, nulldim 1 (the extruded common-line triple) +
  term; P1 nonempty; P2 0; completeness 0; no shadows.
  Registered witnesses confirmed verbatim (wall −4 →
  {bx1p, bx2p, u₂} at parent (0,0,0); wall −2 → {bx1p, u₁, u₂}
  at (0,1,0); wall 0 → {u₀, u₁, u₂} at parents (1,1,0) and
  (0,0,1); wall 4 → {bx1n, bx2n, u₂} at (1,1,1)). The
  extrusion wall law is now machine-confirmed along the full
  chain d = 2 → 3 → 4.
- **First-hand verification (m008_d4_verify.py, ALL PASS).**
  V2 re-derives the D4-A wall −4 / parent (0,0,0) geometry
  WITHOUT the run-1 machinery: own exact vertex enumeration
  (all C(11,4) 4×4 solves) → exactly the 4 square corners
  (−2,−2,±2,±2); all vertices force x₁ = x₂ = −2, so by
  convexity the region is the (−2,−2)-corner × [−2,2]², dim 2;
  tight at the vertex centroid (−2,−2,0,0): exactly
  {bx1p, bx2p, u₂}; explicit pos-span witness
  (1,0,0,0) + (0,1,0,0) + (−1,−1,0,0) = 0 (inward normals);
  each 2-subset non-spanning (minimality); machinery
  cross-check identical (ids, attrs (2,3,True,1)).
- **Cost (honest accounting):** run-2 total 51.1 s CPU
  (phase 0 1.0 s; D4-B 4.6 s; D4-A 45.4 s); 6,129 exact dim
  computations; 360 pos_span calls; verify script 1.9 s.
  Apple M1, single process, exact Fractions, no randomness.

What this corroborates, precisely: Theorem 1^d and Theorem
L^d at d = 4 on the extrusion line (D4-A) — the extrusion law
(product with a box preserves the wall set; dims shift by the
extruded dimension) machine-confirmed one dimension higher —
and the Size Lemma's live prediction (D4-B): minimal size-5
certificates exist exactly at rank ≥ 4, with the simplex-5
geometry as registered, plus the z-replacement construction
(opposed {u₀, z₀} pair at a pinch where only the z₀ side
spans) as a NEW certificate mechanism first seen here. NOT
corroborated: d ≥ 5, multi-parameter d ≥ 3 families,
depth > 2, and the side-free liveness tests (§7(4) residues
stay open).


### §7 run-3 registration (2026-11-18, BEFORE any run-3; d = 5)

**D5-B (simplex-6 event probe; the Size Lemma's bound TIGHT at
rank 5 — minimal size-6 certificates first possible at
d = 5).** [5,6,1,1]: u₀..u₄ = x₁..x₅, u₅ =
x₁+x₂+x₃+x₄+x₅−c; ż = u₀; out (1), 0. REGISTERED at
c ∈ {7/4, 2, 9/4}: at c = 2 the five parents with exactly one
positive σᵢ (i ≤ 4) and σ₅ = +1 — (P,(1,0,0,0,0,1)) and its
coordinate permutations — pinch to isolated points (e.g.
(2,0,0,0,0); dim 0), each hosting a conc certificate with
attrs (rank 5, size 6, pair-free TRUE, nulldim 1): inward
normals {−e₁, −e₂, −e₃, −e₄, −e₅, (1,1,1,1,1)}, the
SIMPLEX-6 — the first genuinely recordable size-6
certificate (sizes 6 are dead through d = 4 by the Size
Lemma; live exactly at rank ≥ 5; the bound max(4, rank+1) is
TIGHT at rank 5). No proper subset spans (any 5-subset forces
μ = 0: drop −eᵢ → coordinate i is covered only by (1,…,1);
drop (1,…,1) → all-negative). At c = 7/4 the same parents are
dim 5 (full); at c = 9/4 they are empty; NO size-6
certificates anywhere at c ∈ {7/4, 9/4}; completeness 0 at
all three c.

Counting — machine-checked by registered class (the
z-replacement mechanism of run 2, generalized one dimension):
EXACTLY 18 size-6 concs at c = 2, in exactly four classes:
(a) 5 parent masks (the pinched one-positive parents); (b) 5
t=1 path masks at those parents (z₀ = x₁ ≥ 0 redundant at
(1,0,0,0,0,1); z₀ ≡ 0 vacuous at the other four — same tight
sets); (c) 4 t=0 path masks at the s₀=0 one-positive parents
(z₀ ≡ 0 vacuous — same tight sets); (d) 4 t=0 path masks at
the two-positive s₀=1 parents (1,1,0,0,0,1), (1,0,1,0,0,1),
(1,0,0,1,0,1), (1,0,0,0,1,1): each pinches to a NEW isolated
point (e.g. (1,1,0,0,0,1) → (0,2,0,0,0)) where {u₀, z₀} is an
opposed-proportional pair and only the z₀ side positively
spans — z₀ REPLACES u₀: ids {z₀, bx(k)n, u_j (j the three
non-positive coordinates), u₅}, again a simplex-6.

**Run-3 probe gates (must pass first).** R3-A pos_span d = 5
unit tests (incl. the simplex-6 normal set TRUE and a 5-subset
FALSE; the FM cross ±e₁,±e₂ TRUE; FM-negative cases FALSE;
an FM-positive all-positive-dependence case of null dim 2:
{e₁..e₅, −e₁−e₂, −e₃−e₄−e₅} TRUE); R3-B dim_pts d = 5 unit
tests (box⁵, 1/2/3/4-coordinate squeezes, the origin simplex-6
pinch, point, empty, vacuous/infeasible constants); R3-C
extrusion consistency d4→d5: the run-2 D4-A net vs its d = 5
extrusion at c ∈ {−9/4, −1, 3/4, 2}: mask keys equal,
dim₅ = dim₄ + 1 wherever the d = 4 region is nonempty,
None ⟺ None. Any gate failure blocks the registered run.

**Registration-time self-audit (mandatory).** The 18-class
split was derived twice by hand as the run-2-verified
mechanism lifted one dimension (4+4+3+3 → 5+5+4+4). Dangers
checked: two-positive s₀=0 parents stay full-dim (their paths
are vacuous-z copies of full-dim parents — skipped);
three-positive parents are full-dim, and their t=0 slices
(dim 4) have vertex centroids carrying only the rank-1
{u₀, z₀} tight pair (no conc; the pair certificate keeps
completeness clean); σ₅=0 parents never pinch at these c;
the t=0 path at (1,0,0,0,0,1) is empty (x₁ ≤ 0 ∩ x₁ = 2);
z₀ ≡ 0 exactly at s₀ = 0. Est. cost: ~3–10 min CPU (C(17,5)
vertex enumerations at d = 5; 192 masks per c). If the
machine disagrees with any registered number, its output is
the CORRECTION (data, not failure) and gets recorded as such.


### §7 run-3 RESULTS (2026-11-18; math/m008_d5_scanner.py +
### -run3.txt, preserved verbatim; ALL PASS, 0 corrections.
### First-hand verification: math/m008_d5_verify.py +
### m008_d5_scanner-run3-verify.txt, ALL PASS)

- **Probe (phase 0) ALL PASS:** R3-A 10/10 (simplex-6 TRUE,
  5-subset FALSE, FM cross TRUE, FM-negative FALSE ×2,
  FM-positive null-dim-2 {e₁..e₅, −e₁−e₂, −e₃−e₄−e₅} TRUE);
  R3-B 10/10 (box⁵, squeezes, point/empty/constants, the
  origin simplex-6 pinch dim 0); R3-C extrusion d4→d5:
  96 masks, 0 mismatches (dim₅ = dim₄+1, None ⟺ None).
- **D5-B: every registered prediction HELD, 0 corrections.**
  One-positive parent dims 5 → 0 → None across
  c ∈ {7/4, 2, 9/4}; size-6 concs 0 / 18 / 0; completeness 0
  at all three c.
- **The 18 matched the registered four-class classification
  EXACTLY (set-equality on every (mask, ids) pair):** 5
  parent masks + 5 t=1 path masks (z₀ redundant at
  (1,0,0,0,0,1), vacuous elsewhere) + 4 vacuous t=0 path
  masks (s₀=0) + 4 z-replacement t=0 path masks at the
  two-positive s₀=1 parents. **The run-2 mechanism is
  dimension-general.**
- **First live SIZE-6 certificates: the SIMPLEX-6**, attrs
  (rank 5, size 6, pair-free, nulldim 1), inward normals
  {−e₁, …, −e₅, (1,1,1,1,1)} at the pinched one-positive
  parents — **the Size Lemma's bound max(4, rank+1) TIGHT at
  rank 5** (size 6 dead through d = 4, live exactly at
  rank ≥ 5). The machine-exercised minimal-size spectrum is
  now complete: {3, 4} at d = 3, {5} at d = 4, {6} at d = 5
  — each = rank+1 at the respective simplex event.
- **First-hand verification (m008_d5_verify.py, ALL
  PASS).** V3-A re-derives the parent (1,0,0,0,0,1) pinch at
  c = 2 WITHOUT the machinery: own C(16,5) exact vertex
  enumeration → the single vertex (2,0,0,0,0); tight ids
  {bx1n, u₁..u₄, u₅}; strictly positive dependence
  μ = (1,1,1,1,1,1) on the full 6 (own nullspace logic);
  every 5-subset dependence-free (minimality). V3-B
  re-derives the z-replacement path ('T',(1,1,0,0,0,1),(0,)):
  own enumeration → the single vertex (0,2,0,0,0); 7 tight
  entries incl. the opposed {u₀, z₀} pair; the z-side
  6-subset has the positive dependence, the u-side has NONE
  (coordinate-1 nullspace argument) → exactly one minimal
  certificate — z₀ replaces u₀. Machinery cross-checks
  identical (ids + attrs (5,6,True,1)).
- **Cost (honest accounting):** run-3 total 73.6 s CPU
  (probe 4.9 s; D5-B 68.9 s: 22.9 / 22.1 / 23.9 s per c);
  778 exact dim computations; 990 pos_span calls; verify
  script 22.3 s — faster than the registered estimate
  (~3–10 min). Apple M1, single process, exact Fractions,
  no randomness.

What this corroborates, precisely: the Size Lemma's
live-prediction half machine-confirmed at TWO successive
ranks (size 5 at d = 4, size 6 at d = 5), with the bound
max(4, rank+1) tight at both; the z-replacement construction
(opposed {u₀, z₀} pair at a one-sided spanning pinch)
generalizes across dimensions as the uniform mechanism
generating the "extra" size-(rank+1) certificates beyond
the pinched parents; extrusion consistency one more
dimension (d4→d5, 96 masks). NOT corroborated: full grid
lines at d ≥ 5, multi-parameter d ≥ 3 families, depth > 2,
and the side-free liveness tests (§7(4) residues stay open).


## 8. Ledger

| Claim | Status | Location |
|---|---|---|
| Prop 0^d (semialgebraicity; curve-finiteness) | PROVED (ports from M007) | §2 |
| Lemma 1^d (unified Squeeze Lemma, both directions) | PROVED | §3 |
| Minimal certificate sizes k+1..2k | PROVED (cited, Davis; d=2 case self-contained via M007 §11(6)) | §3 remark |
| Λ closed; Theorem 1^d (walls ⊆ Λ; K locally constant off Λ) | PROVED | §4 |
| Prop 2^d (structural inertness) | PROVED | §5 |
| Lemma 2^d / Lemma 3^d | PROVED | §6 |
| Theorem L^d (walls ⟺ live certificates) | PROVED | §6 |
| Corollary L1^d (side-free confinement test) | PROVED | §6 |
| d ≥ 3 machine corroboration | DONE for d = 3, run 1: 4 registered lines ALL PASS, 0 corrections (math/m008_d3_scanner.py + -run1.txt; scope limits in §7 results block) | §7 |
| d = 4 machine corroboration (run 2) | DONE: D4-A extruded L-P + D4-B simplex-5 event probe ALL PASS; every registered D4-B/D4-A prediction held; 1 dated correction (the registration parenthetical "t=0 paths are empty" — machine-verified classification of the 14 size-5 concs in the §7 run-2 results block); first-hand verification math/m008_d4_verify.py ALL PASS | §7 run-2 results |
| First live size-5 certificates (simplex-5) | DONE (machine-witnessed at run 2, D4-B c=2): attrs (rank 4, size 5, pair-free, nulldim 1) at the pinched one-positive parents + the z-replacement construction at two-positive parents — the Size Lemma's live prediction at rank ≥ 4 confirmed | §7 run-2 results |
| First live size-6 certificates (simplex-6; run 3) | DONE: ALL PASS, 0 corrections — exactly 18 size-6 concs at c=2 with the registered 4-class split exact (5 P + 5 t1 + 4 vacuous t0 + 4 z-replacement); the Size Lemma's bound max(4, rank+1) TIGHT at rank 5; first-hand verified (m008_d5_verify.py); machine-exercised size spectrum now {3,4,5,6} | §7 run-3 results |
| Typed taxonomy + side-free tests at d ≥ 3 | PARTIAL: typed d = 3 certificates machine-typed at run 1 (conc3 common-line, conc4 simplex, cross-4 via FM); simplex-5 machine-typed at run 2 (d=4), simplex-6 at run 3 (d=5); side-free tests OPEN | §7 |
| Size Lemma (minimal rank-≥2 positively-spanning certificates have size ≤ max(4, rank+1); at d = 3 exactly sizes 3 and 4; sizes 5/6 provably dead code) | PROVED (self-audited at registration, 2026-11-18); 2026-11-18 runs 2–3: live predictions machine-confirmed at ranks 4 and 5, bound TIGHT at both (D4-B, D5-B) | §3 dated remark (Size Lemma); §7 run-2/run-3 results |
| §7 "opposed-projection pair" registration type | RETRACTED 2026-11-18 (phantom: opposed normals at a common tight point force proportional forms, §3 remark); correction + corrected type list in §7 | §7 |
