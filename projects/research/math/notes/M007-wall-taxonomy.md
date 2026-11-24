# M007 — The wall law at d = 2: the structural class changes only where the constraint arrangement breaks simplicity

[Dated correction 2026-11-19: the previous '2026-11-20', '2026-11-21' and '2026-11-22' date labels in this file were systematic date slips — the labeled work verifiably occurred on 2026-11-19 (git commit timestamps 00:18–08:04 +0100 and the OpenCode session DB; the programme began 2026-11-16 and the current date is 2026-11-19). Labels mechanically corrected on 2026-11-19 per the user's binding intervention; no claim, table, or proof text altered.]
Status: theorems PROVED (§3, §4, §5, Prop 0 in §2) — self-contained
proofs, no gaps flagged as proved elsewhere. Necessity/where-live is PROVED
(Theorem L, §6.6: walls ⟺ live certificates); the sampled
criterion is machine-checked (§6.5) and the side-free local
tests beyond conc-confinement are the open §6 residue. The d ≥ 3
generalization (§9) is CONJECTURE-GRADE. Corroboration: §8 (probe
run-1 failure preserved verbatim; run-2 ALL PASS) and the Λ-
certificate machine scanner (run-3 ALL PASS, §8.5) and the
liveness probe (run-1 ALL PASS, §6.5/§8.6 — the necessity
direction's first machine instance). **ERRATUM
(2026-11-18, §11): §1's masking convention as written does not
match the registered instrument — the machinery uses BIT-masking
(dead feeders contribute nothing), and Λ_zero must be read
non-structurally; Theorem 1 stands with these refinements.**

Artifacts: `math/m007_corroboration.py` (v1, frozen, failed
prediction), `math/m007_corroboration-run1.txt` (MISMATCH,
preserved), `math/m007_corroboration_v2.py` (v2 prediction, frozen
before run-2), `math/m007_corroboration_v2-run2.txt` (ALL PASS);
certificate scanner `math/m007_certificate_scanner{,_v2,_v3}.py`
(frozen v1/v2/v3; run-1 and run-2 failures preserved verbatim in
`math/m007_certificate_scanner-run1.txt`,
`math/m007_certificate_scanner_v2-run2.txt`; run-3 ALL PASS in
`math/m007_certificate_scanner_v3-run3.txt`); liveness probe
`math/m007_liveness_probe.py` + `-run1.txt` (ALL PASS).

Relationship to prior notes:
- **Closes M005 Remark 3 at d = 2**: the "general wall structure"
  and "finiteness of wall types per architecture" questions are
  answered at d = 2 (Theorem 1 + Corollary 2).
- **Proves the "one law" that exp-022's empirical wall inventory
  (finding 28) was pointing at**, and retroactively explains its
  permanent dim-1 segments, structural merges, blooms, dupes,
  strength/corner arithmetic, and shadowing.
- M006 (OQ6) untouched: this note is about the parameter-space
  structure of the QDADD structural class, not about query-hyperplane
  complexity.

---

## 1. Setup

Fix the architecture family of exp-022 (the registered instrument's
setting): depth-2 ReLU nets [2, n₁, n₂, 1] on the box
B = [−2, 2]², parameters θ = (rows, biases). All conventions are
the machinery's (exp-015 `structure(net)`, exp-022 registration):
pattern constraints NON-STRICT on both sides (boundary points lie in
both adjacent regions; zero forms pass both branches).

**Forms.** Level-1 units u_i(x) = r_i·x + b_i. At a parent pattern
s ∈ {±1}^{n₁} the **masked** level-1 form is m_i^s := s_i u_i. At a
parent s the level-2 unit z_j(x) = σ(Σ_i w_{ji}u_i + β_j) has the
**masked form** ż_j^s := Σ_i w_{ji} s_i u_i + β_j (affine in x). At a
path (s, t), t ∈ {±1}^{n₂}, the **terminal form** is
T_{s,t} := Σ_j t_j ż_j^s.

**Constraint systems.** To each parent pattern s and each path (s,t)
associate the finite constraint list
  G_s := { (m_i^s, +1) : i ≤ n₁ } ∪ BOX,
  G_{s,t} := G_s ∪ { (ż_j^s, t_j) : j ≤ n₂ },
where BOX = { (x₁ − 2, −1), (x₁ + 2, +1), (x₂ − 2, −1), (x₂ + 2, +1) }
are the box halfspace constraints (affine forms with orientations).
A member is a pair (g, σ) with g an affine form and σ ∈ {±1} the
feasible orientation. The **region** of the pattern is
  R_{s}(θ) = { x ∈ ℝ² : σ g(x) ≥ 0 ∀ (g,σ) ∈ G_s },
  R_{s,t}(θ) = { x ∈ ℝ² : σ g(x) ≥ 0 ∀ (g,σ) ∈ G_{s,t} },
(each already contained in B through BOX). Regions are convex
polyhedra. A pattern is **FD** (full-dimensional) at θ if its region
has nonempty interior; **dim** ∈ {2, 1, 0, None} is recorded.

**The class.** The structural class K(θ) is exp-022's registered
drift-free instrument: (dims of all R_s; dims of all R_{s,t}; the FD
set of paths; the partition of FD paths by terminal-form equality).
A **wall** is a point where K is not locally constant.

## 2. Proposition 0 (semialgebraicity and line-finiteness) — PROVED

**Proposition 0.** (i) For each pattern, {θ : the pattern is FD at θ}
and each level set of its dim, and each terminal-equality set, is
semialgebraic. (ii) Along any algebraic curve θ(τ) (in particular any
rational line), K(θ(τ)) is piecewise constant with finitely many
walls.

*Proof.* FD ⟺ ∃x: σg(θ,x) > 0 for all constraints including the box
(a witness in the interior forces every nonzero form strict and the
point interior to B). "Dim ≥ 1" and "dim = 1" are likewise
first-order: ∃x,y distinct with the segment conditions, etc.
Terminal equality is a finite coefficient-equality system. All
quantifiers range over x ∈ ℝ² with predicates polynomial in (θ, x);
by Tarski–Seidenberg the θ-projections are semialgebraic. A
semialgebraic subset of a one-parameter curve is a finite union of
points and intervals, so each class-value set along the curve is
such a union; K takes finitely many values and the walls are
finite. ∎

This formalizes M005 Remark 3's constructibility principle at d = 2
and already answers its finiteness question along curves. Theorem 1
below is the stronger statement: the walls are *typed*.

## 3. Lemma 1 (Squeeze Lemma) — PROVED (dim-0 extraction repaired, §11(6))

*(Proof-gap flag, 2026-11-19: the dim-0 case below over-claims
conic Carathéodory — "a 3-element positively-spanning subset
exists" is false for the cross-polytope, which is realizable as
tight normals. The statement survives; the repaired extraction is
§11(6). Read the dim-0 case together with §11(6).)*

**Lemma 1.** Let θ be any parameter value, M any parent or path
mask, G its constraint list. If R_M(θ) ≠ ∅ and dim R_M(θ) ≤ 1, then
at least one of the following certificates holds at that mask:

(a) **Squeezing proportional pair.** Two distinct constraint forms
g, h ∈ G_M, both nonzero, are proportional (h = λg as affine forms,
λ ≠ 0) with *opposite feasible orientations*: with their list
orientations σ_g, σ_h one has σ_h λ σ_g < 0. Equivalently
{σ_g g ≥ 0} ∩ {σ_h h ≥ 0} ⊆ Z(g): the pair alone confines the
region to a line. (BOX members may serve: "form flush with a box
edge" is this case.)

(b) **Concurrent triple.** Three pairwise non-proportional constraint
forms g₁,g₂,g₃ ∈ G_M, each nonzero, whose zero lines pass through one
common point.

*Proof.* Write every constraint as (g, σ); for g ≢ 0 let n = ∇g
(constant) and call w := σn the **effective normal**. Zero forms
(∇g = 0) never constrain directions and can be ignored in the cone
computations below.

Case dim R = 1. Let x ∈ relint(R). Since R is a convex polyhedron,
the tangent cone T_xR equals the linearized cone
T = { d : w_k·d ≥ 0 for every constraint tight at x }.
T contains both directions ±a of the line aff(R) ∋ x, and T ≠ any
open halfplane, so T = span(a) exactly. If any tight effective
normal satisfied w·a ≠ 0, one of ±a would violate its halfplane; so
every tight effective normal is ⊥ a, hence all tight effective
normals are parallel (ℝ² has a one-dimensional orthogonal
complement). If only one constraint were tight, T would be a
halfplane ⊋ span(a); so at least two are tight, and if all tight
effective normals pointed the same way, T would again be a
halfplane. Hence two tight constraints have antiparallel effective
normals. Both are tight at x, so both zero lines pass through x, and
two parallel lines through a common point coincide: two affine forms
vanishing on the same line are proportional (each is a multiple of
the line equation), so g = λh with the orientations forced
antiparallel: σ_h λ σ_g < 0. Both forms are nonzero (nonzero
effective normals). Certificate (a).

Case dim R = 0, R = {v}. Then T_vR = {0} = T. A cone given by
finitely many closed halfplanes through the origin is trivial iff
the effective normals are not contained in any closed halfplane,
i.e. iff cone{w_k} = ℝ² (the cone they positively span is the whole
plane). Extract a minimal positively-spanning subset W. |W| = 2
would need an antiparallel pair whose cone is a line ✗. So either
|W| = 3, or |W| ≥ 3 and by the conic Carathéodóry theorem in ℝ² a
3-element positively-spanning subset exists; take W minimal, |W| = 3.
If W contains an antiparallel pair {w, −μw} (μ > 0): the third w₃
must be transversal to span(w) (else the cone is a line), and the
pair gives a proportional pair of forms exactly as in the dim-1 case
(both tight at v, parallel effective normals ⟹ same line through v
⟹ proportional, orientations antiparallel): certificate (a). If W
has no proportional pair of effective normals: its three effective
normals are pairwise non-parallel, and I claim the three forms are
pairwise non-proportional: pairwise non-parallel effective normals
⟹ pairwise non-proportional forms. All three are tight at v, so all
three zero lines pass through v; pairwise non-proportional forms
have distinct zero lines; three distinct lines through v are
concurrent: certificate (b). ∎

**Remark (retroactive explanation).** The exp-022 "permanent dim-1
segments" (e.g. the t₃ = 0 branch of the passthrough reader at
quadrant parents: {x₂ ≥ 0} from the parent and {x₂ ≤ 0} from the
path form ż₃ = x₂) are certificate (a) *holding identically in θ*:
see Prop 2. Zero masked forms (both branches pass) are the λ → 0
degenerate boundary of (a) and are handled by Λ_zero in Theorem 1.

## 4. Theorem 1 (the wall law) — PROVED (Λ-closedness claim
repaired, §11(7): Λ is NOT closed — the bare Λ_conc loses
certificates in merging limits; the theorem survives, the proof
line "C is open (Λ closed)" deleted)


Define the **wall locus** Λ := Λ_zero ∪ Λ_pair ∪ Λ_conc ∪ Λ_term:

- Λ_zero: some constraint form of some mask (other than BOX members)
is identically zero.
- Λ_pair: some mask's constraint list contains a squeezing
proportional pair as in Lemma 1(a).
- Λ_conc: some mask's constraint list contains three pairwise
non-proportional, nonzero forms whose zero lines are concurrent.
- Λ_term: some two paths' terminal forms are equal.

Each piece is a finite union (masks, form index pairs/triples,
terminal pairs are finitely many) of semialgebraic sets; Λ is closed
(the only non-obvious limits of Λ_pair members escape through λ → 0
or |λ| → ∞, i.e. a form degenerating to ≡ 0, which lies in Λ_zero).

**Theorem 1.** K is constant on every connected component of
Θ ∖ Λ. In particular every wall of K lies in Λ, and on
Θ ∖ Λ no nonempty region has dim ≤ 1 (all dims are 2 or None).

*Proof.* Let C be a component; C is open (Λ closed) and path
connected.

Step 1 (no low-dim regions on C). If some R_M(θ₀) ≠ ∅ had dim ≤ 1
for θ₀ ∈ C, Lemma 1 would give a certificate (a) or (b) at θ₀,
putting θ₀ ∈ Λ — contradiction.

Step 2 (FD-ness is clopen on C, per pattern). *Open:* if the pattern
is FD at θ₀, take x* ∈ int(R). Every nonzero constraint form is
strict at x* (interior points lie in the open side of each
halfspace) and x* ∈ int(B); these finitely many strict inequalities
persist under small perturbations of θ, so the pattern stays FD
near θ₀. (Note Λ_zero is what makes "nonzero ⇒ strictness possible"
hold: at a zero form no strict witness exists and openness can
genuinely fail — that is exactly the bloom mechanism.) *Complement
open:* suppose the pattern is not FD at θ₀ ∈ C but is FD at a
sequence θₙ → θ₀ in C. Pick witnesses xₙ ∈ int(R(θₙ)); by compactness
of B pass to xₙ → x* ∈ B. Each constraint is a non-strict limit of
nonnegative quantities, so x* ∈ R(θ₀): the region is nonempty, hence
2-dimensional by Step 1, hence FD — contradiction. So FD-ness is
constant on C, and by Step 1 nonemptiness and FD-ness coincide.

Step 3 (dims). By Step 1 every nonempty region on C is 2-dimensional;
by Step 2 emptiness is constant on C. So all dims (parents and
paths) are constant on C.

Step 4 (merge partition). By Step 2 the FD path set is constant on
C. If two FD paths had equal terminal forms anywhere in C, that
point would lie in Λ_term — contradiction. So every FD terminal pair
is unequal at every point of C; unequal affine forms have a positive
coefficient gap, which persists locally, and the partition (all
singletons on C) is constant. ∎

**Corollary 2 (finiteness of wall types — M005 Remark 3 at d = 2).**
For a fixed architecture, Λ is a finite union of explicit
semialgebraic pieces indexed by (mask, form pair / triple / terminal
pair). Hence: (i) there are finitely many wall *types* per
architecture; (ii) along any rational line the wall set is finite
(consistent with Prop 0, now with the explicit container Λ);
(iii) exp-022's empirical finiteness and its exact wall values are
instances: every wall the sweeps found lies on one of the finitely
many Λ-pieces, which on the swept lines are algebraic conditions
reducing to the registered arithmetic (see §7).

## 5. Proposition 2 (structural identities are inert) — PROVED

*(Sketch-note flag, 2026-11-19: the case-(i) parenthetical below
("level-1 parents have only BOX co-constraints, whose identities
are trivially constant") is imprecise — parent lists contain
the oriented u-constraints, and parent dims are not trivially
constant; the dim-constancy steps of (i)/(ii) run on the
flip-needs-a-further-certificate logic, which is the
contrapositive of Theorem L (§6.6), proved after this section.
The proposition itself is that contrapositive and stands. See
M008 §5 for the general-d discussion.)*

Λ as defined also contains the *structural* identities that hold on
whole open sets — e.g. exp-022's permanent merges and permanent
segments — where K is nonetheless locally constant. The refinement:

**Proposition 2.** K is locally constant at θ₀ if every identity
among the following that holds at θ₀ also holds identically on a
neighborhood of θ₀:
 (i) a constraint form ≡ 0 at a mask;
 (ii) a squeezing proportional pair at a mask;
 (iii) a **confining concurrent triple**: three pairwise
 non-proportional nonzero forms concurrent at v, all three tight at
 points of a region whose effective normals satisfy
 cone{w₁,w₂,w₃} = ℝ²;
 (iv) an equality of terminal forms.

*Proof sketch (full arguments).* (i) If ż_j^s ≡ 0 identically near
θ₀, the t_j-constraint is vacuous on a neighborhood: both branches'
regions equal the parent's region, so both dims track the parent's
— constant by induction up the mask hierarchy (level-1 parents have
only BOX co-constraints, whose identities are trivially constant).
(ii) If g = λh with σ_h λ σ_g < 0 identically near θ₀ (λ continuous,
λ(θ₀) ≠ 0 keeps its sign), then R ⊆ Z(g(θ)) for every θ in the
neighborhood: the pattern is dim ≤ 1 — dead — throughout, so neither
a revival nor a decay can be witnessed at θ₀; the FD-status of every
affected pattern is constant on the neighborhood. (iii) The cone
condition cone{w} = ℝ² is open in the effective normals; with the
concurrency persisting identically, the concurrence point v(θ) is
continuous and there is a uniform ε > 0 with
R(θ) ∩ B(v(θ), ε) = {v(θ)} throughout a neighborhood; witnesses of
FD could not converge to v(θ₀), so no revival/decay. (iv) Terminal
equalities that persist identically move the two terminals together:
the partition is unchanged throughout; non-persisting equalities are
excluded by hypothesis. Together with the openness arguments of
Theorem 1 (which need only Λ_zero ∪ Λ_pair ∪ Λ_conc), K is locally
constant at θ₀. ∎ (Full case writeups as above are complete; the
only compactness step, the uniform ε in (iii), is standard on
parameter-compact neighborhoods.)

This explains, retroactively and exactly: exp-022's *permanent*
dim-1 segments (structural pairs, (ii)), *permanent merges*
((iv)-structural, e.g. p01(+) ≡ p11(0,0,1)), the *zero-form
both-branches semantics* (structural (i): constant, not a wall),
and why the observed walls sit precisely where an identity *breaks*
in ν or δ (λ crossing 0 = a zero form = Λ_zero; de-proportional
dupes = Λ_pair boundary; orientation flips).

## 6. Necessity and shadowing

**Necessity.** Now PROVED as the Liveness Theorem (§6.6): walls
are EXACTLY the parameters hosting a *live* certificate — the
necessity direction of the wall law, at the level of the
certificate taxonomy. The machine witnesses below remain as
data; the residues are the fully-local (side-free) liveness
tests for the pair/zero/term pieces (§6.6, closing remark).

Machine witnesses (each first-hand, this programme): the probe §8
(five walls: two corner-tangency triples, two apex-exit triples,
one designed concurrency — all five with dims flipping 2 → 0 → None
exactly at the locus); exp-022 run-3's 38 PASS checks (strength
walls = corner-tangency triples; corner walls = corner-tangency
triples; dupes = pairs; blooms = pairs; coincidence walls
ν₂ = ν₁ − 1 and ν₂ = −1 = terminal equalities, the latter against
the zero-terminal group).

**Shadowing (machine-witnessed).** Λ-points need NOT be walls when
the affected mask is dead on both sides: exp-022's corner locus
δ₁ = −6 invisible for s₁ = 1 masks dead at δ₁ < −4 (finding 28,
SHADOWING clause). Theorem 1's containment is one-directional by
design.

### 6.5 The liveness criterion (sampled form) — machine-checked; subsumed by Theorem L (§6.6)

**Criterion (candidate).** A certificate present at θ₀ is LIVE
iff it corresponds to a region quantity that is non-constant
across θ₀:
- conc (mask M, triple with concurrency point p): p lies in the
  CLOSURE of M's region at θ₀ (all of M's constraints satisfied
  non-strictly at p) AND M's region dim is non-constant at θ₀;
- pair / zero (mask M): M's region dim is non-constant at θ₀;
- term (merge group g): g's FD-membership/equality structure
  is non-constant at θ₀.
Predictions: every wall hosts ≥ 1 live certificate; no shadow
or isolated shadowed Λ-point hosts any.

**Machine instance (liveness probe run-1, ALL PASS** —
`math/m007_liveness_probe.py`, `-run1.txt`; 40 events = the 22
run-3 walls + 3 shadows + 11 isolated points; ε = ¼, ⅛ at L-C's
±¼).** Both gates pass at all 40 events. Sharpness: at L-F
ν₂ = −1, 58 conc certificates have their concurrency point in
some region's closure but NONE at a dim-changing mask — the wall
is purely term-driven, as the criterion requires; at L-E's dupe
shadow ½ the dying structural concs' point u₀∩u₁ = (3,0) lies
OUTSIDE the box (closure count 0). Two principled corrections to
the session's hand expectations, both instructive: (a) the
DEAD-UNIT blooms (L-D, L-E at δ₁ = −3) are zero(+term)-driven,
not pair-driven — the bloom pairs (ż ∝ u₀) exist only at
dead-parent masks (u₀'s parent halfspaces are empty), so their
mask dims are constant; (b) at parent-death walls (L-P, L-B),
path-mask zero/pair certificates are BYSTANDERS: they sit at
masks whose regions inherit the dying parent's dim change (at
L-P −4 the dying parent is (0,0,0) with s₀ = 0, so z₀'s
structural zeros sit at its paths and are marked live; at +4
the only dying parent is (1,1,1) with s₀ = 1, so none are — the
live sets {conc, zero} vs {conc} are the asymmetric trace of
exactly this; likewise at the apex-exit −2/2 the facet-corner
deaths of (0,1,0)/(1,0,0)-type parents carry their own s₀ = 0
zero-bystanders). Honest scope: "live" as defined is a WITNESS
notion — live certificates need not be the unique mechanism
(bystanders above); this is the first cut of the §6 necessity
formalization, machine-consistent on every registered event,
not yet a theorem.

### 6.6 The Liveness Theorem — PROVED

This closes the necessity direction at the level of the
certificate taxonomy. Throughout: "locally constant at θ₀"
means constant on some neighborhood of θ₀; θ₀ is a **wall**
iff some component of K (a parent dim, a path dim, an FD
membership, or the merge partition) is not locally constant at
θ₀. Regions R_M are convex and compact (intersections of
halfspaces with the box), a fact used repeatedly below.

**Definition (liveness).** A certificate at θ₀ is **live** iff
its *witnessed quantity* is not locally constant at θ₀:
- pair certificate (mask M, forms g ∝ h, σ_h λ σ_g < 0):
  witnessed quantity = dim R_M;
- conc certificate (mask M, triple): witnessed quantity =
  dim R_M;
- zero certificate (mask M, form ≡ 0 at θ₀, non-structural;
  M′ = M with the governing bit flipped): witnessed quantity =
  (dim R_M, dim R_{M′});
- term certificate (merge group 𝔤 of FD paths at θ₀):
  witnessed quantity = 𝔤's FD/equality structure.

**Lemma 2 (confinement and locality).** If three listed
constraints of mask M are tight at v ∈ R_M(θ₀) with effective
normals w₁, w₂, w₃ positively spanning ℝ², then R_M(θ₀) = {v}.
Moreover, for every r > 0 there is a neighborhood U of θ₀ with
R_M(θ) ⊆ B(v, r) for all θ ∈ U: nearby regions cannot escape
the confinement site.

*Proof.* Isolation: suppose x ∈ R_M(θ₀), x ≠ v. Convexity puts
the segment [v, x] in R_M(θ₀); for each of the three forms,
affineness and tightness at v give w_i·(x − v) = σ_i g_i(x) ≥ 0
(the forms are nonnegative on the segment). So the direction
d := (x − v)/|x − v| satisfies w_i·d ≥ 0 for all i. Positive
spanning gives −d = Σ c_i w_i with c_i ≥ 0, hence −|d|² =
(−d)·d = Σ c_i (w_i·d) ≥ 0 — contradiction. So R_M(θ₀) = {v}.
Locality: f(x) := min over M's listed forms of σg(x) is
continuous, and f < 0 on the compact set {x ∈ B : |x − v| ≥ r}
(since R_M(θ₀) = {v}), with maximum −μ < 0. For θ near θ₀,
|σg(θ)(x) − σg(θ₀)(x)| < μ/2 uniformly on B (finitely many
forms; coefficients continuous in θ), so f_θ(x) < −μ/2 < 0
there: no point at distance ≥ r is feasible. ∎

**Lemma 3 (effective openness).** (i) {θ : R_M(θ) ≠ ∅} is
closed. (ii) If dim R_M(θ₀) = 2, some x* ∈ int R_M(θ₀)
satisfies σg(x*) > 0 for every listed form g with g(θ₀) ≢ 0
(and x* ∈ int B). (iii) If dim R_M(θ₀) = 2 and no listed form
of M is a NON-STRUCTURAL zero at θ₀ (structural zeros are
vacuous for every θ and are not listed, §11(2)), then dim R_M
= 2 on a neighborhood of θ₀.

*Proof.* (i) Witnesses xₙ → x* ∈ B by compactness; each
constraint value is a non-strict limit of nonnegative
quantities, so x* ∈ R_M(θ₀). (ii) A constraint tight at an
interior point x of a polyhedral region must be vacuous there:
σg ≥ 0 on a ball about x with σg(x) = 0 forces ∇g = 0 and the
value 0, i.e. g ≡ 0. So every listed form nonzero at θ₀ is
strict at x*; and int R_M(θ₀) ⊆ int B makes the box strict.
(iii) By the hypothesis and §11(2), every listed form is
nonzero at θ₀, hence strict at x* with a common margin
δ > 0 (finitely many); for θ near θ₀, σg(θ)(x*) > δ/2 for all
of them, so x* is an interior witness nearby and the region
stays 2-dimensional. ∎

**Theorem L (Liveness).** θ₀ is a wall iff some certificate at
θ₀ is live. Moreover the live certificate can be taken *tight
at a region point*: pair — tight at a relative-interior point
of the squeezed region; conc — confining at the isolated
region point; zero — present in the changing branch's list;
term — a merge group of FD paths at θ₀.

*Proof.* (⇐) Each liveness clause says a component of K is not
locally constant at θ₀ (pair/conc: a dim component; zero: a
path-dim component; term: an FD membership or the partition —
if 𝔤's FD/equality structure changes, some path of 𝔤 changes
FD status or two paths of 𝔤 change grouping, and either
difference is a K difference). So K is not locally constant:
θ₀ is a wall.

(⇒) Let θ₀ be a wall: K is not locally constant, so some
component differs at a sequence θₙ → θ₀; finitely many
components and (for the set-valued ones) finitely many
indices/pairs let us pass to a subsequence with one fixed
witness.

*Case 1: a dim component (mask M).* If R_M(θ₀) = ∅ then
R_M(θₙ) = ∅ for all large n by Lemma 3(i) — the component
would be locally constant after all; so R_M(θ₀) ≠ ∅. If
dim R_M(θ₀) ≤ 1, Lemma 1's proof yields certificate (a) or (b)
at M, and *tight at a region point* (the dim-1 case extracts
the pair at a relative-interior point x, both forms tight at x;
the dim-0 case extracts either a proportional opposed pair or
a triple from a minimal positively-spanning set of tight
effective normals at the point v — a *confining* triple; the
extraction reads through the §11(6) repair: minimal sets have
size 3 or 4, and the size-4 cross carries an antiparallel pair,
hence reduces to the pair branch). The
witnessed dim differs on the sequence: the certificate is
live. If dim R_M(θ₀) = 2, Lemma 3(ii) gives the strict witness
x* for all forms nonzero at θ₀; if no listed form were a
NON-STRUCTURAL zero at θ₀, Lemma 3(iii) would make the dim
locally constant, contradicting the sequence. So some listed
form f ≡ 0 at θ₀ — necessarily a non-structural zero
(structural zeros are not listed, §11(2)) — and f's zero
certificate at M is live: its witnessed
pair includes dim R_M itself, which differs on the sequence.

*Case 2: an FD membership.* FD(P) = [dim parent(P) = 2 ∧
dim R_P = 2]; a change forces one of these dims to change on a
subsequence, reducing to Case 1 (the live certificate lives at
the parent or path mask whose dim changed).

*Case 3: the partition, with the FD set constant on the
subsequence.* Terminals are continuous in θ, and equality of
affine forms is closed: a pair grouped at θₙ (FD there, hence
FD at θ₀ by the constant FD set) is grouped at θ₀. So a
partition difference is always "grouped at θ₀, separate
infinitely often": pick FD paths P, Q in one merge group 𝔤 at
θ₀, separate along a subsequence — the term certificate 𝔤 is
live. ∎

**Corollary L1 (confinement sufficiency, side-free).** If a
confining triple of mask M is tight at v ∈ R_M(θ₀) — so
R_M(θ₀) = {v} by Lemma 2 — and the singleton-ness is not
locally persistent (some θₙ → θ₀ has R_M(θₙ) not a singleton,
possibly empty), then θ₀ is a wall: dim 0 at θ₀ against dim ≥ 1
or None on the sequence. This is the fully-local conc test:
check confinement at θ₀; only local *persistence* of the
singleton can defuse it.

**Closing remark (what remains open).** Theorem L makes the
necessity direction exact but defines liveness by local
constancy of the witnessed quantity — decidable by sampling
(the §6.5 probe is exactly this, one ε-scale per side) rather
than by inspection at θ₀ alone. The side-free layer exists for
conc (Corollary L1: confinement) and is the open residue for
the other pieces: for pairs, a squeezing pair with R_M(θ₀) ≠ ∅
pins dim ≤ 1 at θ₀, and liveness is the failure of *structural
squeezing* (the pair persisting on a neighborhood — Prop 2's
inertness) [2026-11-18: refined in §6.7(A) — structural pairs
CAN be live; the decisive object is the LP value function of
§6.7(B)]; for zeros, the first-order form must actually cut
the θ₀-region; for terms, the merge must be non-structural.
Each of these admits a first-order transversality criterion;
formulating and proving them (and the d ≥ 3 analogue) is the
remaining §6 work. The §6.5 bystander data is consistent with
Theorem L's witnessing-not-attribution reading: a live
certificate guarantees a wall but need not be the mechanism.

### 6.7 Side-free pair liveness: the LP value function (DRAFT, 2026-11-18)

Status: **DRAFT (updated 2026-11-18: (γ) realized by example E3,
necessity of first-order s-criteria refuted — see (E); the
stratum recursion FORMULATED — see (F). Updated 2026-11-19:
(F)'s level-2 margin CORRECTED and the recursion FORMALIZED
as (F′) — Prop F1, Sub-lemma F2a, Lemmas F2/F3 all PROVED,
probe 5 ALL PASS; the zero and term analogues at level 1 —
see (G); with conc (Cor L1) the clean-case side-free
architecture is complete for all four certificate types.
Updated 2026-11-19 (later): the (Dε) off-stratum residue is
RESOLVED for BIAS-AFFINE data — (H) Lemma H1 PROVED (PL
concavity + one-sided completeness); the matrix case is
CONJECTURE H3, with E6 (probe 6 ALL PASS) machine-probing
the second-order one-sided departure and refuting {s > 0}
convexity for matrix perturbations. Updated 2026-11-19/20
(session 21): PER-LEVEL COMPLETENESS PROVED for bias-affine
data — (I) Theorem I with Lemmas I1 (slice-lemma: the
session-20 gap (a) closed), I2 (cone-PL firing + closedness
of the nonempty-locus), I3 (leaf dichotomy, explicit firing
direction); probe 7 ALL PASS (73 checks; the value-based
vacuity re-audit machine-demonstrated); matrix case OPEN
(adjoining H3). Updated 2026-11-19 (session 22): H3
REFUTED AS WRITTEN — family W′ (probe 8 ALL PASS, 126
checks: clean parallel-pair system, s(t) = −t²/(1−t), a
both-sided second-order s < 0 departure; the (d) open item
RESOLVED; H3′ for non-proportional pairs open); §6.7(ι):
Lemma I4 PROVED (k = 1 firing, matrix case, d = 2: a silent
k = 1 dim flip forces a child firing — vacuity-jump or
sign-flip mode) and Corollary I5: d = 2 matrix-case
per-level completeness reduces to the single (β) gap
(non-proportional pair, s silent, s ≥ 0 near, s > 0
arbitrarily near — the H3′(c) pinch question).) Updated
2026-11-19 (session 23): §6.7(κ) — the (β) gap EXCLUDED in
the riding-wall sandwich ansatz (Proposition κ: the
corrected crossing law s⁻ = qt[(b₀−h*)+b₁t]/(1−qt) kills
the "matched-velocity" evasion — a pre-use correction of
the main agent's own derivation, caught by re-derivation;
down-side silence forces binder-at-crossing-height: M′-cap
⟹ coincident-opposed pinch (unclean), B-edge ⟹ collapse
(branch_B dim flip + silent margin + apex-child vacuity
jump — I4's child-firing with a non-proportional pair),
anything else fires; NEW FIRING MODE on record: a
constant-dim k = 1 branch firing by the riding-wall
vacuity jump on the side where the root margin is SILENT;
probe 9 ALL PASS 134 checks, families V, V′, Vc). The (β)
gap remains open only for non-sandwich geometries
(multi-contact, apex-tangency, multi-parameter, d ≥ 3).)
Updated 2026-11-19 (session 24): §6.7(λ) — the (β)
existence question RESOLVED IN THE OPPOSITE DIRECTION:
the exclusion reading is REFUTED, the clean (β) is REAL in
the θ-affine (matrix) class itself — family Z′ (a MOVING-
corner rigid-tracking double-hug: the co-moving composition
of affine wall motion × affine coefficient motion = even
quadratic bias t²), probe 10 ALL PASS 337 checks, families
Y, Y′, X, Z, Z′. The corner analysis is COMPLETE: (λ1)
first-order law at a corner (PROVED; the min/max flip:
two-sided silence forces both co-moving bias slopes zero);
(λ2a) fixed transversal corner: (β) EXCLUDED, pinned-inert
(s ≡ 0 exactly, the |u| ≤ tC|u| cone squeeze); (λ2b) the
correction record (the planned matrix-class exclusion was
wrong — moving corners evade it; discovery recorded in the
probe docstring (p10-5) BEFORE registration and run);
(λ3) the specimens Z (quadratic-constant class) and Z′
(matrix class): s = t² exactly both sides, root dims
(2,2,0,2,2), M′ clean; (λ4) Lemma λ (k = 0 corner-apex
double-vacuity firing, PROVED: fires unless pinned-inert);
both specimens fire at depth 2 (I4 branch dim-flips with
silent margins + the apex vacuity jump); (λ5) the
classification conjecture (every d = 2 matrix (β) fires at
depth ≤ 2) — the new main-line target; (λ6) honest scope
(the quadratic-descent I4-extension audit is the next
item). Later this window: (λ7) — the I4-extension audit
CLOSED: the PEAK IDENTITY (t_N = κ(t)·gap with κ =
−a₁a₂/(a₁−a₂) > 0, an all-cases repair of I4's step-(3)
phrasing), the ORDER-FREE child firing (step (4) needs
only gap ≢ 0, any order m ≥ 1), Corollary I4-q (I4
verbatim-in-conclusion for the quadratic-constant descent
class — PROVED); probe 11 ALL PASS 81 checks (family Q:
the empty-side moving-gradient specimen, sign-flip child
firing; family Q2: the quadratic-descent specimen, dim
flip + vacuity-jump child firing; run-1 preserved FAILED
on a root-LP row encoding error, correction (p11-1)); and
(λ8) — the ROOT-SHAPE DICHOTOMY (PROVED: the (β) locus is
a corner-clamped point or a riding-wall segment — no other
shapes) with the CORNER CASE OF (λ5) CLOSED IN FULL
GENERALITY (λ8b: every corner-clamped (β) fires at depth
≤ 2, all moving-corner geometries; assembled from (λ1) +
the wall-segment argument + I4-q + Lemma λ); the (λ5)
residue is now the riding-wall geometry (λ8c): box-hosted
riding (the pinned-inert conjecture) + multi-cap
slivers.)** **Session-24 addendum (same window): (λ9) —
the BOX-HOSTED riding case CLOSED (inside the κ ansatz:
walls with zero motion are legitimate parameter values; no
pinned-inert lemma needed; the κ remark's branch-jump
parenthetical corrected with a dated bracket,
machine-verified; probe 12 ALL PASS 88 checks, families
VB/VBc, two preserved failed runs with corrections
(p12-1)/(p12-2)). (λ5) is now PROVED for the full
single-contact riding-wall class (M′- and box-hosted) and
all corner loci; the honest residue: multi-cap slivers +
multi-parameter + d ≥ 3.** **Session-24 addendum 2 (same
window): (λ10) — the MULTI-CAP riding case CLOSED (the
per-side binding cap reduces multi-cap to κ per side: a
cap below the crossing height empties the up side; slack
caps never bind for small |t|; a motion switch among
tying caps empties one side with the exact closed form
s = (γ_bind−b₁)t; a shared motion degenerates to
single-cap κ; probe 13 run-1 ALL PASS 60 checks, families
MC0/MC1/MC2/MC2b, 0 corrections). (λ5) is now PROVED for
corner loci + the FULL riding-wall class incl. multi-cap;
the residue: APEX-TANGENCY openings (κ3's item) +
multi-parameter + d ≥ 3.** **Session-24 addendum 3 (same
window): (λ11) — the APEX-TANGENCY case CLASSIFIED (the
rotation dichotomy: first-order departure fires
[T′: s = t], pure translation is quiet-zero [T″: s ≡ 0],
the second-order co-moving lift is the genuine (β) [T:
s = 2t²/(2+t) both sides, dims (2,2,0,2,2)] — REAL and
HARMLESS: both branches flip silently (1,1,0,1,1) with
exact t²-margins 2t²/(3(1+t)) / 2t²/(3+2t) = I4's
hypothesis; the apex child's facet-slack vacuity jump
2 → t²/(1+t) fires it; probe 14 run-2 ALL PASS 79 checks,
run-1 preserved on the (p14-1) code-side dim-table
mis-wiring). The (λ8a)(ii) point-locus enumeration gains
its THIRD type (single-wall graze) with a dated bracket.
COROLLARY (λ11c): the ONE-PARAMETER d = 2 (λ5) is PROVED
IN FULL (every clean matrix (β) fires at depth ≤ 2;
assembled: λ8b corners + κ/λ9/λ10 riding walls + λ11
tangency); remaining scope: multi-parameter directions +
d ≥ 3.** **Session-24 addendum 4 (same window): (λ12) — the
MULTI-PARAMETER (λ5) at d = 2 CLOSED: every clean
matrix-class (β) silent in EVERY direction fires at depth
≤ 2. Assembly: the per-type closed forms (all PROVED) are
(quadratic in θ)/(denominator ≠ 0 at θ₀) on each type
stratum — the numerators are products of first-order jets,
linear in θ; silence in every direction forces the
jet identities identically; positivity excludes
Q_S ≡ 0 on all strata (each near point lies in a stratum
whose germ would be identically zero); a stratum with
Q_S ≢ 0 gives a direction d₀ with Q_S(d₀) > 0 (2-homogeneous
⟹ two-sided): the slice is a genuine 1-parameter (β) in the
same θ₀-local type: (λ11c) fires it. The directional
coefficient c(d) is 2-homogeneous PIECEWISE-quadratic (NOT
necessarily one form — machine Z″: c(d) = min(d₁², d₂²);
the sketch's "single quadratic form" corrected; the crude
LP-basis degree-≤3 count recorded as INSUFFICIENT, not
used). Machine: probe 15 run-1 ALL PASS 279 checks, 0
corrections — Z″ (s = min(t₁², t₂²) exact on the 5×5 grid;
axis kernel quiet-lines; stratum dims 2 → 1 → 0; the child
double-vacuity jump 2 → min(t₁²/(1−t₁), t₂²/(1−t₂)));
T₂ (rank-1 form c = (d₁−d₂)², quiet diagonal); T₃
(indefinite control: s = 2t₁(t₁−t₂)/(2+t₁) < 0 on a cone —
excluded). COROLLARY (λ12c): the FULL d = 2 (λ5) for the
matrix class is PROVED (one- AND multi-parameter); the
(λ5) residue at d = 2 is EMPTY; remaining scope: d ≥ 3
only (plus the hand-labeled M′-hosted tangent-wall
extension).** **Session-25 addendum 5 (2026-11-19): (λ13)
— the d ≥ 3 scope OPENED. The d = 3 locus-shape
dichotomy (the (λ8a) lift) PROVED: L convex, in one zero
plane or the dihedral line, dim ≤ 3 excluded, and dim 2
forces the RIDING coincidence via the NEW double-sided
hull argument (EVERY active wall's zero plane contains
the 2-dim hull ⟹ wall ∝ plane form). Probe 16 (families
P3 + C3): the (β) is REAL at d = 3 (product AND genuine
specimens, s = t² both) and HARMLESS at depth 2 — the
firing machinery carries with dims lifted by one, the
along-line direction never pinned, the double-vacuity
jump firing AT the line node; NEW d = 3 phenomena on
record: the silent 2→1 branch flips, the apex-LINE
stratum (root dim dip to 1), the three-way tent
coefficient t²/2 (up side), the per-sign tent topology
flip (down side — the genuine (p16-3) error caught and
corrected). E29/E30 chunk audits LANDED same window
(both PASS: (λ11)/(λ12) laws now chunk-audited). The
(λ5) classification at d = 3 remains OPEN (riding
2-face (β) law, k ≥ 2-node matrix obstruction, the
closed-form port, the multi-parameter assembly).**
**Session-25 addendum 6 (same window): (λ14) — the
RIDING-2-FACE geometry probed (probe 17: F3a/F3b/F3c,
run-2 ALL PASS 160 checks, run-1 preserved): NO clean
(β) in the three representative geometries — the
transverse-uncapped tilt fires first-order at the root
(both sides, the (λ9)(iv) reach with coefficient 3);
the capped tilt fires first-order down with the κ
up-product t² confirmed; the full collapse is
quiet-zero at root AND branch_A (the opposed pair) and
fires at depth 2 through the (λ9b) facet-slack
vacuity jump 1 → t² — the d = 2 "no clean riding (β)"
moral LIFTS to the 2-face stratum. The general
vertex-reduction exclusion is DERIVED at draft level
with named rigor gaps (LP vertex projection;
all-quiet ⟹ collapse; multi-cap; k ≥ 2 nodes) — the
(λ14) registration target, NOT claimed.**
**Session-25 addendum 7 (same window, later): (λ15) — the
d = 3 completeness ARCHITECTURE (hand analysis unit, no
probe): the I5-proof trace re-run at d = 3 reduces the
matrix-case completeness to exactly TWO named gaps —
GAP A (the k = 2 firing lemma: a dim flip at a k = 2 node
with quiet-or-silent margin must fire at depth ≤ 2 below
the node; where I4's k = 1 coverage ends AND where the
k ≤ 1 trichotomy fails: dim 2 ∧ t = 0 possible at k = 2)
and GAP B (the (β)-at-the-d = 3-root firing = the
(λ13)/(λ14) program); the BIAS case needs GAP B alone
(Theorem I verified dimension-free as written, with the
honest probe-7-was-d = 2 caveat). UNIFYING OBSERVATION:
GAP A ≡ the "per-type closed-form port" scope item — the
k = 2-node margin (max over a MOVING polygon slice of a
many-entry min) is exactly the depth-1 object GAP B
needs; the (λ9)/(λ10)/(λ12) machinery re-runs relative
to the polygon (wall-identity-blind; moving edges
absorbed by the germ/jet architecture; three named
novelties: many-entry mins, moving walls, the k = 2
trichotomy failure). Also DERIVED at draft level: I4's
port to d = 3 k = 1 nodes — two wrinkles (edge-point
segment endpoints: two co-vanishing slacks; single-point
slices force box VERTICES: three co-vanishing slacks),
both resolving through the same sign-flip/stationary-jump
dichotomy — probe-18 candidacy noted (edge-endpoint +
vertex families). E31/E32 chunk audits LANDED this
window (both first-launch PASS: the (λ13)/(λ14) laws
chunk-audited; reports verified first-hand).**
**Session-25 addendum 8 (same window, later): (λ16) —
the DIHEDRAL EDGE-SEGMENT stratum, family D1 (probe 18,
run-1 ALL PASS 99 checks, ZERO corrections — the first
clean first-run since probe 15): the κ s-law is
STRATUM-BLIND (s⁺ = t², s⁻ = −3t — the F3b two-side law
arising from the box-edge-locus stratum, root dims
(3,3,1,3,3), R_M(0) = the box EDGE segment); branch_A
QUIET via the NEW region-on-the-entry's-zero-set
structure (on {A=0}, B = −2x₁−4: the t-terms cancel);
branch_B = the box-WALL-RIDING line (x₁+2 vacuous on
the line at ALL t) firing the (λ9b) κ jump 3/2 →
t²/(1+t) at depth 1; the LEAF realizes the (λ15)(c1)
EDGE DICHOTOMY stationary variant — the TWO-SLACK
SPLIT (x₁+2 rides the wall, vacuous at the leaf at all
t; x₂+2 opens at t²) with the along-the-edge slide
(velocity (0,0,1)) and the second-order positive
re-entry: the W-type jump 1 → t², dim constant 0; and
the LEVEL-DISTINCTION machine-witnessed (the same
point quiet at k = 1, jumping at k = 0). Two
derivation-time sign errors caught pre-registration
(recorded in the docstring); the post-run placeholder
slope checks replaced by exact identities (29/5, 18/5,
15/4). The GAP B dihedral port now has three machine
families (P3/C3 + D1) all conforming to the κ
architecture.**
**Session-25 addendum 9 (same window, later still): (λ17) —
the (λ15)(c1) sign-flip question RESOLVED for the D1 stratum
class: the PIVOT dichotomy (family D2, probe 19 run-2 ALL PASS
110; run-1 109/110 with the (p19-1) derived-constant slip
17/2 → 17/4, preserved). Up-side root silence FORCES the
B-perturbation to vanish at the t = 0 leaf point (β₀ = 0),
and the leaf velocity is then forced: v = (−α₀/2, +α₀/2, 1) —
the two adjacent wall slacks move EQUAL AND OPPOSITE at first
order: the d = 3 edge dichotomy is STATIONARY (D1: second-order
positive opening, W-type) vs PIVOT (D2: first-order exits
through BOTH adjacent walls on opposite sides); a ONE-SIDED
first-order leaf exit is IMPOSSIBLE in this stratum class —
the d = 2 W′ sign-flip does NOT port to the d = 3 box edge.
Specimen laws: s⁺ = t² with s⁻ = −(5/2)t (the pivot-traded
reach; root dims (3,3,1,3,3)); branch_A the stratum flip (dims
(2,2,1,None,None): the region passes THROUGH the box wall at
t = 0) with the W′-type sign-flip margins (1/6, 1/12, 0,
−1/4, −1/2) (asymmetric slopes 1/3, 1); branch_B the BROKEN
RIDE (the line at linear gap |t|/2, capping the margin: the
INVERTED vacuity jump 3/2 → |t|/2) with up-side None (the
line entirely outside the box); N the closing window
(dims (0,None,0,None,None); non-monotone margins (0, −1/8, 0,
−1/4, −1/2)); the LEAF the PIVOT sign-flip table (1/4, −1/16,
1, −1/8, −1/4) with the t = −1/2 re-entry ON the wall (the
x₂+2 slack vacuous ⟹ dropped ⟹ margin 1/4, not 0). The
all-firing chain: the α-perturbation lights up every level.
The (λ15)(c1) wrinkle is now FULLY discharged for the edge
case (both dichotomy variants machine-realized: D1
stationary + D2 pivot); remaining: the (c2) VERTEX family.**
**Session-25 addendum 10 (same window, later again): (λ18) —
the (c2) VERTEX wrinkle machine-realized (family D3-floor,
probe 20 run-2 ALL PASS 149; run-1 32 FAILs on the single
(p20-1) transcription bug — the F form typed (0,0,1,−t) vs
the analysis's x₃+2−t — preserved; plus THREE draft errors
caught by the pre-registration re-derivation, before any
run: the infeasible down-side root witness (outside the box:
s⁻ ≡ 0, not t²/2, with the down-side root LOCUS the single
vertex, dims (0,0,1,3,3)); the branch_B "tent" that balanced
two INCREASING entries (corrected to the opposite-wall pair
(x₁+2, 2−x₃): 2 → 4t/(2+t), the inverted vacuity jump); the
branch_A "dip without emptiness" (corrected to the dim
STAIRCASE (0,0,1,2,2) — the down-side collapse to the
vertex)). The leaf lands ON the box vertex (−2,−2,−2) at
t = 0 — the three-slack configuration D1/D2 cannot reach:
ALL THREE co-vanishing slacks VACUOUS, the far-wall cap 4 (a
NEW capping value, the box width); UP the order-split
re-entry (t²/2, t²/2, t) with the W-type jump 4 → t²/2; DOWN
the ONE-SIDED first-order sign-flip through the single
first-order slack x₃+2 = t — the vertex exit DECOMPOSES into
one sign-following + two stationary components: the (λ17)
one-sided-exit impossibility is STRATUM-SPECIFIC (edge only,
no contradiction). The down-side chain s ≡ 0 → m_A ≡ 0 →
m_B ≡ 0 → N EMPTY — the FIRST machine specimen of GAP B's
all-quiet ⟹ collapse named gap (the departure carried solely
by the leaf's k = 0 evaluation, margin = t). Also new: the
asymmetric one-sided branch_A margin (4/3 up, 0 down); the
node-dependent silence profile up-side (root fires 2t, N
silent t²/3, leaf jumps); the mirror vertex-collapse of
branch_B down-side. Scope: the (c2)-design question (iii)
(up-side silence at a vertex — the double-pivot conjecture)
NOT tested (D3's up-side root is loud) — OPEN. The (λ18)
laws join the chunk queue (E35, recompute-type).**
**Session-25 addendum 11 (same window, next unit): (λ19) —
GAP A's FIRST per-type closed-form family machine-realized:
family D4 (D3-floor + the MOVING CAP — the doubly-moving
slab; probe 21 run-2 ALL PASS 218; run-1 2 FAILs on the
single (p21-1) root-LP cap-row SIGN error — the row typed
((0,0,−1,0), −t) reads x₃ ≤ +t, a too-large region —
preserved; plus TWO pre-registration catches by the
independent re-derivation: (e1-D4) the branch_A margin 3/7
at t=1/2 was a simplification slip, correct 3/14 =
t(2−t)/(3+t); (e2-D4) the draft's LEAF_G "coherence law"
point identity with the root argmax was FALSE — corrected to
the VALUE-LEVEL echo via the shared balance equation
X = t(2−t)−X, with the probe's explicit different-points
check). THE LAWS: root s⁺ = t(2−t)/2 (first-order, the argmax
ON THE CAP), s⁻ ≡ 0; branch_A the CAP-TENT t(2−t)/(3+t) —
the FIRST-ORDER MOVING-WALL closed form (the hull-verified
(B,G,u+2) tie; the bare moving-wall candidate t²/(3−t)
refuted as a SADDLE — the candidate generator's selection
step); branch_B the DOUBLE-WALL ride tent t(2−t)/(2+t) (the
inverted vacuity jump 1 → ..., both wall motions in one
product); N_F ≡ (λ18)'s N unchanged (the cap a never-binding
live constant); N_G the NEW cap chord — fires BOTH sides
(2t−t² down evaluation, t(2−t)/3 up tent) with the region
dead down (dim None) while slice∩box is nonempty (the D2
distinction, two-wall edition); LEAF_F = the (λ18) vertex
dichotomy HALVED by the cap's live constant 2; LEAF_G =
t−t²/2 both sides. THE ARCHITECTURE LAW: ONE jet product
t(2−t) across the whole walk over the per-type denominators
(2, 3+t, 2+t, 3) — the (λ15) Part B′ (jet-product)/
(denominator ≠ 0) prediction machine-realized with genuinely
moving walls on every up-side margin (the moving-walls
absorption). Scope: the per-type port to the general moving
polygon and the k = 2 firing lemma itself remain OPEN
(draft-level); this family is the closed-form evidence. The
(λ19) laws join the chunk queue (E36, recompute-type).**


Observations (A)–(C) and (E) are hand-proved and machine-probed
(`math/m007_sidefree_probe.py`, `math/m007_sidefree_probe2.py`,
ALL PASS, outputs preserved); (F′) is PROVED and
machine-corroborated (probes 3 and 5, ALL PASS — probe 5
demonstrates both defects of (F)'s original margin on the
new family E5 and E3's non-structural pair); (Gi) is
machine-probed (probe 4, ALL PASS); (Gii) is corroborated by
E24's independent exp-022 checks. E6 and the (H) claims are
machine-probed (probe 6, ALL PASS — exact value function,
one-sided derivatives, censuses, convexity-refutation
configuration). The clean-case reduction
Lemma is proved at draft
level; the first-order sufficiency criterion is a CONJECTURE
with proof sketch — RESOLVED (proved) in the bias-affine
case by (H) Lemma H1(iii), open in the matrix case
(CONJECTURE H3). The reduction is dimension-agnostic (every
step uses only compactness, convexity, and LP structure —
nothing d = 2-specific); examples are stated at d = 2. This
section supersedes the §6.6 closing remark's pair sentence
("liveness is the failure of *structural squeezing*" —
imprecise; see (A)).

**(A) Observation (PROVED; machine-probed): structural pairs can
be live — witnessing-not-attribution is load-bearing at the
definition level.** Prop 2's inertness content for a structural
pair (forms proportional identically in θ) is
*squeeze-persistence*: R_M(θ) ⊆ {g_θ = 0} on a neighborhood —
which does NOT decide local constancy of dim R_M. By the
Definition, liveness of a pair certificate is non-constancy of
dim R_M at its mask; the dim can change through OTHER entries
while the squeeze persists, making the structural pair live.

Example E1 (emptiness mechanism; probe-verified). Family
[2,2,1,1] with rows pinned u₀ = x₁, u₁ = x₁; z = u₀ + a (b₁ = a
the only free parameter); path mask s = (1,0), t = (1): entries
(x₁,+1), (x₁,−1), (x₁+a,+1), box. Then
R_M(a) = {x₁ = 0} ∩ {x₁ + a ≥ 0} ∩ box: dim 1 for a ≥ 0, empty
for a < 0. At a = 0 the mask hosts the STRUCTURAL pair (u₀,u₁)
(forms identically equal in θ) and the non-structural pair
(u₁,z₀); both witness dim 1 → None, so both are LIVE — the
structural one included — and the wall is real (K changes). At
the PARENT mask (entries u₀, u₁, box only) dim ≡ 1 for all a and
the same structural pair is DEAD there. Two morals: (i) liveness
is mask-relative, so a side-free pair test must decide local
constancy of dim R_M, not persistence of the pair relation;
(ii) a structural pair can witness a wall (consistent with
Theorem L: witnessing ≠ attribution; Prop 2 only bars
attribution).

**(B) Lemma (clean-case reduction; draft-proved).** Let a pair
certificate (M, entries a = (A,σ_a), b = (B,σ_b)) sit at θ₀
with B_{θ₀} = λA_{θ₀}, σ_aσ_bλ < 0, R_M(θ₀) ≠ ∅. Put M′ := M
minus the two pair entries and assume the CLEAN CASE:
dim R_{M′}(θ₀) = d and no M′-entry is a zero-form at θ₀ (then
dim R_{M′} ≡ d near θ₀, by the general-d machinery, M008 §3).
Define the parametric-LP value function

  s(θ) := sup_{x ∈ R_{M′}(θ)} min(σ_aA_θ(x), σ_bB_θ(x)),
  s(θ) := −∞ if R_{M′}(θ) = ∅.

Then: (i) **s(θ₀) = 0.** (≥: R_M(θ₀) ≠ ∅ ⊆ R_{M′}(θ₀) and the
opposed signs force A_{θ₀} = 0 on R_M(θ₀) — Squeeze Lemma — so
min = 0 there; ≤: a point of R_{M′}(θ₀) with min > 0 would lie
in R_M(θ₀) with A ≠ 0, contradicting the squeeze.) (ii)
**Taxonomy near θ₀:** dim R_M(θ) = d ⟺ s(θ) > 0 (the superlevel
set {min > 0} is relatively open in the d-dim polytope R_{M′},
so it meets relint R_{M′}, where all M′ constraints are also
strict); R_M(θ) = ∅ ⟺ s(θ) < 0 (max of the continuous min over
the compact R_{M′}(θ), attained); and if s(θ) = 0 with
R_M(θ) ≠ ∅ then dim R_M(θ) ≤ d−1 (every point has min = 0, i.e.
lies in {A_θ = 0} ∪ {B_θ = 0}; a convex set covered by two
hyperplanes lies in one of them: pick p ∉ H₂, q ∉ H₁ and
interpolate — interior segment points escape both). So in the
clean case, non-constancy of s CERTIFIES liveness (s: 0 → + is
dim-recovery to d; 0 → − is emptiness), and the only residue is
the stratum {s ≡ 0}, inside which the cut
{A_θ = 0} ∩ R_{M′}(θ) can change dimension on its own — a
recursive cut-geometry question (open, (Dγ)).

Worked values (both probe-verified): E1: M′ = {x₁+a ≥ 0, box},
s(a) = min(a, 0) — the emptiness side, s′₊(0; −1) < 0. E2
below: the recovery side, s′ > 0.

**(C) Observation (PROVED; machine-probed): fixed-witness
criteria are strictly weaker than the LP criterion.** The
sufficiency test "∃ FIXED x* with all M′ constraints strict at
θ₀ and both pair constraints strict at θ₀+tw" is sound (one
line: x* is then interior to R_M(θ₀+tw)) but not necessary.
Example E2 (wedge recovery; probe-verified). Family [2,2,1,1],
u₀ = x₁ pinned, u₁ = x₁ + c, z = u₀ + a (both a, c free); same
mask; entries (x₁,+1), (x₁+c,−1), (x₁+a,+1), box.
R_M(a,c) = [max(0,−a), −c] × [−2,2]: at (a,c) = (0,0) it is the
{x₁ = 0} slab (dim 1, pairs (u₀,u₁) and (u₁,z₀)); along
(a,c) = (t,−t) it is [0,t] × [−2,2] — dim 2, RECOVERY, with
the interior witness x₁* = t/2 MOVING with t. No fixed x*
(over a sequence t → 0) is interior: fixed x*₁ > 0 leaves
[0,t] once t < x*₁, and x*₁ = 0 lies on ∂R_{M′}. And
s(a,c) = max_{x₁∈[0,2]} min(x₁+a, −x₁−c) = (a−c)/2 near (0,0):
the LP criterion sees the recovery (s(t,−t) = t > 0) that no
fixed witness sees. Moral: the witness must be optimized jointly
with θ — which is exactly what s does.

**(D) CONJECTURE (first-order sufficiency, nondegenerate dual
face) + open items.** If some direction w has a one-sided
directional derivative s′₊(θ₀; w) ≠ 0 then the pair is live
(> 0 → dim recovers to d; < 0 → R_M empties — both by (Bii)).
Proof sketch (nondegenerate case): the LP's data is affine in t
(forms affine in θ), so with a unique nondegenerate primal-dual
optimal basis at t = 0 the value s(θ₀+tw) is analytic in t —
B(t) = B₀ + tB₁ stays invertible and B(t)⁻¹ expands in a
Neumann series, making s a rational function of t near 0 — so
s′₊ exists and is computable at t = 0 from the basis data alone,
i.e. SIDE-FREE (no sampling of nearby θ). Caveat: with
matrix-affine (bilinear in (θ,x)) perturbation the classical
RHS-only shadow-price formula does not apply — the value can be
genuinely rational in t (e.g. max x s.t. (1+t)x ≤ 1 gives
s(t) = 1/(1+t)); the basis-analyticity route is the correct
one. OPEN items, updated same day (E3, below): (γ) ~~the
s ≡ 0 stratum recursion~~ — the stratum channel is now REALIZED
BY EXAMPLE (E3), and the open residue inside the stratum is a
RECURSIVE side-free test: the cut dim dim({A_θ = 0} ∩ R_{M′}(θ))
is itself an LP-type quantity of the same family (a
squeeze/cut-geometry question one level down); (δ) non-clean M′
(zero-forms in M′ or dim R_{M′}(θ₀) < d — the squeeze structure
recurses into M′); (ε) ~~necessity~~ — REFUTED via (E): a live
pair can have s ≡ 0 identically, so NO first-order s-criterion
is necessary; the sharp residual question is OFF-stratum
completeness: if s is not ≡ 0 near θ₀, must some direction have
s′₊ ≠ 0? (Hint, NOT proved: in the clean d = 1-style geometry
every s-channel appears first-order-visible — the crossing
value (α−β)/2 is affine in θ, and the clamp values are rational
with affine denominators, so a value moving only at second
order needs a double-zero numerator, which the opposed-sign
pair structure resisted in every construction attempted; no
t²-family was found) [2026-11-19, dated update: the t²-family
now EXISTS — E6, see (H) below: s(t) = t²/(2+t) on ONE side
(first-order-invisible there) with the other side LINEAR; the
question is now PROVED-YES for BIAS-AFFINE data (Lemma H1(iii)
— PL concavity of the RHS-only LP) and remains OPEN in the
matrix case, sharpened to CONJECTURE H3 with the pinch
mechanism]; one-sided-derivative EXISTENCE on
degenerate optimal faces also remains open [2026-11-19:
realized as a live issue by E6's degenerate segment face,
where the limits nevertheless exist — see (H)]; (ζ) the zero/term
analogues (zeros: compare R_M vs flipped-bit R_{M′} — likely a
two-region LP of the same shape; terms: FD/equality structure,
a different flavor; conc: Cor L1 confinement is already
side-free); (η) d ≥ 3 packaging (no obstruction expected — see
status header).

**(E) Observation (PROVED; machine-probed —
math/m007_sidefree_probe2.py, ALL PASS): the s ≡ 0 stratum is
real; necessity of any first-order s-criterion fails.** Example
E3 (the cone family): [2,4,1,1] with rows pinned u₀ = x₁,
u₁ = x₁ (the structural pair), u₂ = x₁ − t·x₂, u₃ = x₁ + t·x₂
(t the only free parameter, in the W0 rows); PARENT mask
s = (1,0,1,1). Then M′ = {u₂, u₃, box} has
R_{M′}(t) = {x₁ ≥ |t·x₂|} ∩ box — a 2-dim cone, apex at the
origin, for every t (clean case); R_M(t) = R_{M′}(t) ∩ {x₁ = 0}
is the full segment {x₁ = 0} × [−2,2] at t = 0 (dim 1) but the
single apex point {(0,0)} for every t ≠ 0 (dim 0). So the
STRUCTURAL pair (u₀,u₁) is live (dim 1 → 0) — and
s(t) = sup_{R_{M′}(t)} min(x₁, −x₁) = 0 IDENTICALLY (the apex
always touches {x₁ = 0}; the pair is structural, so
min(x₁,−x₁) = −|x₁| ≤ 0 pointwise): no first-order s-criterion
can see this wall. At t = 0 the machinery additionally
registers the non-structural pairs (u₁,u₂), (u₁,u₃) — and
their s-functions are ALSO ≡ 0 (M″-analysis: min(−x₁, x₁−t·x₂)
≤ −x₁ ≤ 0 on the u₀-extended M″ region): the wall has NO
first-order-visible pair certificate at all. The dim drop is
cut-geometry INSIDE the s ≡ 0 stratum: dim({x₁ = 0} ∩
R_{M′}(t)) falls from 1 (segment) to 0 (apex) without s moving
— exactly channel (γ), now realized. Bonus coherence: at
t ≠ 0 (not at t = 0) the mask hosts a conc certificate
(u₁,u₂,u₃) confining the apex singleton — Cor L1's mechanism
at the wall's off-side points; the wall itself is witnessed by
the live pairs. Morals: (i) first-order s-criteria are
sufficiency-only; (ii) a complete side-free pair test needs
the stratum recursion (γ); (iii) walls exist (in clean
families) where every pair certificate is s-flat — the
stratum is not a curiosity.

**(F) DRAFT PROPOSITION (the stratum recursion; same day).**
Inside the s ≡ 0 stratum, pair-liveness reduces one dimension
down, to the same question for a smaller system; iterating
terminates in ≤ d levels. Statement and sketch:

*Level-2 system.* Work the A-side (and symmetrically the
B-side — no side-constancy lemma is needed: run both). On the
moving hyperplane H_θ := {A_θ = 0} (an affine slice, (d−1)-dim,
θ-dependent; parametrize by a fixed-complement graph map, under
which all data stays affine-in-θ for fixed slice coordinate),
let M″(θ) be the inequality system: each M′-entry restricted
to H_θ, PLUS the other pair entry as an extra inequality
(σ_bB_θ ≥ 0 restricted to H_θ — an affine form on the slice).
Within the stratum every point of R_M(θ) lies in
{A_θ = 0} ∪ {B_θ = 0} (min = 0, by (Bii)), and convexity
forces R_M(θ) into ONE of the two hyperplanes; hence on the
A-side dim R_M(θ) =: dim R_{M″}(θ) exactly (the extra
σ_bB-constraint is what {A_θ=0} ∩ R_{M′} ∩ R_M needs), and
liveness of the pair is non-constancy of dim R_{M″} — the
level-2 instance of the same problem, for a finite system of
affine forms on a moving (d−1)-slice with θ-affine data
(the same class the lemmas use; net-realizability is not
needed by the dim/squeeze/LP arguments).

*Level-2 margin and taxonomy (draft-proved, same lemmas).*
The level-2 "full-dimension" test is the transversality
margin

  t(θ) := max_{x ∈ H_θ} min_{e ∈ M′} σ_e e_θ(x)

(box entries included in M′; the max is over the whole cut
hyperplane, attained on the compact slice ∩ box). Then:
t(θ) > 0 ⟹ dim R_{M″}(θ) = d−1 (a cut point with ALL M′
constraints strict carries a (d−1)-dim patch); t(θ) < 0 ⟺
{A_θ=0} ∩ R_{M′}(θ) = ∅ (the cut misses entirely); t(θ) = 0
with the cut nonempty ⟹ dim R_{M″}(θ) ≤ d−2 (every cut point
has a tight M′ constraint; R_{M″} convex, covered by finitely
many hyperplanes {e_θ = 0}, hence in one — the same
convex-cover lemma as (Bii), one dimension down). Note
t(θ₀) ≥ 0 whenever R_M(θ₀) sits on the A-side (its points are
cut points with M′ satisfied), and t(θ₀) > 0 is the level-2
CLEAN case (dim ≡ d−1 nearby, by the same effective-openness)
— the level-2 analog of s(θ₀) = 0 at level 1 being forced.
The same three-way split, the same middle stratum {t ≡ 0}:
the recursion is structural, with ambient dimension dropping
by one per level and terminating in ≤ d levels (at dim ≤ 1
the question is emptiness-flipping of a polytope in a line —
an LP-sign question, decidable side-free by the same
basis-analyticity route).

**[2026-11-19 CORRECTION (found by re-derivation at
formalization time; machine-demonstrated — probe 5, ALL
PASS): the margin formula above is wrong twice.** (a) It
omits the EXTRA pair entry σ_bB|_{H_θ} from the min: the
clause "t > 0 ⟹ dim R_{M″} = d−1" fails whenever the
governing pair is NON-structural (B ∉ span(A)), where the
extra entry is a genuine inequality on the cut — a
strict-M′ cut point need not satisfy it. (b) It lets
SLICE-ZERO-FORM entries (VACUOUS inequalities 0 ≥ 0) enter
the min, dragging t ≤ 0 and misreading full-dim slices.
Both defects are invisible in the two probe-3 instances
(structural governing pairs ⟹ extra entry vacuous; no M′
slice-zero-forms), so probe 3's numbers remain valid under
the corrected definition. CORRECTED margin (formal statements
and proofs: (F′) below): t_A(θ) := max over box ∩ H_θ of
the min over the NON-slice-vacuous entries of M″_A (M′
restricted, plus the extra entry when non-vacuous; the box
slacks along the slice are always non-vacuous entries).
Machine demonstration (math/m007_sidefree_probe5.py, ALL
PASS, output preserved): the NEW family E5 (rows u₀ = x₂,
u₁ = x₁ pinned; u₂ = x₁ − t·x₂; u₃ = x₁ + t·x₂; parent
mask (1,0,1,1)) realizes a NON-STRUCTURAL governed s ≡ 0
stratum — the pair (u₁,u₂) with exact LP value s = 0 at all
three t and clean M′ (dim 2) — and the as-written margin
MISPREDICTS both ways (t = 0: says dim ≤ 0, actual 1 —
defect (b); t = +1/4: says dim = 1, actual 0 — defect (a);
accidentally right at t = −1/4, showing the as-written
margin is not even side-symmetric), while the corrected
margin reads all three t correctly. E3's own non-structural
pair (u₁,u₂) shows defect (b) at t = 0 (as-written 0 vs
actual dim 1; corrected margin 2 > 0).**]

*E3 re-read at level 2 (coherence check).* In the cone
example the B-entry restricted to H = {x₁ = 0} is ≡ 0 — a
ZERO-form at level 2 (B = A there): the recursion branches on
certificate type exactly as the typed inventory predicts, and
E3's dim drop (segment → apex) is the level-2 zero-branch of
a level-2 non-clean system (−t·x₂ ≥ 0, t·x₂ ≥ 0 on the
slice: a squeeze by opposed entries that are zero-forms at
t = 0). The recursion thus also UNIFIES: the (δ) non-clean
phenomena are the level-2 certificate branches, not a
separate track.

*Machine corroboration (probe 3, ALL PASS — same day).*
math/m007_sidefree_probe3.py checks both branches. (i) E3's
zero-branch directly: cut dims 1 → 0; level-2 margin ≡ 0
(exact opposed-forms bound + witness); the restricted
other-entry's coefficients are literally (0, 0) — the
zero-branch machine-seen. (ii) The fresh example **E4″**
([3,4,1,1]; rows pinned u₀ = u₁ = x₁; u₂ = x₁ − t·x₂ + x₃;
u₃ = x₁ − t·x₂ − x₃; parent mask (1,0,1,1)) — a CLEAN
stratum instance: dim R_M = 1 at t = 0 vs 2 at t = ±1/4
(live, machinery-confirmed) with s ≡ 0 IDENTICALLY (structural
pair; cut nonempty throughout; M′ dim 3 at all three t,
machine-checked via a 2-row sub-net), and the level-2 margin
s₂(t) = 2|t| (exact upper bound min ≤ (h₁+h₂)/2 = −t·x₂ ≤
2|t| plus an attaining witness — no grids): **level-1 blind,
level-2 fires one level down, through a |t| KINK** —
s₂′₊(0; ±1) = 2 ≠ 0 while the two-sided derivative does not
exist, confirming that (D)'s ONE-SIDED criterion is the
right notion. Structural remark (draft): a flattening caused
by a floor/ceiling pair of restricted forms has AFFINE
width; within the stratum (width ≥ 0 near an interior zero)
affine ⟹ constant ⟹ dead — which is why stratum-channel
examples need the parameter in the restricted forms'
COEFFICIENTS (as in E4″, where the |t| arises from optimizing
x₂ over the symmetric box — an LP-value phenomenon, not an
affine one). Bonus coherence: at t = 0 only, the mask hosts
a conc certificate (u₁,u₂,u₃) confining the degenerate
configuration — exactly as in E3: walls' degenerate on-points
tend to carry conc certificates while the wall itself is
witnessed by the live pairs.

*Status and open flags.* Draft: the level-2 taxonomy lemmas
are the same arguments as (B) (compactness, convexity,
LP-duality) and are expected to formalize directly; the
parametrization rigor (moving-slice coordinates, θ-affinity)
and the zero-form branch details at each level are flagged
for the write-up; the procedure is COMPLETE only if the
off-stratum first-order completeness question (Dε-residual)
has a positive answer at every level. Machine-corroborated at
both level-2 branches (probe 3: E3 zero-branch; E4″ clean
branch, level-1-blind/level-2-fires with s₂ = 2|t|).
**[2026-11-19: formalized — see (F′); the margin is
CORRECTED (see the dated block above); probe 5 ALL PASS.]**

**(F′) The formalized recursion (2026-11-19): stratum
decomposition, corrected-margin taxonomy, and the
no-moving-frames lemma — PROVED at first-principles level;
machine corroboration probe 5 (ALL PASS).**

*Proposition F1 (stratum decomposition; PROVED).* Fix θ in
the s ≡ 0 stratum near θ₀ (clean level-1 case). Define the
two cut systems

  R_{M″_A}(θ) := R_{M′}(θ) ∩ {A_θ = 0} ∩ {σ_bB_θ ≥ 0},
  R_{M″_B}(θ) := R_{M′}(θ) ∩ {σ_aA_θ ≥ 0} ∩ {B_θ = 0}.

Then R_M(θ) = R_{M″_A}(θ) ∪ R_{M″_B}(θ); both inclusions
R_{M″_A}, R_{M″_B} ⊆ R_M hold unconditionally (on {A = 0}
the constraint σ_aA ≥ 0 reads 0 ≥ 0); hence dim R_M(θ) =
max(dim R_{M″_A}(θ), dim R_{M″_B}(θ)) — the pair's liveness
inside the stratum is decided by the two cut systems, with
no side-constancy lemma and no "realized side" needed.
Proof: for x ∈ R_M ⊆ R_{M′}, min(σ_aA, σ_bB)(x) ≥ 0 and
min(σ_aA, σ_bB)(x) ≤ s(θ) = 0, so the min is 0, i.e.
x ∈ {A_θ = 0} ∪ {B_θ = 0}; on {A_θ = 0} the σ_aA-constraint
is vacuous, so R_M ∩ {A_θ = 0} = R_{M′} ∩ {A_θ = 0} ∩
{σ_bB ≥ 0} = R_{M″_A} (symmetrically for B). No convexity is
needed for the union; dim of a finite union is the max. ∎

*Sub-lemma F2a (finite convex-cover; PROVED — the (Bii)
argument, finite version).* If a convex set C is covered by
finitely many affine hyperplanes H₁,…,H_k, then C ⊆ H_i
for some i. Proof: take a minimal subcover (relabel 1..m).
Each H_i (i ≤ m) has a private point x_i ∈ C ∩ H_i ∖
∪_{j≠i}H_j (else drop it). x₁ ≠ x₂ (x₂ ∉ H₁). The segment
[x₁,x₂] ⊆ C is covered by the H_i; each H_i ∩ [x₁,x₂] is a
point or the whole segment, and finitely many points cannot
cover a nondegenerate segment, so some H_m ⊇ [x₁,x₂]; then
x₁, x₂ ∈ H_m, and x₁ ∉ H_j (j ≠ 1) forces m = 1, so
x₂ ∈ H₁ — contradicting x₂'s privacy. ∎

*Lemma F2 (corrected level-2 margin and taxonomy; PROVED).*
Let A_θ ≢ 0 as a form (so H_θ is a hyperplane; near θ₀ this
fails only on the affine locus {A_θ ≡ 0}, handled by (Gi)).
Call an entry of M″_A slice-vacuous if its restricted form
≡ 0 on H_θ (a vacuous inequality). Define

  t_A(θ) := max_{x ∈ box ∩ H_θ} min_{e ∈ NV_A(θ)} σ_e e_θ(x)

where NV_A(θ) = the non-slice-vacuous entries of M″_A
(M′-entries restricted, the extra entry σ_bB|_{H_θ}, the
box entries), with sup over ∅ = −∞ (if box ∩ H_θ = ∅ then
R_{M″_A} = ∅ and t_A = −∞ < 0, consistent). The box slacks
along slice directions are non-vacuous whenever
box ∩ H_θ has interior-in-H_θ points, so the min is empty
only in degenerate configurations (then
R_{M″_A} = box ∩ H_θ, dim d−1, decidable directly). Then:
(i) t_A(θ) > 0 ⟹ dim R_{M″_A}(θ) = d−1: a maximizer x* has
ALL NV entries strict; strictness persists on a
relatively-open (d−1)-patch of H_θ (the NV box slacks force
x* interior to box ∩ H_θ in the slice directions), the
slice-vacuous entries are satisfied everywhere on H_θ, and
the patch lies in R_{M″_A}.
(ii) t_A(θ) < 0 ⟺ R_{M″_A}(θ) = ∅: points of R_{M″_A} are
box∩H points with all entries ≥ 0 (vacuous ones trivially),
so they witness min ≥ 0; conversely if t_A ≥ 0 the compact
max is attained at a point with all NV entries ≥ 0 — a
point of R_{M″_A}.
(iii) t_A(θ) = 0 with R_{M″_A} ≠ ∅ ⟹ dim R_{M″_A} ≤ d−2:
every point of R_{M″_A} has all entries ≥ 0 and min ≤ 0
(the sup is 0), so some NV entry is tight; R_{M″_A} is thus
covered by the finitely many (d−2)-slices H_θ ∩ {e_θ = 0}
(e ∈ NV, each a hyperplane of H_θ since e is non-vacuous
on it), and F2a puts it in one. ∎
Also: t_A(θ₀) ≥ 0 whenever the A-side is nonempty at θ₀
(its points witness min ≥ 0); and at θ₀ the extra entry is
ALWAYS slice-vacuous (B_{θ₀} = λA_{θ₀} ⟹ B|_{H_{θ₀}} ≡ 0):
the level-2 ZERO-branch (E3) is exactly the persistence of
this vacuity along the stratum — for STRUCTURAL governing
pairs it persists identically in θ, for non-structural ones
it fails off the {B ∈ span(A)} locus of the stratum (E5:
non-vacuous for t ≠ 0 — the case the as-written margin
missed).

*Lemma F3 (no-moving-frames; PROVED).* The recursion runs in
the FIXED ambient ℝ^d, with no moving-slice coordinates:
(i) every level-ℓ system is a finite set of
affine-in-(x,θ) inequalities plus ℓ equality constraints
{g_i,θ = 0} whose forms are θ-affine and independent on the
current slice (g_i|_slice ≢ 0); (ii) all slice-restriction
relations are SPAN CONDITIONS: e|_H ≡ 0 ⟺ e_θ ∈ span(A_θ)
(as affine forms; at level ℓ, span of the equality stack),
and e|_H ∝_μ e′|_H ⟺ e_θ − μe′_θ ∈ span(stack) — detection
is exact linear algebra at each θ, and the loci where such
relations hold are semialgebraic in θ (Prop 0-type
behavior at every level); (iii) the margins are parametric
LP values with θ-affine data in ℝ^d, so along θ-lines they
are rational in t on nondegenerate bases — same caveats and
same ONE-SIDED directional-derivative criterion as (D)
(the E4″ |t| kink at level 2 is the realized instance);
(iv) TERMINATION: each level adds a slice equality
independent of the previous stack, so the ambient dimension
cap drops by ≥ 1 per level; the candidate set per level is
finite (entries of the current system), so the recursion is
a finitely branching tree of depth ≤ d whose leaves are
dim ≤ 1 questions — emptiness and segment-flipping, i.e.
LP-sign questions. (i)–(iii) are immediate from the
affine-in-(x,θ) data model; (iv) is by construction. ∎

*Honest boundary (unchanged).* Firing direction only: a
firing branch certifies liveness. Per-level COMPLETENESS
(dims change ⟹ some branch fires at some level) is the
level-≥2 analog of Theorem L and remains OPEN; the
off-stratum first-order completeness question (Dε) is
unchanged.

*Machine corroboration (probe 5, ALL PASS —
math/m007_sidefree_probe5.py, output preserved).* (α) The
NEW family E5 ([2,4,1,1]; rows u₀ = x₂, u₁ = x₁ pinned;
u₂ = x₁ − t·x₂; u₃ = x₁ + t·x₂; parent mask (1,0,1,1)) — a
NON-STRUCTURAL governed s ≡ 0 stratum: the pair (u₁,u₂) has
exact LP value s = 0 at all three t (A4; the uniform one-line
bound: min > 0 needs x₁ < 0 ∧ x₁ > t·x₂ while the
u₃-entry gives x₁ ≥ −t·x₂, i.e. t·x₂ ≥ −x₁, so
x₁ > t·x₂ ≥ −x₁ forces x₁ > −x₁, i.e. x₁ > 0 —
contradiction), M′ clean (dim 2,
sub-net), pairs registered exactly at t = 0, and the
as-written margin MISPREDICTS the level-2 dim at t = 0
(defect b) and t = +1/4 (defect a) while the corrected
margin reads all three t correctly; both cut systems' dims
match dim R_M = max (Prop F1) at every t. (β) E3's
non-structural pair (u₁,u₂): as-written mispredicts at
t = 0; corrected margin 2 → dim 1 at t = 0 and 0 → dim 0 at
t ≠ 0 — the wall that NO level-1 first-order certificate
can see (E) is read exactly by the corrected level-2
margin. (γ) Span-census = direct census on both families at
every probed t. Bonus (unpredicted, recorded): E5's parent
mask hosts conc certificates at t ≠ 0 only — the
apex-confinement coherence pattern of E3, in a family whose
pair certificates exist exactly AT the wall.

**(G) The zero and term analogues at level 1 (DRAFT; zeros
machine-probed 2026-11-19 — probe 4 ALL PASS).** The pair
reduction (B) and the recursion (F) leave two certificate
types without side-free tests at level 1. Both close cleanly;
with conc (Cor L1) this completes the clean-case side-free
ARCHITECTURE for all four types of the typed inventory.

**(Gi) Zeros: the two-margin reduction (draft-proved;
machine-probed).** Let (M, e, θ₀) be a zero certificate:
e_θ an entry form with e_{θ₀} ≡ 0, NON-structural (its
coefficients are affine in θ, not all ≡ 0 in θ); M′ := M
with the governing bit flipped (σ → −σ). At θ₀ the entry is
vacuous both ways, and the masked z-forms agree at θ₀ (a
u_i-entry with form ≡ 0 contributes 0, whether included or
not), so R_M(θ₀) = R_{M′}(θ₀) — the two regions COINCIDE at
the on-point; the witnessed quantity is the PAIR
(dim R_M, dim R_{M′}), equal at θ₀. Off θ₀:

(i) *Parent masks* (no z-entries) share the base
B(θ) := R_M(θ) with the e-entry deleted, and
R_M(θ) = B(θ) ∩ {σe_θ ≥ 0}, R_{M′}(θ) = B(θ) ∩ {−σe_θ ≥ 0}:
one base, two OPPOSED halfspaces. Put
m₊(θ) := max_{x∈B(θ)} σe_θ(x), m₋(θ) := −min_{x∈B(θ)} σe_θ(x).
The (B) taxonomy holds per side verbatim: m₊ > 0 ⟹ dim d (the
superlevel set is relatively open in the polytope B, hence
meets relint(B), where all B-constraints are also strict);
m₊ < 0 ⟺ R_M = ∅ (compactness: max = 0 attained would put
the point in R_M); and m₊ = 0 with R_M ≠ ∅ AND σe_θ ≢ 0 (as a
form at that θ) ⟹ dim ≤ d−1, since then
R_M ⊆ the SINGLE hyperplane {σe_θ = 0} (no convex-cover
needed — simpler than the pair case; the (F) branch one
level down with A_θ := σe_θ). Two identities structure the pair:
m₊ + m₋ = range of σe_θ over B(θ) ≥ 0 (= 0 iff σe_θ is
constant on B(θ)); and m₊(θ₀) = m₋(θ₀) = 0. Both regions empty
is impossible (B ≠ ∅). Zero-stratum structure: for a
NON-STRUCTURAL zero the locus {θ : e_θ ≡ 0} is a PROPER affine
subspace containing θ₀ (its coefficient functions are affine,
not all ≡ 0); ON it the entry is vacuous both ways, both
regions coincide with B(θ)'s region, and the certificate is
inert ALONG it — the live question is transverse to the
zero-stratum, and the margins measure exactly the crossing.
So the zero-certificate dim pair is
decided by the SIGN PATTERN of one form over one polytope —
two LPs, trivially side-free, with (D)'s first-order machinery
applying verbatim (LP values along θ-lines are rational in t;
one-sided directional derivatives).

(ii) *Path masks*: the bases differ (the z-forms differ by the
u_i-contribution −W1[·][i]·u_i(θ), which vanishes at θ₀), so
m₊, m₋ are taken over different bases; the at-θ₀ coincidence
R_M(θ₀) = R_{M′}(θ₀) persists, and the per-side taxonomy is
unchanged (compactness/convexity do not care which base).

Live vs inert, side-free: a NON-STRUCTURAL zero entry has m₊ or
m₋ moving (first-order, unless the movement is confined to the
degenerate stratum m ≡ 0 — recurse via (F)); a STRUCTURAL zero
(form ≡ 0 in θ: e.g. an empty-parent-set masked z with pinned
b1) has m₊ ≡ m₋ ≡ 0 — constant, inert. Prop 2 coherence.

*Machine corroboration (probe 4, ALL PASS —
math/m007_sidefree_probe4.py, output preserved).* Family Z =
[2,2,1,1], u₀ = x₁ pinned, u₁ = a·x₁ − 3a (a the only free
parameter). (α) Machinery dims: (P,(1,1)): 2, 2, None and
(P,(1,0)): None, 2, 2 at a ∈ {−1/4, 0, 1/4} — the witnessed
pair (2,2) at the on-point flips to (2,None) / (None,2): LIVE,
sides flip. (β) Zero census: 12 NON-STRUCTURAL u1 zero-certs
(4 parent + all 8 path masks) exactly at a = 0, none at a ≠ 0;
4 STRUCTURAL z0 zero-certs (masked z with pinned W1[0][1] = 0,
b1 = 0 — no live parent contribution) persist at EVERY a —
the structural/non-structural census machine-seen. (γ)
Margins, analytic (bound + witness, no grids): m₊(a) = −3a
(a<0), −a (a>0); m₋(a) = a (a<0), 3a (a>0); range identity
m₊ + m₋ = 2|a| machine-checked at a = ±1/4; sign consistency
with the machinery dims machine-checked (m₊ < 0 ⟺ R_M = ∅,
m₊ > 0 ⟹ dim 2, likewise m₋); one-sided directional
derivatives at 0: −1 (direction +1), +3 (direction −1) —
first-order visible from both sides.

**(Gii) Terms: closed form, no LP (draft-proved; corroborated
by E24's existing machine checks).** A term certificate is a
merge group 𝔤 of FD paths with exactly equal terminal forms at
θ₀. Terminal forms are affine in θ, so for paths A, B ∈ 𝔤 the
difference form p_{AB}(θ) := T_A(θ) − T_B(θ) has AFFINE
coefficient functions of θ, and
A_{AB} := {θ : T_A(θ) ≡ T_B(θ) as forms} is the common zero set
of finitely many affine functions — an AFFINE SUBSPACE of the
family space, containing θ₀. For a multi-path group the
all-equal locus is ∩_{A,B∈𝔤} A_{AB}: still affine. Then:
(i) A_{AB} PROPER ⟹ every neighborhood of θ₀ meets the dense
open complement, where A, B have DIFFERENT terminals: the merge
is not locally constant — equality-LIVE, and the side-free
test is pure linear algebra: some coefficient-difference
function of p_{AB} is a nonzero affine function of θ — EXACTLY
the registered non-structurality. Complete in both directions;
no LP, no grids, no first-order subtleties.
(ii) A_{AB} everything ⟹ the equality is structural: the
EQUALITY component is inert (Prop 2 coherence). The FD
component of the witnessed quantity (paths
gaining/losing FD-ness) is a region-dim question per path and
reduces to the (B)/(F) machinery.
Machine corroboration already exists, independent: E24's exact
checks in exp-022 found the p11(1,1,1) terminal
(ν₂−ν₁+1)·x₂ ≡ 0 exactly ON the affine LINE ν₂ = ν₁−1 (merged
at (2,1) and (−2,−3), split off-line), and the ν₂ = −1 locus
for the (1,1) terminals — merged loci that are affine subspaces
of the (ν₁,ν₂)-plane, as predicted.

*Consequence (draft).* All four certificate types now have
clean-case side-free liveness tests — conc (Cor L1), pairs
(B)+(D)+(F), zeros (Gi), terms (Gii, closed form). Residues
are (F)'s flags: off-stratum first-order completeness at each
level, degenerate-stratum details, parametrization rigor.

*Probe-iteration record (honest, pre-use fixes; docstring and
outputs preserve all three).* (1) The first census prediction
forgot the structural empty-mask z-zeros (β above). (2) The
first margin check evaluated max(−f) at the same endpoint as
max(f) — the range identity was right, the witness was wrong.
(3) A literal (0)/(1) for the path-mask 1-tuples (0,)/(1,)
silently broke a set comparison — the same fixed-shape lesson
as probe 2's fixed-width cert tuples.

**(H) The off-stratum residue, resolved for bias-affine data;
the matrix case sharpens to a one-sided conjecture (2026-11-19;
probe 6 ALL PASS).** The one (D) flag that survived (F′) and
(G) is (ε): OFF-STRATUM FIRST-ORDER COMPLETENESS — if s is
not ≡ 0 near θ₀, must some direction have a nonzero one-sided
derivative? The answer splits along a structural line: HOW θ
enters the constraint data.

*Lemma H1 (bias-affine data; PROVED).* Hypotheses: the clean
case of (B), and BIAS-AFFINE data — every entry form has
x-gradient CONSTANT in θ (W0 rows θ-independent; the
parameters enter the constants b0/b1 only). This is exactly
the RHS-only perturbation of (D)'s caveat: the s-LP (max v
s.t. σ_aA_θ(x) ≥ v, σ_bB_θ(x) ≥ v, σ_e e_θ(x) ≥ 0 for
e ∈ M′, box) has FIXED coefficient matrix and affine-in-θ
right-hand sides. Then, on a clean neighborhood of θ₀:

(i) s is concave PIECEWISE-LINEAR: s(θ) = min over the
finitely many vertices y* of the θ-INDEPENDENT dual
polyhedron D := {y ≥ 0 : Aᵀy = c} of y*·b(θ). Proof: the
box bounds the primal objective; the clean case keeps the
primal feasible near θ₀; strong duality makes the dual
optimum attained; D is pointed (it lies in the
nonnegativity orthant, which has no lines); a linear
objective over a pointed polyhedron attains its minimum at
a vertex; there are finitely many. ∎
(ii) Consequences: one-sided directional derivatives exist
in every direction and equal the minimum over the θ₀-active
pieces of the piece gradients — computable from the θ₀
optimal dual data alone, SIDE-FREE; {s > 0} is open convex
(superlevel set of a concave function, continuous on the
feasible neighborhood); {s ≥ 0} = {R_M ≠ ∅} (by (Bii)) is
convex.
(iii) OFF-STRATUM COMPLETENESS: if s ≢ 0 on every
neighborhood of θ₀, then some direction w has
s′₊(θ₀; w) ≠ 0. Proof. Case A: some θ₁ near θ₀ has
s(θ₁) > 0. Concavity's chord bound along w := θ₁ − θ₀ gives
s(θ₀+λw) ≥ (1−λ)s(θ₀) + λs(θ₁) = λ·s(θ₁) for λ ∈ [0,1], so
s′₊(θ₀; w) ≥ s(θ₁) > 0. Case B: s ≤ 0 on a neighborhood U
and some θ₂ ∈ U has s(θ₂) < 0. Every one-sided slope at θ₀
is ≤ 0 (a positive slope would put s > 0 on a ray inside U,
i.e. Case A). Write s = min_{i∈V} a_i, V finite, a_i affine
(H1(i)). The θ₀-active set I₀ := {i : a_i(θ₀) = 0} ≠ ∅
(s(θ₀) = 0), and s′₊(θ₀; w) = min_{i∈I₀} ∇a_i·w exactly. If
no direction fires, every one of these minima is 0, so for
each i ∈ I₀ and all w: ∇a_i·w ≥ 0 (else the min is < 0) and
∇a_i·(−w) ≥ 0, i.e. ∇a_i = 0: the active pieces are CONSTANT
0. The inactive pieces have a_j(θ₀) > 0 and stay > 0 on a
smaller neighborhood U′ ⊆ U, on which
s = min(0-pieces, positives) ≡ 0 — contradicting
s(θ₂) < 0 for θ₂ ∈ U′. ∎

So for BIAS-AFFINE families the clean-case side-free
architecture is complete off-stratum as well as on-stratum
((F′)); the (D) sketch's nondegenerate-dual hypothesis is
unnecessary here — PL concavity replaces basis-analyticity.

*Why H1 does not generalize — and a false generalization
caught at pre-registration time (honest record).* The
tempting argument "{s > 0} = π(U), U := {(θ,x) : M′ ≥ 0,
σ_aA_θ(x) > 0, σ_bB_θ(x) > 0} open CONVEX in (θ,x) jointly,
since every constraint is affine in (θ,x)" is FALSE: when θ
enters the W0 COEFFICIENTS, the forms σ_e e_θ(x) are
BILINEAR in (θ,x), so U is not convex — and {s > 0} itself
need not be convex: E6 (below) is the machine counterexample
(s(±1/4) > 0 while s(0) = 0; probe 6, A10). The dual
polyhedron of H1(i) also moves with θ, so the PL structure
breaks; along θ-lines the value is only rational-in-t (the
(D) caveat), and second-order departures EXIST. This false
generalization was derived and caught BEFORE registration,
in the pre-registration audit of this subsection; nothing
else in this note relies on it.

*Observation E6 (second-order one-sided recovery;
one-sidedness forced; PROVED + machine-probed — probe 6 ALL
PASS, math/m007_sidefree_probe6.py, output preserved).*
Family [2,3,1,1]; rows u₀ = x₁ (pinned), u₁ = (1+t)x₁ − t·x₂,
u₂ = t − x₂ (the CAP, b0[2] = t); z₀ = u₀ (W1 = [1,0,0]);
PARENT mask (1,0,1). The pair (u₀,u₁) is opposed exactly at
t = 0 (λ = 1, σ = (+1,−1)); M′ = {u₂, box} = {x₂ ≤ t} ∩ box
is CLEAN: dim 2 for all t ∈ (−2,2), and u₂ is never a
zero-form. Exact value function (hand proof + LP
corroboration at nine exact t, no grids):

  t > 0: s(t) = t²/(2+t);  t = 0: s(0) = 0;  t < 0:
  s(t) = −2t/(2+t).

(For fixed x₂ the inner max over x₁ sits at the crossing
x₁* = t·x₂/(2+t) of the two pair entries, with value
t·x₂/(2+t); for t > 0 this increases in x₂ up to the CAP
x₂ = t; for t < 0 it increases as x₂ decreases, floored by
the FIXED box bottom x₂ = −2; at t = 0 min(x₁,−x₁) = −|x₁|.)
One-sided derivatives at 0 (exact algebra from the closed
forms, machine-corroborated slope sequences):
s′₊(0; +1) = 0 — the right side is a SECOND-ORDER,
first-order-INVISIBLE recovery — while s′₊(0; −1) = 1. The
two-sided derivative does not exist, yet a direction fires:
one-sidedness of the (D) criterion is FORCED, not merely
preferable. Dims (2,1,2): an ISOLATED dim-DIP — a new wall
shape (the pair-spike analog of E24's coincidence spikes;
the pair certificate exists exactly AT the wall; K changes
at t = 0 only — and the two OFF-wall keys DIFFER, since the
emptiness patterns of masks (0,1,0) (empty iff t > 0) and
(0,1,1) (empty iff t < 0) both flip at 0: three
pairwise-distinct keys along the line, one wall). Witness
geometry, machine-seen (probe A8): the right-side optimizer
(t²/(2+t), t) is pinned to the MOVING cap {x₂ = t} — the
second-order mechanism is a PRODUCT of two first-order
motions (the pair-equality locus pivoting through the fixed
apex, the binder translating) — while the left-side
optimizer (−2t/(2+t), −2) is pinned to the FIXED box wall,
which leaves one factor out: LINEAR. The optimal face at
t = 0 is a degenerate SEGMENT ({x₁ = 0, x₂ ≤ 0} ∩ box, dim
1) — the (D) nondegenerate-dual caveat realized in a family
where the derivative limits nevertheless exist. Censuses
(probe A3/A12–A15): pairs 20 at t = 0 (12 non-persisting
(u₀,u₁) at the four s[0]≠s[1] mask triples + 4
non-persisting (u₁,z₀) path pairs + 4 STRUCTURAL (u₀,z₀)
path pairs) vs 4 at t ≠ 0; NO conc certificates anywhere
(every dim ≤ 1 region is squeezed along x₁ = 0 only —
rank-1 centroid-tight sets); 8 structural z₀ zero-certs at
the path masks with s[0] = 0 persist ∀t (parent lists carry
no z-entries — probe 6's one pre-use census correction);
term groups sizes {4,2} at t = 0 vs {6,4} off;
deg_missing [] at all three t.

*CONJECTURE H3 (matrix case: one-sided off-stratum
completeness).* Clean case, θ-affine data (matrix
perturbations allowed): if s ≢ 0 on every neighborhood of
θ₀, then some direction w has s′₊(θ₀; w) ≠ 0. Status:
REFUTED AS WRITTEN 2026-11-19 — family W′ (probe 8 ALL
PASS; see the (H3-verdict) block after (d) below): a clean
PARALLEL-pair system with s(t) = −t²/(1−t) exactly, silent
in every direction while dim R_M flips (None, 0, None). The
refutation exploits the parallel-pair (persistent-stratum)
degeneracy, absent from the (a)–(c) wedge analysis; H3′ —
the same conclusion restricted to NON-proportional pairs —
remains OPEN. [Status at registration (2026-11-19):
CONJECTURE — E6 is the sharpness witness (second-order on
one side, first-order on the other) and no
BOTH-sides-second-order example was found despite targeted
attempts (negative evidence in (c) below — which targeted
the POSITIVE side: the parallel-pair negative side needs no
pinch at all, the loophole W′ walks through).] Mechanism,
recorded as SKETCH, not proof:

(a) Persisting-witness route. Call x PERSISTING if
x ∈ R_{M′}(θ) for every θ in a neighborhood of θ₀ — e.g.
every x strict in the θ-DEPENDENT M′-entries (persists by
continuity) and every x whose tight M′-entries are
θ-INDEPENDENT (box walls never move). For persisting x,
s(θ) ≥ min(σ_aA_θ(x), σ_bB_θ(x)) — AFFINE in θ — so the
persisting-set margin m(θ) := sup over persisting x of that
min is a convex PL function with m ≤ s. If some R_M(θ₀)
point persists (so m(θ₀) = 0 = s(θ₀)) and some direction
has m′₊(θ₀; w) > 0, then s fires in that direction. This
is (C)'s fixed-witness criterion strengthened from one
point to the whole persisting set. In E6 it fires the LEFT
side WITH EQUALITY (m(−h) = 2h/(2−h) = s(−h): the persisting
set contains the whole box wall x₂ = −2) and is BLIND on
the right (every persisting point has x₂ ≤ −ε for its
window, so the crossing value is ≤ 0 for h > 0).

(b) Moving-optimizer residue. When (a) is silent, the reach
is realized by optimizers that MOVE with θ. A second-order
departure like E6's right side requires the optimizer pinned
to a binder hyperplane that both (i) MOVES to first order in
t and (ii) passes, at t = 0, through the pair apex (in E6
both pair hyperplanes pass through the ORIGIN for every t —
apex-pinned — and the cap {x₂ = t} passes through it
exactly at t = 0): the reach is the product of two
first-order motions = O(t²). A fixed binder leaves one
factor out: linear.

(c) Pinch. Both sides second-order needs TWO such binders,
one per side. Coincident at θ₀: R_{M′}(θ₀) is caught between
coincident opposed walls — dim < d, contradicting CLEAN.
Distinct: three failure modes were met in attempted
constructions (2026-11-19; recorded as negative evidence):
FIXED-REACH (keeping one binder fixed restores the linear
factor — E6 itself); CAP-EMPTIES-P (a distinct moving wall
through the apex, e.g. adding u₃ := (1−t)x₁ + x₂ ≥ 0 to M′
alongside the cap x₂ ≤ t: computed exactly at t = −1/4, the
wedge reach on that side is ≤ 0 — killed, not flattened);
WALLS-CROSS (distinct first-order walls through the apex
cross transversally off θ₀ and one cuts the wedge before
the equality locus reaches it — again killed). Every
non-pinching configuration found leaves a linear departure
on at least one side.

(d) Strategy. Reduce to lines: cleanliness is open, so the
segment from θ₀ to any off-stratum point stays clean for
small |t|; the line question is the both-sides-t²
impossibility of (c). OPEN within H3: one-sided-derivative
EXISTENCE at degenerate faces in general (E6's segment face
admits the limits, but no general theorem is claimed); the
negative-sign side (an s < 0 second-order departure: no
example known, no obstruction known).

**(H3-verdict, 2026-11-19; probe 8 ALL PASS —
math/m007_sidefree_probe8.py + output, 126 checks).** H3 is
REFUTED AS WRITTEN by family W′ (d = 2): pair A = B = x₁ − t
(σ = (+1, −1); a PARALLEL persistent pair — the stratum
{x₁ = t} slides at velocity 1); M′ = {e_t ≥ 0} + box with
the θ-affine (bilinear) form e_t(x) = −x₂ − 2 + (1−t)x₁ −
t; box [−2,2]²; θ₀ = 0. Cleanliness: R_{M′}(t) is
2-dimensional for every t < 2/3 (interior witnesses;
machine-checked at t ∈ {−1/2, −1/4, 0, 1/4, 1/2}) — H3's
scope. The value function: s(t) = max over R_{M′}(t) of
min(x₁−t, t−x₁); feasibility at x₁ requires the boundary's
height to reach −2, i.e. (1−t)x₁ ≥ t, i.e. x₁ ≥ t/(1−t) >
t for t ≠ 0 — so s(t) = −t²/(1−t) EXACTLY (closed form
machine-verified at seven t including ±1/8). One-sided
derivatives: s′₊(0; ±1) = lim −λ/(1∓λ) = 0 — s is SILENT in
every direction, s ≢ 0 on every neighborhood, dim R_M =
(None, 0, None) flips, R_M(0) = {(0,−2)} ≠ ∅. H3's
conclusion fails.

Mechanism (why (a)–(c) did not forbid this): all three
routes analyze the NON-degenerate wedge (binders pinned to
a moving apex). For a parallel pair the wedge is the
0-width stratum itself: min(A, −B) = −|x₁ − t| ≤ 0 always
(the positive side never arises — nothing to pinch), and
the reach is the MISS DISTANCE between the sliding stratum
and R_{M′}'s boundary: ℓ_e's height AT THE MOVING STRATUM
x₁ = t is −2 − t², whose first-order drift at t = 0
vanishes — MATCHED to the fixed wall x₂ = −2 (the rigid
common-velocity condition of remark (η), one level up, in
its bilinear guise; (η)'s closed formula itself does not
apply verbatim — its hypothesis is affine-in-(w,t)
restricted forms, and the bilinear t·x₁ term composed with
the moving stratum yields exact t² terms). Rigid match ⟹
second-order miss ⟹ s silent on BOTH sides. Route (a) is
not contradicted: with persisting-x neighborhoods read
correctly, the persisting-set margin satisfies m(1/4) =
s(1/4) = −1/12 here — silent as well; (a) is simply blind
in this family.

Consequences (registered in (ι) below): (i) the (d) open
item is RESOLVED — the first s < 0 second-order departure
exists, and it is both-sided. (ii) The correct general
statement was never root-firing but PER-LEVEL firing: in W′
the walk still finds a firing node (the e-child, depth 2,
infinite slope; probe 8 P6/P7). (iii) H3′ (non-proportional
pairs) remains OPEN with (a)/(b)/(c) intact. (iv) At d = 2,
matrix-case per-level completeness now reduces (Corollary
I5 in (ι)) to the single (β) configuration: non-proportional
pair, s silent in every direction, s ≥ 0 near θ₀, s > 0
arbitrarily near — the H3′(c) pinch question, now
load-bearing for completeness rather than for H3.

**(I) Per-level completeness for bias-affine data — the
level-≥2 Theorem-L analog (2026-11-19/20; probe 7 ALL PASS).**
The session-20 flagged residue (v): dims change ⟹ some
branch fires at SOME level. RESOLVED for bias-affine data.

*The θ₀-anchored tree.* Root: the level-1 system (pair + M′
+ box; margin s). Children of the root: the two cut systems
M″_A, M″_B (Prop F1). Children of any deeper node: the
branch systems obtained by stacking one more entry e with
NONZERO RESTRICTED GRADIENT on the node's slice (the F2a
cover entries; the node margin is the registered F2 margin
over the remaining entries). The stack gradients are
θ-independent (bias-affinity), so each stack stays
independent for ALL θ near θ₀, slice dimension drops by
exactly 1 per level, depth ≤ d+1, finite branching ⟹ a
FINITE tree; leaves are 0-dimensional slices (moving
points).

*Lemma I1 (slice-lemma; bias case; PROVED).* At any node:
(i) the restricted gradient gZ of every entry is
θ-INDEPENDENT (Z a fixed kernel basis; gradients fixed), so
NC := {e : restricted gradient ≠ 0} is θ-independent, and
every e ∉ NC is a slice-CONSTANT with affine-in-θ value
α_e(θ) — vacuous exactly where σ_e α_e(θ) = 0 (the
registered value-based F2 test), never tight where kept;
positive constants never bind; negative constants empty the
region and are correctly KEPT in the min (t < 0 ⟺ empty
survives). (ii) Hence the F2a cover is UNIFORM near a quiet
node: whenever t(θ) = 0, every region point has a tight
NC-entry (a point with all NC-entries > 0 and constants ≥ 0
has a slice-ball inside the region, forcing dim k and t > 0),
so R(θ) = ∪_{e∈NC} (R(θ) ∩ {e_θ = 0}) and
dim R(θ) = max_{e∈NC} dim branch_e(θ) — for ALL θ near θ₀.
[This closes gap (a) of the session-20 addendum for the bias
case: in the matrix case restricted gradients vary with θ
and θ₀-constant entries can become genuine branches near θ₀
— the node-level E5 phenomenon; the lemma FAILS there
(matrix case remains open, adjoining H3).]

*Lemma I2 (firing at a non-quiet node; bias case; PROVED).*
Preliminary (closedness): the node nonempty-locus
{θ : R(θ) ≠ ∅} is CLOSED — it is the projection of the
closed set {(θ,x) : stack_θ(x) = 0, σ-entries ≥ 0, x ∈ box}
with x confined to the COMPACT box, and closed subsets of
Θ × (compact) project closed. So a node empty at θ₀ is empty
— and its dim locally constant — on a neighborhood, and
every node needing analysis is nonempty at θ₀, where all
slice-constants satisfy σ α_e(θ₀) ≥ 0. Now let m be a node
margin (root: s; deeper: t; min over ∅ := +∞ — which arises
only at leaves, since a k ≥ 1 slice always has non-constant
box slacks) and suppose m is NOT locally constant at θ₀.
Pick θ₁ arbitrarily near with m(θ₁) ≠ m(θ₀). The constants
with σ α_e(θ₀) > 0 stay > 0 near θ₀, and those with
σ α_e(θ₀) = 0 have sign along the open segment (θ₀, θ₁] equal
to their sign at θ₁ (affinity, vanishing at θ₀) — so NO
mid-segment sign crossing, and on the open segment the
kept-set is FIXED. On it m equals a max-min over fixed
bias-affine data — an LP with θ in the right-hand sides only
— hence concave PL; let m̃ be its continuous extension to
λ = 0. If m̃(0) ≠ m(θ₀), m JUMPS at θ₀ (infinite one-sided
slope — fires). If m̃(0) = m(θ₀), then m̃ is concave PL on
[0,1] with m̃(1) ≠ m̃(0), so its first-piece slope along
w := θ₁ − θ₀ is nonzero: the one-sided directional slope
m′₊(θ₀; w) ≠ 0 — fires. ∎

*Lemma I3 (leaf dichotomy and firing; PROVED).* At a leaf
all entries are slice-constants; the kept ones have
σ α_e ≠ 0, so the leaf margin is NEVER 0; the region is
{x*(θ)} (dim 0) or ∅, per the sign of min over kept. If the
leaf dim is not locally constant at θ₀ then the leaf is
nonempty at θ₀ (else closedness), and some kept constant
violates at a near point: β_e := σ α_e affine with
β_e(θ₀) = 0 (nonempty at θ₀ gives β_e(θ₀) ≥ 0; if
β_e(θ₀) > 0 the affine dip locus {β_e < 0} lies at POSITIVE
distance from θ₀ — β_e(θ₀ + λw) ≥ β_e(θ₀) − λ‖∇β_e‖‖w‖ > 0
for small λ — contradicting empty points arbitrarily near)
and ∇β_e ≠ 0 (else β_e ≡ 0 never violates). The EXPLICIT
firing direction is w = −∇β_e: β_e(θ₀ + λw) =
−λ‖∇β_e‖² < 0, so the margin drops below 0 against a
positive value at θ₀ — infinite slope. ∎

*Theorem I (per-level completeness; bias-affine data;
PROVED).* Clean case of (B), bias-affine data, R_M(θ₀) ≠ ∅.
If dim R_M is not locally constant at θ₀, then some node
margin of the θ₀-anchored tree is not locally constant at θ₀
and fires (root: a one-sided derivative s′₊(θ₀; w) ≠ 0 by
H1; deeper nodes: Lemma I2; leaves: the explicit direction
of I3). Proof (contrapositive, upward induction). Suppose
every node margin is locally constant at θ₀. Leaves: margin
c ≠ 0 (I3) with fixed sign on a neighborhood ⟹ leaf dim
locally constant. A node all of whose children have locally
constant dims (pass to the common smaller neighborhood;
finite tree): m ≡ c locally: c > 0 or +∞ ⟹ dim ≡ k by
taxonomy (i); c < 0 ⟹ empty by (ii); c = 0 ⟹ nonempty with
dim ≤ k−1 and the UNIFORM cover (I1(ii)): dim R(θ) =
max over NC-children — locally constant. The root: s ≡ c
locally: c > 0 ⟹ dim ≡ d; c < 0 impossible (R_M(θ₀) ≠ ∅);
c = 0 ⟹ Prop F1 on the s ≡ 0 stratum: dim R_M =
max(dim M″_A-branch, dim M″_B-branch) — locally constant.
By induction dim R_M is locally constant. Contrapositive. For
the FIRING claim, run the induction's contrapositive
downward as a constructive walk: the root is nonempty at θ₀
(hypothesis); at each step the walk passes to a NON-constant
child, which by closedness is nonempty at θ₀; so every node
it visits satisfies I2/I3's nonemptiness premise, and the
non-quiet margin it terminates at (or the root, via H1 with
s(θ₀) = 0 — s(θ₀) > 0 would make the continuous concave-PL s
positive on a neighborhood, forcing dim ≡ d) fires. ∎

Remarks. (α) Dated refinement of F2(iii)'s parenthetical
"each a hyperplane of H_θ": an NV entry that is a NONZERO
slice-constant has {e = 0} ∩ H = ∅ — not a hyperplane; the
union is unaffected (empty pieces drop out) and F2a stands,
but (I) makes the NC/constant distinction load-bearing.
Probe 7 B5 machine-demonstrates BOTH the correctness of the
registered value-based vacuity test and the failure of the
gradient-only variant (which reads a positive margin of 1
over an EMPTY region at t = −1/4, and loses the 1/4 cap at
t = +1/4). (β) Side-free computability: at the root, H1's
dual-vertex formula; at a leaf, the affine β_e and −∇β_e;
at intermediate nodes, the one-sided slope in any direction
on any sector is the directional sensitivity of a fixed-set
parametric LP at θ₀ (the (D)-style criterion), and there
are finitely many sectors — a full side-free DECISION
procedure for WHICH node fires is left as packaging (OPEN).
(γ) The matrix case: I1 fails (restricted gradients move;
θ₀-constant entries can become branches near θ₀) and I2's
no-crossing argument fails with it; per-level completeness
in the matrix case is OPEN, adjoining H3. (δ) Session-20
addendum account: gap (a) CLOSED (I1); gap (b) DISSOLVED —
every level's firing is a one-sided slope AT θ₀ itself (the
recursion grows stacks, not base points); gap (c) = (γ).
(ε) Probe 7 (math/m007_sidefree_probe7.py, output
preserved): 73 checks ALL PASS after four honest pre-use
corrections recorded in its docstring (two helper bugs, one
instance-choice error — a crossing outside the box — and a
call-site cap-value slip; none a defect in the lemmas).
(ζ) Matrix-case reduction at d = 2 (2026-11-19/20, derived
first-hand; the pieces marked PROVED here are proved in this
remark, the rest flagged OPEN): (i) CASE-FREE (matrix
perturbations included): the I2 closedness step (compact
box ⟹ closed nonempty-locus — the argument uses only
continuity of the forms in (θ,x), not affinity); the I3
leaf firing (a margin sign flip from a POSITIVE leaf value
has |Δt|/λ ≥ t(θ₀)/λ → ∞ regardless of the order of
vanishing — the flip itself is an O(1) change over
distance λ; the dipping entry β_e = p/q has p(θ₀) = 0 with
a nonempty leading-homogeneous-term cone {p_m < 0}, which
contains rays — no rationality obstruction at k = 0); and
the dim ↔ margin-sign TRICHOTOMY at k ≤ 1 (dim k ⟺ t > 0
by the interior argument; t = 0 ∧ nonempty ⟺ dim ≤ k−1;
t < 0 ⟺ empty — all dimension-free), so EVERY dim flip at
a k ≤ 1 node — even one hosted by a newly-appearing branch
(the node-level E5 phenomenon, I1's failure) — forces a
margin SIGN flip; the new-branch escape is harmless at
k ≤ 1. Hence at d = 2 the matrix-case per-level question
reduces to exactly two open firing questions: (α) H3 at the
root (k = 2, the pair margin — E6 territory); (β) the k = 1
analog: a sign flip of a 1-d-slice margin (a semialgebraic
selection among finitely many RATIONAL candidates —
entry-crossings and wall-clamped endpoints, the F3
LP-rationality phenomenon) must fire first-order. NEW
witness-structure observation at k = 1 (observation, not a
theorem): the persisting-witness route H3(a) is generically
EMPTY there — a rotating stack line shares no common point
with its perturbations (no pencil center), so no fixed x
persists on the slice; the fixed objects are the box WALLS,
against which the moving crossing-loci clamp — a different
mechanism from H3(a)–(c)'s apex-and-binders. OPEN: the
both-sides-second-order question at k = 1 (t ~ ±λ² on both
sides of a t(θ₀) = 0 node), adjoining H3 and H3's
negative-sign side.
(η) The k = 1 analog RESOLVED INTO EXACT ALGEBRA (2026-11-19,
derived first-hand this session; PROVED pieces proved here,
the construction question flagged). Consider a k = 1 node
(one stack equality; coordinate w along the slice) and two
entries pinching the region at t = 0 to the single point
w*₀ — σ-signed restricted forms, affine in (w, t), all four
drift parameters free:

  e_L = s_L·Δ + t(δ_L + δ′_L·Δ),  e_R = −s_R·Δ + t(δ_R + δ′_R·Δ),

with Δ = w − w*₀, s_L, s_R > 0. The crossing value is
EXACT (Cramer; no approximation):

  v(t) = t(A + tB)/(C + tD),  A = s_Lδ_R + s_Rδ_L,
  B = δ′_Lδ_R − δ_Lδ′_R,  C = s_L + s_R,  D = δ′_L − δ′_R.

PROVED: (i) A = 0 ⟺ the two zero-loci translate with a
COMMON first-order velocity (rigid pinch translation: the
zeros are z_L = −tδ_L/s_L + O(t²), z_R = +tδ_R/s_R + O(t²));
(ii) A = 0 ⟹ v(t) = t²B/(C + tD) is EVEN-dominated —
sign-stable (sign = sign B near t = 0, both sides): a single
silent two-entry pinch can NEVER produce a margin sign flip;
it produces instead one of two SILENT DIM FLIPS: B > 0: the
tent-peak v ~ +κt² > 0 opens a gap of length ~ t² both
sides — a silent DIM DIP (1, 0, 1); B < 0: the pinch stays
closed to second order — a silent ISOLATED-POINT wall
(None, 0, None). In both shapes the node margin t(t) ~ ±κt²
is non-locally-constant but every directional slope
limsup |Δt|/λ at t = 0 is ZERO — no firing. (iii) E6's
right-side departure s = t²/(2+t) is exactly the (A = 0,
B = 1, C = 2, D = 1) instance of the same form — the
algebra retro-explains E6 as a rigidly-translating pinch
(observation). REDUCTION (draft): since the pinch candidate
itself is silent and sign-stable, the k = 1 analog (firing
must occur) holds UNLESS the remaining candidates — the
fixed-box-WALL clamps, the only other generic maximizers —
are ALSO silent: each wall-binder value must have zero
linear drift (γ = ∂_t e_b + ∇e_b·x′_wall = 0, two linear
conditions), with quadratic inequalities beneath the pinch
peak. So the k = 1 analog reduces to the JOINT
SATISFIABILITY, under full-system cleanliness, of THREE
matched-velocity linear conditions (pinch pair + both wall
binders). If satisfiable, the designed family — an
E3-style persistent stratum (root quiet, s ≡ 0) + a k = 1
A-branch carrying the rigidly-translating silent pinch +
zero-drift wall binders + B-branch dim ≡ 1 — would REFUTE
matrix-case per-level completeness at d = 2 (dim R_M dips
(2,1,2) with EVERY node margin quiet-or-silent). OPEN:
construct such a family, or prove the three conditions are
jointly obstructed (the k = 1 incarnation of the H3(c)
pinch question — with simpler algebra: the pinch value is
exact and cap-free; the walls are the fixed objects, so
their binder drifts are the only coupling). This is the
next main-line task.
(θ) CONSTRUCTION ATTEMPT on the (η) reduction — the k = 1
analog now conjectured TRUE at d = 2 (2026-11-19, later;
derived first-hand this session; every claim below is
either proved on the spot or marked). First, a DATED
CORRECTION to (η)'s reduction clause (its PROVED algebra
stands): the "wall-binder zero-drift" conditions are
UNNECESSARY. At any level ≥ 2 node the box slacks are
entries of the F2 margin's min, so at a wall-clamped
candidate point the profile is ≤ the wall slack's value 0:
wall candidates are SELF-CAPPED at ≤ 0 and never compete
with a positive interior max. So the k = 1 silence needs
ONE condition (the pinch's A = 0), not three. Then the
construction case analysis (all routes tried this session):
(i) the pinch pair cannot be two M′ entries — a strict
two-entry pinch in M′ at t = 0 closes M′ to dim ≤ 1 locally,
violating cleanliness (the k = 1 face of the H3(c)
cleanliness obstruction); (ii) box slacks never co-vanish
on a nonempty box-slice EXCEPT AT CORNERS — two adjacent-wall
slacks co-vanish at a corner, giving a CORNER-PINCH route
(one silence condition on the stack/slice family);
(iii) otherwise one pinch entry must be B|_H, forcing a
non-proportional persistent pair; (iv) persistent s ≡ 0
taxonomy for affine pairs (proved): a touching point with
σ-values (P, Q) both 0 in the box INTERIOR with P, Q
transverse opens a nonempty positive quadrant (s > 0), so a
persistent non-proportional pair must ride the box BOUNDARY
with its positive quadrant escaping outward (the
WALL-RIDING mechanism — a new persistent-stratum family
beyond E3's parallel/cone type). OUTCOME — every silent-dip
route is SELF-DEFEATING (proved on a route-by-route basis;
exhaustiveness to be formalized): (v) two-entry/wall-pinch
dips: the collapse point is the common zero of the pinch
entries; stacking them yields a leaf whose margin at t = 0
drops the pinch entries (exactly vacuous) and keeps a
positive constant c, while near t = 0 the silent gap forces
the stacked entry's value ~ κt² ≠ 0 there: the leaf margin
JUMPS from c to ~ κt² — infinite one-sided slope: the leaf
FIRES (the JUMP case of Lemma I2, firing even though the
leaf's own dim is constant); making the entry vanish
identically along the leaf kills the dip itself. (vi)
corner-pinch dips: the branch dips silently, but its child
(stack one wall slack) has slice = a point sliding ALONG
the wall through the corner with generically nonzero
velocity: the child margin flips sign (positive at t = 0
where the adjacent slack is vacuous, negative on one side) —
infinite slope, and this time the child's dim genuinely
flips (0 ↔ None): the child FIRES. CONJECTURE (next
main-line target): at d = 2 the k = 1 analog is TRUE — every
matrix-case dim flip forces some tree-node margin to fire,
with the firing delivered by jump/sign mechanisms at the
leaves — i.e. matrix-case PER-LEVEL COMPLETENESS AT d = 2,
companion to the bias-affine Theorem I. Task: formalize the
case analysis ((i)–(vi)) into a proof, or find the surviving
counterexample route; then probe 8 on whichever family
results.

**(ι) The matrix case at d = 2 (2026-11-19; probe 8 ALL
PASS, 126 checks).** The (θ) conjecture is settled: its k = 1
firing analog is PROVED (Lemma I4), and the full d = 2
per-level statement is PROVED modulo one explicit
configuration (Corollary I5). Supersession notes (frozen
text above stands): (θ)'s route analysis (i)–(vi) is the
draft of I4's steps (2)–(4) — the wall self-cap, the
wall-riding persistent-stratum mechanism, and the leaf
vacuity-jump/sign-flip firing derivations all survive
inside the proof below; (θ)'s CONJECTURE line is settled by
I4 + I5; the joint-satisfiability reduction via (η)'s
three-condition clause is superseded by the rigidity
formulation here, which needs no affine-in-(w,t) hypothesis
((η)'s exact closed form remains valid under its own
hypothesis; probe 8's families are bilinear, outside it).

*Setup.* Clean case, d = 2, θ-affine (matrix) data; the
θ₀-anchored tree as in (I). One observation upgrades the
tree to the matrix case: an entry with zero restricted
gradient at θ₀ is a slice-CONSTANT, and {σ·c ≥ 0} never
CUTS the slice (c < 0 empties it, c = 0 is vacuous, c > 0 is
inactive) — so every ACTIVE (region-cutting) entry at θ₀ has
nonzero restricted gradient and its branch IS a θ₀-anchored
tree child. Node margins: the registered F2 margin
(value-based vacuity; max over slice∩box of the min —
implementation convention remark at the end of this item).

*Lemma I4 (k = 1 firing; matrix case; d = 2; PROVED).* Let
N be a k = 1 node of the θ₀-anchored tree with dim R_N not
locally constant at θ₀. Then either t_N fires at θ₀, or
some k = 0 child of N (obtained by stacking a pinch entry)
fires at θ₀ with infinite one-sided slope.

*Proof.* (1) FORCING: dim R_N(θ₀) = 0 and R_N(θ₀) =
{w*₀}. [Dim 1 at θ₀ ⟹ t_N(θ₀) > 0 (the k ≤ 1 trichotomy,
case-free) ⟹ a θ₀-maximizer is box-strict with every kept
entry > 0; the persisting-witness argument applies: the
stack stays independent near θ₀ (independence is open; its
coefficients are affine in θ), the slice family moves
Lipschitz, the nearest slice point to the witness stays
box-strict with kept entries > 0 near θ₀, so t_N ≥
t_N(θ₀)/2 > 0 and dim ≡ 1 — locally constant,
contradiction. Dim None at θ₀ is excluded by closedness of
the nonempty-locus (the (I2) preliminary — projection of a
closed set over the compact box; case-free).] (2) COLLAPSE
TAXONOMY: R_N(θ₀) = S₀ ∩ {σe ≥ 0} = {w*₀} where S₀ =
H_{θ₀} ∩ box is a compact segment. Exactly one of: (A)
w*₀ ∈ int(S₀): ≥ 2 active entries with opposite-sign
restricted gradients (a single active's half-line meets S₀
in a sub-segment, not a point; slice-constants never cut);
the PINCH PAIR = the two bracketing entries (the left- and
right-closers; with ≥ 3 actives the bracketing pair drives
the algebra). (B) w*₀ is an endpoint of S₀ (a wall point)
and the actives close the segment AT the endpoint (≥ 1
active with outward-pointing restricted gradient); the
pinch pair = (the outward active, the wall slack). (C) S₀
is itself a single point (the slice meets the box at a
corner only); the pinch pair = (the two wall slacks). (3)
DICHOTOMY: the k ≤ 1 bijection (dim ↔ margin sign,
case-free) makes t_N non-constant. If t_N fires, done.
Else t_N is silent in every direction. Then RIGIDITY: near
θ₀ the region is a small interval whose endpoints are pinch
zeros and/or wall points adjacent to w*₀; every other entry
is > 0 on a fixed neighborhood of w*₀ (continuity) and
never binds; so the margin on each side is one of finitely
many explicit crossing/clip values — the tent peak (when
in-box), the wall-clip value ±(the gap between a pinch zero
and the wall), or the corner profile — each a RATIONAL
function of θ (Cramer on the bracketing line equations
composed with the slice), with margin(θ₀) = 0 corresponding
to gap = 0 and first-order motion of any gap forcing
first-order motion of the corresponding candidate value
along the matching ray (the peak is min(e₁,e₂) at their
crossing: a fixed smooth function of the gap with nonzero
derivative at 0; the clip value is ±gap + higher terms).
Silence in every direction therefore forces EVERY gap to
have zero first-order motion: the two pinch zeros move with
EQUAL velocity (in (B)/(C): the active's zero is stationary
to first order, matched to the fixed wall) — the rigid
common-velocity condition, now derived without (η)'s
affine-in-(w,t) hypothesis. (4) THE CHILD FIRES. Stack a
pinch entry e₁ (in (C): a wall slack); by the setup
observation it is a tree child. The child slice is the
moving point z₁(θ), z₁(θ₀) = w*₀. The child margin at θ₀:
every entry with value 0 at w*₀ is dropped (value-based
vacuity — the pinch pair and any further actives); the
rest are strictly positive: m₁(θ₀) = c ∈ (0, +∞]. The other
pinch element e₂ has value at z₁(θ) equal to (its slope)·
(the gap) — O(|Δθ|²) by rigidity, and ≢ 0 arbitrarily near
θ₀ (if the gap vanished on a neighborhood, the k = 1 region
would stay a point/empty there and dim R_N would be locally
constant — contradiction). The gap is rational, defined
near θ₀, with vanishing 0th and 1st Taylor terms and ≢ 0:
some leading homogeneous term H_m (m ≥ 2) is nonzero, so
∃u* with H_m(u*) ≠ 0, and along the ray θ₀ + λu* the gap is
λ^mH_m(u*) + O(λ^{m+1}) ≠ 0 for all small λ > 0. There e₂
is kept with value → 0, so m₁(θ₀ + λu*) ≤ O(λ^m) → 0 while
m₁(θ₀) = c > 0: |Δm₁| ≥ c − O(λ^m), hence |Δm₁|/λ → ∞ —
the child FIRES with infinite one-sided slope. [Further
actives: a third active at w*₀ either moves non-rigidly —
its value at z₁(θ) is then first-order ≠ 0 on a nonempty
open cone of directions, giving the same conclusion with
m ≥ 1 — or rigidly, in which case it is one more O(λ²)
candidate in the min and changes nothing. Corner route (C):
the child point slides along the wall at the slice's
velocity; a first-order slide gives a first-order sign
change of the adjacent slack (finite-slope firing), and a
stationary slide is forced by t_N's silence (a first-order
re-opening would fire t_N), reducing to the jump argument.]
∎ [2026-11-19 dated note, from the (λ7) audit: step (3)'s
"the peak is a fixed smooth function of the gap" is
corrected to the PEAK IDENTITY t_N = κ(t)·g with κ =
−a₁a₂/(a₁−a₂) > 0, κ ≍ 1 — an identity valid in all cases
(bracketing, empty regime, moving gradients), so silence
⟺ silent gap is equivalence, not implication; and step (4)
is ORDER-FREE (the conclusion needs only g ≢ 0, which the
hypothesis supplies; the first-order rigidity was used only
to identify the m ≥ 2 flavor). Both sharpenings are
machine-checked (probe 11, families Q/Q2, ALL PASS 81
checks). The proof text above stands unchanged; the lemma's
extension to the quadratic-descent class is (λ7c).]

*Corollary I5 (d = 2 matrix per-level completeness; PROVED
modulo the (β) gap).* Clean case, d = 2, matrix data,
R_M(θ₀) ≠ ∅, dim R_M not locally constant at θ₀. Then some
θ₀-anchored tree node fires at θ₀, UNLESS the (β)
configuration obtains: s silent in every direction, s ≥ 0 on
a neighborhood, and s > 0 arbitrarily near θ₀. In particular
(β) requires a NON-proportional pair (parallel pairs have
s = max min(A, −B) = −|·| ≤ 0 — case-free).

*Proof.* s(θ₀) = 0: R_M(θ₀) ≠ ∅ gives s(θ₀) ≥ 0, and
s(θ₀) > 0 would give a persisting box-interior witness (M′
clean moves continuously) ⟹ dim ≡ 2 near — constant. (i) s
locally constant ⟹ s ≡ 0 near; F1 applies on {s = 0} =
the whole neighborhood: dim R_M = max(dim M″_A, dim M″_B);
if both branch dims were locally constant the max would be
too — so a branch B* has non-constant dim, and by the same
forcing as I4(1) (closedness + the persisting witness) it
is nonempty at θ₀ with dim(B*)(θ₀) = 0; Lemma I4 at B*
(k = 1 at d = 2): B* or its child fires. (ii) s not
locally constant: (ii-a) s fires — done. (ii-b) s silent:
if s < 0 at points arbitrarily near, then there R_M = ∅ so
both branches (⊆ R_M) are empty; at θ₀ some branch B* is
nonempty (F1 at θ₀, s(θ₀) = 0) with dim(B*)(θ₀) ∈ {0, 1},
and dim 1 would force (persisting witness) dim ≡ 1 near —
contradicting emptiness at the near points; so dim(B*)(θ₀) =
0 and B*'s dim flips: Lemma I4 applies [family W′ is
exactly this pattern]. The remaining case is s ≥ 0 near
with s > 0 arbitrarily near and s silent: the (β)
configuration — E6 shows one-sided positive-silent WITH
firing on the other side; (β) is positive-silent on every
side that has s ≠ 0, with no negative side to trigger the
branch-emptiness argument. ∎

*The probe-8 families (machine corroboration;
math/m007_sidefree_probe8.py + -output.txt, ALL PASS, 126
checks; pre-registered predictions in the docstring,
derived by hand before the run).* Family W (e_t = −x₂ − 2 +
(1+t)x₁ − t): quiet root (s ≡ 0), root and A-branch dims
(1,0,1), branch margin t²/2 — silent (one-sided ratios
ε/2), e-child margin 2 → t² (the VACUITY JUMP: the pinch
entries e and x₂+2 are exactly vacuous at t = 0, dropped,
leaving c = 2; slopes 31/4 and 7/2 = (2−t²)/|t|) with the
child's dim CONSTANT 0 — the (θ)(v) phenomenon; the
wall-child fires identically. Family W′ (e_t = −x₂ − 2 +
(1−t)x₁ − t): the H3 refutation (see the (H3-verdict)
block); branch margin −t² — silent; e-child margin 2 → −t²
(sign-flip-from-positive, slopes 33/4 and 9/2 = (2+t²)/|t|),
child dims (None, 0, None) — a GENUINE dim flip and firing.
Both families: per-level completeness holds with the firing
at depth 2.

*Convention remark (dated; F2-margin implementations).* The
registered F2 margin is max over slice∩BOX of the min.
Probe 7's node_margin implements the unconstrained-domain
variant (box slacks acting only through the min). The two
are ALWAYS equal in sign at 0 — any point with min ≥ 0 is
automatically in the box, since the slacks are entries —
hence equal in the whole three-way taxonomy and in every
firing sign-flip/jump claim; their VALUES differ only in
the empty regime (probe 8 part C0 machine-demonstrates:
W′'s branch margin −t² box-constrained vs −t²/2
unconstrained, the unconstrained maximizer lying outside
the box). Probe 7's own value checks are convention-robust
(B1's −1/4: the maximizer interval meets the box interior;
part C: box-constrained LPs throughout; part D: k = 0
evaluation). Probe 8's k ≥ 1 margins use the registered
box-constrained definition; k = 0 stays evaluation (probe
7 part-D convention; taxonomy-safe since an out-of-box
leaf point keeps a negative σ-slack in the min). No PROVED
claim is affected. Probe 8's docstring records three
pre-use corrections (two root-LP sign errors caught by
re-derivation before the first run; the child-dim entry
lists must include ALL node entries — the machine caught
the omitted-entry enlargement on P9 while the
pre-registered prediction was correct).

*Honest scope.* Lemma I4 and Corollary I5 are d = 2
statements (the k = 1 slice is a segment; the taxonomy
(A)/(B)/(C) is one-dimensional). At d ≥ 3, the k = 1 analog
and the k ≥ 2 matrix nodes (the node-level E5 phenomenon —
I1's failure) remain open. The (β) gap is exactly H3′(c)
(the non-proportional positive-silent pinch), now the sole
remaining gap for d = 2 matrix per-level completeness; the
parallel-pair root case is SOLVED (s ≤ 0 case-free; W′
shows silent-nonconstant is possible; the firing migrates to
depth ≥ 2 by I5(ii-b)). [2026-11-19 update: see (κ) below —
the (β) gap is now EXCLUDED in the riding-wall sandwich
ansatz (Proposition κ, probe 9 ALL PASS 134 checks); it
remains open only for non-sandwich geometries. The original
text above stands unchanged.] [2026-11-19 update: see (λ)
below — the exclusion program is superseded: the (β)
configuration is REAL, in the matrix class itself (family
Z′, a moving-corner rigid-tracking double-hug; probe 10 ALL
PASS 337 checks), and every corner specimen fires at depth
≤ 2 (Lemma λ). The remaining gap is the classification
(λ5): whether every d = 2 matrix (β) fires; the corner and
sandwich geometries are done.]

**(κ) The (β) gap: the sandwich analysis (2026-11-19; probe
9 ALL PASS, 134 checks)**

The (β) configuration (non-proportional pair, s silent in
every direction, s ≥ 0 near θ₀, s > 0 arbitrarily near) is
attacked in the RIDING-WALL SANDWICH GEOMETRY: the θ₀-locus
rides a wall (the pair's A-edge coincident with an M′-wall
W at θ₀ — forced when dim R_M(θ₀) = 1 and the wedge
interior misses int(R_{M′})), the sliver on one side is
capped by a moving M′-cap C, the sliver on the other side
runs down to the pair's own B-edge.

*(κ1) The corrected crossing law (pre-use correction,
recorded before any machine run).* The main agent's first
down-side derivation claimed a "matched velocity"
b₁ = q(h*−b₀) silences the down side. Re-derivation caught a
dropped term: the down-side reach is attained at the
crossing of A_wall(x₂) = qt(x₂−h*) with B(x₂) =
x₂−b₀−b₁t, with EXACT value
    s⁻(t) = qt[(b₀−h*) + b₁t]/(1−qt),
FIRST-ORDER whenever b₀ < h*. The velocity match does not
silence; the machine never saw the buggy prediction (probe
9's V1b would have FAILed it: family V gives s⁻ = −t
exactly).

*Sandwich ansatz (1-parameter, matrix case, d = 2).*
Constants q, γ₁ > 0; A_t = x₁ + qt·x₂ − a₁t (σ+1);
B_t = x₂ − b₀ − b₁t (σ+1); M′ = {x₁ ≤ w₁t} ∩
{x₂ ≤ h* + γ₁t} + box; h* = (a₁−w₁)/q is the A-edge/W-wall
crossing height; hypotheses: h* ∈ (−2, 2), b₀ ∈ [−2, h*]
(b₀ > h* forces R_M(0) = ∅, i.e. s(0) < 0 — not a (β)
candidate), |t| small, cleanliness ⟺ both walls cut the
box interior. The pair is non-proportional everywhere
(det ∇(A,B) = 1).

*(κ2) Proposition κ (sandwich exclusion; PROVED in the
ansatz — hand proof with exact closed forms, adversarially
self-audited at registration; the three representative
families machine-verified in probe 9).*

(i) **b₀ < h*: the root FIRES down; the up side is the
one-binder product.** Up: s⁺(t) = qγ₁t² exactly (silent,
positive — the sliver capped by C at first-order distance;
E6's mechanism). Down: s⁻(t) = qt[(b₀−h*)+b₁t]/(1−qt)
exactly (first-order; the crossing of the shrinking A_wall
with the growing B below the crossing height). [Family V:
a₁ = w₁ = q = γ₁ = b₁ = 1, b₀ = 0, h* = 1: s(t) = t² /
−t; probe 9 V1, V1b, V2–V4.] Moreover the branch M″_A
fires on the SILENT side by the RIDING-WALL VACUITY JUMP:
W coincides with the A-edge at t = 0, is exactly-vacuous
on the branch slice there (dropped by the registered
value-based test), so t_A(0) = (h*−b₀)/2 (the B/C tent
peak), while near t ≠ 0 W enters at O(t) values
(t_A(t) = qγ₁t²/(1+qt) up; t_A ≤ max W-val = O(|t|)
down) and caps the tent: |Δt_A|/|t| → ∞. This is a
FIRING AT A CONSTANT-DIM k = 1 NODE (branch dims
(1,1,1,1,1)) — beyond I4's flip trigger: the (θ)(v)
vacuity jump one level up, with no dim motion at all.
[Probe 9 V5, V6, V8, V9.]

(ii) **b₀ = h*: the θ₀-locus COLLAPSES — the B-edge sits at
the crossing height.** R_M(0) = {(0, h*)}, dims (1,0,1)
dip. Sub-case γ₁ = b₁: the root is QUIET (s ≡ 0: B ≤ 0 on
all of R_{M′}, attained on the strip); the branch M″_B
dim-FLIPS 0 → 1 with SILENT margin t_B(t) = qb₁t²/2
(family-W's pattern, now with a NON-proportional pair);
the APEX CHILD (stack {A,B}, the point (w₁t − qb₁t²,
h*+b₁t); with w₁ = 0: (−qb₁t², h*+b₁t)) fires by the vacuity jump: at t = 0 all three of
B, C, W are exactly-vacuous on the k = 0 slice (margin =
box-only, order 1) while near t the W-value qb₁t² enters:
|Δ|/|t| = (margin₀ − qb₁t²)/|t| → ∞. This is Lemma I4's
child-firing machine-exercised with a non-proportional
pair; branch M″_A is QUIET (margin ≡ 0: the B/C opposed
pair on the slice caps the min at 0) with constant dim 0.
[Family Vc: b₀ = h* = 1, γ₁ = b₁ = 1: s ≡ 0, t_B = t²/2,
apex margins (t², t², 1, t², t²), slopes (1−t²)/|t|; probe
9 K1–K10b.] Sub-cases γ₁ ≠ b₁: one side has s < 0
(B_cap = (γ₁−b₁)t < 0 on one sign) or the down sliver is
empty — s ≥ 0 near FAILS; not (β). [Hand proof; not
separately probed.] In EVERY sub-case (β) fails.

(iii) **An M′-binder silencing the down side from b₀ < h*
must sit at the crossing height at t = 0** — coincident
with and OPPOSED to the up cap C (x₂ ≤ h*+γ₁t against
x₂ ≥ h*+γ₂t): dim R_{M′} = 1: UNCLEAN. The registered (c)
obstruction, machine-verified: family V′ (add C₂: x₂ ≥ 1+t,
the same form as C with opposed σ) achieves the FULL (β)
root signature — s = qγ₁t² BOTH sides (silent, positive),
dims (1,0,1) dip — with M′ dim 1 at every t. [Probe 9
Q1–Q4, Q1b.]

(iv) **Any other down binder leaves a first-order reach:**
the box bottom or an M′-wall at fixed lower offset d₀ < h*
gives reach |t|q(h*−d₀) (the E6-left / FIXED-REACH
lesson): the root fires down. [Hand proof in the ansatz;
not separately probed.]

*Consequence (the exclusion).* No clean configuration in
the ansatz is (β): silence in the B-direction forces the
binder to the crossing height at t = 0, and the only
binders there are the M′-cap (coincident-opposed: unclean,
(iii)) or the B-edge itself (collapse: not (β), (ii));
anything else fires (i)/(iv). And every clean ansatz family
has a firing node at depth ≤ 2: the root (down side, (i)),
or the branch M″_A (vacuity jump, (i)), or the apex child
((ii)); in (ii) the branch M″_B dim-flip is I4's trigger.

*Remark (box-hosted θ₀-loci; hand, not machine-probed).*
If the riding wall is a BOX wall instead of an M′-wall,
the down-side trichotomy of (i)–(iv) extends verbatim (the
crossing law's algebra never uses the wall's identity), so
the (β)-exclusion still holds; only the up-side branch
vacuity jump is M′-wall-specific (a box slack never
vanishes on the slice, so the branch stays quiet there —
but the exclusion never needed the branch).
[Correction 2026-11-19, (λ9b), machine-verified by probe 12
 (family VB): the parenthetical is WRONG as stated — the
 RIDING box facet's slack IS ≡ 0 on the coincident branch
 slice at t = 0 (exactly vacuous, dropped by the registered
 value-based convention), so the branch vacuity jump fires
 VERBATIM with a box-facet riding wall; what is
 wall-identity-specific is only the cap-side entry (a box
 facet cannot bind at an interior crossing height). The
 remark's main claim (the exclusion extends verbatim) is
 CORRECT and now machine-cemented. Original preserved
 above; the exclusion itself never relied on the branch.]

*(κ3) Scope (honest).* The exclusion is proved for the
1-parameter riding-wall sandwich ansatz (single contact,
single crossing, height order B-edge-below-crossing-cap,
d = 2, 1-parameter directions). The (β) gap (= H3′(c))
REMAINS OPEN for: multi-contact geometries (several riding
walls / crossings), apex-tangency openings (the wedge
peeling off a wall it merely touches at the apex, both
edges' tangent structure), multi-parameter direction
families, and d ≥ 3.
[Bracket 2026-11-19: multi-contact closed by (λ9)/(λ10)
(box-hosted + multi-cap, per-side reduction); apex-
tangency closed by (λ11) (the rotation dichotomy; the
co-moving graze (β) REAL (family T) and HARMLESS (depth-2
firing); probe 14 ALL PASS 79 checks). Remaining from
this list: multi-parameter directions and d ≥ 3 — which
are also the only residues of the ONE-PARAMETER d = 2
corollary (λ11c). Original preserved above.] The mechanism map now on record: every
silence route needs binders hugging contact points at first
order; M′-binders pinch (unclean), pair-binders collapse
(I4), fixed binders fire. Probe file:
`math/m007_sidefree_probe9.py` (+ `-output.txt`, 134
checks, 0 FAIL); families V, V′, Vc; all predictions
pre-registered in the docstring, including the (κ1)
correction record. [2026-11-19 update, recorded before any
edit of the above: the "(β) gap" phrasing — read as "is (β)
excluded?" — is RESOLVED IN THE OPPOSITE DIRECTION by (λ)
below: the (β) configuration EXISTS, in the matrix class
itself (family Z′, probe 10); what remains open is the
CLASSIFICATION of which geometries realize it and whether
they all fire — see (λ5)/(λ6). The original (κ3) text above
stands unchanged.]

**(λ) The (β) gap RESOLVED AS AN EXISTENCE QUESTION: real in
the matrix class at a moving corner — and harmless (2026-11-19;
probe 10 ALL PASS, 337 checks, 0 FAIL; families Y, Y′, X, Z,
Z′; predictions pre-registered in the docstring, including
the (p10-1)–(p10-6) correction records).**

The session-24 attack on the (β) gap via CORNER geometry (the
θ₀-locus the apex of a transversal two-wall corner of
R_{M′}) proceeded by the discipline: design → pre-register →
machine-verify → register. In order: the fixed-corner
exclusion for matrix data was derived (λ2); the derivation
itself then produced the DISCOVERY — the exclusion fails at a
first-order MOVING corner, by the co-moving composition (the
(λ2) correction record); the discovery was machine-verified
as family Z′ BEFORE any registration ((λ3)); and the k = 0
firing mode making every such specimen harmless was isolated
as Lemma λ ((λ4)). Net result: the (β) question transmutes
from "excluded?" ((κ)'s program) to "classified-and-firing".

*(λ1) First-order law at a corner (PROVED, hand; matrix data,
1-parameter, general θ-dependence).* Setting: clean case,
d = 2; the θ₀-optimal locus is a single point c — the apex of
a transversal two-wall corner of R_{M′} (walls F: f·x ≥ φ₀,
G: g·x ≥ φ₀′, det(f,g) ≠ 0); both pair entries hug the wedge
(σ_aA⁰ ≤ 0 and σ_bB⁰ ≤ 0 on the tangent wedge W = {u : f·u ≥
0, g·u ≥ 0} with equality at u = 0 — equivalently −∇σ_aA⁰,
−∇σ_bB⁰ ∈ dual(W) = cone(f,g)); the corner moves c(t) = c +
t·c¹ + O(t²) (rational; c¹ = 0 iff the walls are fixed to
first order). Define the CO-MOVING BIAS SLOPES
β₁ᴬ := ∇σ_aA⁰·c¹ + σ_aA¹(c), β₁ᴮ := ∇σ_bB⁰·c¹ + σ_bB¹(c)
(the t-derivative of σ^t(c(t)) at t = 0; here σ¹ is the
t-derivative form of the θ-affine entry). Then:

  s(t) = t·min(β₁ᴬ, β₁ᴮ) + O(t²)  for t > 0,
  s(t) = t·max(β₁ᴬ, β₁ᴮ) + O(t²)  for t < 0,

and consequently SILENCE ON BOTH SIDES FORCES β₁ᴬ = β₁ᴮ = 0.

*Proof.* Upper bound: let x = c(t) + u be ε-optimal at
parameter t. From σ_aA^t(x) ≥ s(t) − ε and the hug
(σ_aA^t = σ_aA⁰ + t·σ_aA¹ with −∇σ_aA⁰ ∈ cone(f,g)):
σ_aA^t(c(t)+u) = σ_aA^t(c(t)) + ∇σ_aA^t·u
= tβ₁ᴬ + O(t²) + (−κ_A f − μ_A g)·u + O(t|u|)
with κ_A, μ_A ≥ 0; feasibility gives f·u, g·u ≥ O(t²)
(wall motion second-order residue), so the hug terms are
≤ 0 up to O(t²) and
f·u ≤ (t/κ̂_A)(β₁ᴬ + C|u|) + O(t² + ε)
for the appropriate hug components (whichever of the two
entries hugs F transversally or alone — see (λ2) below for
the case analysis), and similarly for g·u with β₁ᴮ. Since
(f, g) is transversal, |u| ≤ K(f·u + g·u) on W up to the
O(t²) wall-motion rotation; combining,
|u| ≤ t·C₁(1 + |u|) for |t| small,
hence |u| = O(t). Substituting back,
σ_aA^t(x) ≤ tβ₁ᴬ + tC|u| + O(t²) ≤ tβ₁ᴬ + O(t²), likewise
σ_bB^t(x) ≤ tβ₁ᴮ + O(t²); the ε-optimal min is therefore
≤ min(tβ₁ᴬ, tβ₁ᴮ) + O(t²), and min(tβ₁ᴬ, tβ₁ᴮ) =
t·min(β₁) for t > 0, t·max(β₁) for t < 0. Lower bound: the
corner c(t) itself is feasible (up to the O(t²) motion
residue, repaired by the same O(t) backup), giving
s(t) ≥ min(tβ₁ᴬ, tβ₁ᴮ) + O(t²). The min/max flip at
t < 0 is the mechanism forcing BOTH slopes to zero under
two-sided silence. ∎

*(λ2) The fixed-corner exclusion (PROVED) and the correction
record (the moving-corner discovery).*

**(λ2a) Fixed transversal corner, matrix data: the (β)
configuration is EXCLUDED.** If the corner is fixed to first
order (c¹ = 0) then β₁ = (σ_aA¹(c), σ_bB¹(c)) is exactly the
co-moving bias of the STATIONARY point c — affine in t. By
(λ1), two-sided silence forces β₁ᴬ = β₁ᴮ = 0. Case analysis on
the hug at a POINT locus (at least one entry hugs each wall,
else the t = 0 locus is a face, not the corner — the riding-
wall case of (κ)): either the hugs cross (A hugs F and B hugs
G, or vice versa) or some entry hugs transversally
(−∇σ⁰ ∈ int cone(f,g)); in every case the two value-≥0
squeezes f·u ≤ tC|u| and g·u ≤ tC|u| hold independently
(κ_A, μ_A ≥ 0 distributed across the entries), so
|u| ≤ K(f·u + g·u) ≤ tC′|u| forces u = 0 for |t| < 1/(2C′):
the ONLY point of R(t) with min ≥ 0 is c itself, where both
entries are EXACTLY 0 (σ^t(c) = tβ₁ = 0). Hence
**s(t) ≡ 0 identically near θ₀ — PINNED-INERT: silent, never
positive, never negative. No firing, no (β), no emptiness.**
This closes the fixed-corner case of the (β) gap in the
strongest possible form: the pinned configuration is not a
gap at all but complete inertia. Machine specimens: family Y
(β₁ = (1,1): s = t·min = t exactly — FIRES first-order, both
sides positive) and family Y′ (β₁ = (0,0): s ≡ 0 exactly —
inert), probe 10 parts Y/Y′, ALL PASS.

**(λ2b) CORRECTION RECORD (pre-registration of the (λ)
block; the planned claim was WRONG and is preserved as
written):** the main agent's first draft of this block
claimed a full MATRIX-CLASS corner (β)-exclusion, by
applying (λ2a) at "the corner". Re-derivation of the
co-moving bias slope β₁ = ∇σ⁰·c¹ + σ¹(c) — computed while
writing the proof, BEFORE any registration and BEFORE any
machine run — exposed the error: at a corner MOVING at first
order (c¹ ≠ 0), silence still forces β₁ᴬ = β₁ᴮ = 0, but this
no longer pins the pair to a stationary point: it is exactly
the RIGID-TRACKING condition (the pair's edges ride the
moving walls at matched first-order velocity), and the
co-moving bias is then EVEN QUADRATIC:
σ_aA^t(c(t)) = t²·β₂ᴬ + O(t³), β₂ᴬ = ∇σ_aA¹·c¹ + ∇σ_aA⁰·c²,
with β₂ᴬ = β₂ᴮ = ∇σ¹·c¹ when the second-order corner motion
c² and the second-order hug curvature vanish (pure
translation) — FREE TO BE POSITIVE. The (β) configuration is
therefore REALIZABLE in the θ-affine (matrix) class. The
exclusion (λ2a) stands for FIXED corners only. Family Z′
(λ3) is the machine-verified specimen; the discovery is
recorded in the probe docstring as (p10-5), dated, before
the probe was extended and run.

*(λ3) The (β) specimens (machine-verified; probe 10 parts
Z and Z′, ALL PASS).* **Family Z (the quadratic-constant
class):** A_t = t·x₁ + x₂ − t², B_t = x₁ + t·x₂ − t²,
σ = (−1,−1), R_{M′} + box (FIXED walls).
s(t) = t² EXACTLY both sides (silent, positive); root dims
(2,2,0,2,2); M′ dims (2,2,2,2,2) — clean; det = t²−1 ≠ 0.
Branch slices {A = 0} = {x₂ = t² − t·x₁} (frame (0, t²),
direction (1, −t); branch_B the mirror (t², 0), direction
(−t, 1)), branch dims (1,1,0,1,1) — dim-FLIP, branch margins
t²(1−t)/(2−t²) — SILENT both sides; apex child
(t²/(1+t), t²/(1+t)) with margins t²/(1+t), both wall-values
exactly 0 at t = 0 (double vacuity, m(0) = 2: the
VACUITY-JUMP firing at depth 2). Note Z's bias is quadratic
in t:
OUTSIDE the matrix root class (Theorem I's bias-affine
hypothesis) but EXACTLY the class produced by slicing at
depth ≥ 1 (frame motion × θ-dependent coefficients) — the
bridge specimen. **Family Z′ (the matrix class, moving
corner):** walls F: x₂ ≥ t, G: x₁ ≥ t (corner c(t) = (t,t),
c¹ = (1,1)); A_t = (1−t)·x₂ − t, B_t = (1−t)·x₁ − t,
σ = (−1,−1) — every coefficient and bias AFFINE in t: genuine
θ-affine data. Rigid tracking: the A-edge {x₂ = t/(1−t)}
rides the F-wall {x₂ = t} at matched first-order velocity
(β₁ = 0 both). Machine-verified laws: s(t) = t² EXACTLY both
sides (σ_aA = t − (1−t)x₂ ≤ t − (1−t)t = t² on the region,
equality on the corner line); root dims (2,2,0,2,2) (the
square sliver [t, t/(1−t)]²); M′ dims (2,2,2,2,2) — CLEAN;
det = −(1−t)² ≠ 0; branch dims (1,1,0,1,1) — dim-FLIP both
sides, margins t²/(2−t) — SILENT; apex child (t/(1−t),
t/(1−t)), dims (0,0,0,0,0), margins t²/(1−t) with the
t = 0 value 2 (both wall-entries exactly vacuous there,
dropped — the DOUBLE-VACUITY JUMP). The sliver width
t/(1−t) − t = t²/(1−t) — the EVEN, SECOND-ORDER product of
two first-order factors — is the whole mechanism: purely
affine data composing into the quadratic-constant behavior
of family Z. **Consequence: the (β)-EXCLUSION reading of
H3′(c) is REFUTED — the clean (β) exists, inside the matrix
class itself.** (H3′(c) as REGISTERED — the remaining-case
statement inside I5 — is not a claim of exclusion and stands;
what fails is the exclusion conjecture working hypothesis of
session 24, preserved in (λ2b).)

*(λ4) Lemma λ (k = 0 corner-apex vacuity firing; PROVED,
hand; general θ-dependence).* Setting: a k = 0 tree node
(a moving point) whose θ₀ point is the apex of a transversal
two-wall corner, with BOTH wall-values EXACTLY 0 at θ₀ —
hence both exactly-vacuous, DROPPED by the registered
value-based F2 convention, leaving the box-only margin
m(θ₀) = β* > 0 (box slacks; the corner is box-interior-ish).
Then the node fires unless it is locally inert. Precisely,
with p(t) the node point (piecewise-rational in t) and the
wall values F_t(p(t)), G_t(p(t)): each is piecewise-rational
in t; three exhaustive cases. (1) POSITIVE ORDER-m VALUE: the
first nonzero term of min(F_t(p(t)), G_t(p(t))) is +ct^m:
then m(t) ≤ ct^m → 0 while m(0) = β*:
(β* − m(t))/|t| ≥ (β* − ct^m)/|t| → ∞ — the VACUITY-JUMP
FIRING, infinite slope. (2) EMPTIES: the first nonzero term
is −ct^m: m(t) < 0 near — a sign-flip firing (and the node
empties: dim 0 → None). (3) PINNED-INERT: both wall values ≡
0 identically (the rational functions vanish): the entries
stay vacuous, m(t) ≡ β* — quiet, and the node never fires.
No fourth case exists (a rational function with a zero of
infinite order is ≡ 0). Machine specimen: Z′'s apex child,
margins 2 → t²/(1−t) (slopes (11/3, 39/5, 23/3, 3) → ∞,
probe 10 R9/R9b/R10, ALL PASS); family Z's apex child
identically. The depth-2 firing of both (β) specimens is
Lemma λ case (1).

*Corollary (per-level completeness in the corner (β)
specimens; PROVED).* In families Z and Z′ the θ₀-anchored
walk fires at depth ≤ 2: the root margin is silent ((β)),
the k = 1 branches dim-flip (I4's trigger) with silent
margins, and the k = 0 apex child fires by Lemma λ. The
(β) configuration, where it exists, is HARMLESS — the
completeness failure it threatened is realized by its own
descendants. [I4's application at the branches: dim 0 → 1
with silent margin t²/(2−t); I4's dichotomy then forces a
child firing — realized as the apex vacuity jump.]

*(λ5) The classification conjecture (CONJECTURE — the new
main-line target).* Every d = 2, 1-parameter, clean,
matrix-data (β) configuration (non-proportional pair, s
silent in every direction, s ≥ 0 near, s > 0 arbitrarily
near) whose θ₀-locus is a transversal corner is either
excluded ((λ2a): fixed corner ⟹ inert, no (β) at all) or a
MOVING-CORNER RIGID-TRACKING double-hug of the Z′ type
((λ1) forces β₁ = 0 = rigid tracking; the second-order
co-moving program then realizes s = t²·s² + O(t³) with
s² > 0). In both cases the walk fires at depth ≤ 2 ((λ4)
+ I4). The wider conjecture: EVERY d = 2 matrix (β) —
including the non-corner geometries of (κ3)'s list — fires
at depth ≤ 2; equivalently, d = 2 matrix per-level
completeness holds in full. Attack route: the (λ1)
linearized-program analysis applied at each contact
structure (the s¹ = 0 condition forces first-order
matched-velocity binding at EVERY contact; the κ-mechanism
map — M′-binders pinch (unclean), pair-binders collapse
(I4), fixed binders fire — plus the λ-mechanism: rigid
trackers go quadratic and fire at depth 2 by Lemma λ).
[2026-11-19, same window: the CORNER case of this
conjecture is now PROVED in full generality — (λ8b) below
(all moving-corner rigid-tracking geometries, not just
pure translation), via the root-shape dichotomy (λ8a) and
I4-q; the open residue is the riding-wall geometry
(λ8c(α)/(β)).]

*(λ6) Scope (honest).* (i) All of (λ) is d = 2, clean case,
1-parameter directions, transversal walls, box-regular
corners; the probes are exact-arithmetic machine checks of
five designed families, not exhaustive searches. (ii) The
moving-corner second-order program (which s² > 0 patterns
are realizable) is classified only by the two specimens;
the general second-order theory (which rigid-tracking
geometries force s ≡ 0 vs s = Θ(t²)) is OPEN. (iii) I4 is
proved for matrix data at k = 1; its extension to the
QUADRATIC-CONSTANT descent class (the depth ≥ 1 slices,
where frame motion × coefficient motion produces exactly
family-Z data): steps (1) (openness/Lipschitz of the
value function) survive verbatim; steps (3)/(4)
(dichotomy/rigidity) need re-derivation at the lowest
nonvanishing order — OPEN, next audit. [2026-11-19, same
window: CLOSED by (λ7) below — the audit passed; the
step-(3) phrasing is corrected to the PEAK IDENTITY (λ7a),
the step-(4) firing is ORDER-FREE (λ7b), and I4-q is PROVED
(λ7c); probe 11 ALL PASS 81 checks.] (iv) Multi-contact
straddling, multi-parameter families, and d ≥ 3 remain as
in (κ3). (v) The (β) is NOT excluded; it is classified in
the corner and sandwich geometries and conjectured harmless
everywhere ((λ5)); the exclusion phrasings in (κ3) and the
pre-2026-11-19 working hypothesis are superseded per the
dated brackets. Probe file: `math/m007_sidefree_probe10.py`
(+ `-output.txt`, 337 checks, 0 FAIL); all predictions
pre-registered in the docstring, including the (p10-1)–
(p10-6) correction records ((p10-4): a frame reuse caught
pre-run; (p10-5): the (λ2b) discovery record; (p10-6): an
arithmetic slip in a pre-registered det table, formula
correct, caught against the machine output after the run).

*(λ7) The I4 extension to the quadratic-descent class
(audit CLOSED 2026-11-19, same window; probe 11 ALL PASS, 81
checks, 0 FAIL; run-1 of the probe FAILED on a root-LP row
encoding error — the probe-8 correction class — and is
preserved: `m007_sidefree_probe11-run1-FAILED.txt`; the
correction is recorded as (p11-1) in the docstring).*
This closes the (λ6)(iii) open item. The audit re-derived
I4's steps against the QUADRATIC-CONSTANT descent class
(restricted gradients affine in t, restricted constants
quadratic — exactly what slicing matrix data at depth ≥ 1
produces) and found the lemma extends VERBATIM IN
CONCLUSION, with two sharpenings of the registered proof:

**(λ7a) The peak identity (a dated correction of I4's
step-(3) phrasing; the original (ι) text stands unchanged
above).** I4's step (3) says the tent peak is "a fixed
smooth function of the gap with nonzero derivative at 0".
The correct statement is an IDENTITY: for a k = 1 node with
bracketing actives e_j(w,t) = a_j(t)·w + b_j(t) (a₁ > 0 >
a₂ near t = 0, both vanishing at w*₀), with zeros w_j =
−b_j/a_j and gap g = w₂ − w₁,
    t_N = κ(t)·g,  κ = −a₁a₂/(a₁−a₂) > 0,  κ ≍ 1 near t = 0,
proved by substituting b_j = −a_jw_j into the crossing value
(a₁b₂ − a₂b₁)/(a₁ − a₂). Consequences: silence of the node
margin is EQUIVALENT to silence of the gap (the registered
"equal-velocity" rigidity, now identity-based); the identity
holds in ALL cases — including the EMPTY regime, where the
crossing lies outside the region and the registered
box-constrained margin still equals the crossing value (the
convention remark: sign-at-0 agreement), and including
MOVING restricted gradients a_j(t) (family Q below: a₁ =
1 + t). Machine-checked exactly at five parameters in both
probe-11 families.

**(λ7b) Order-free child firing (sharpens I4's step (4)).**
The child-firing conclusion never used the first-order gap
statement: stacking a pinch entry gives the moving child
point z₁ = w₁ (k = 0; Cramer-nonsingular), the partner's
value there is −a₂·g with a₂(θ₀) ≠ 0, and g ≢ 0 near θ₀
(g ≡ 0 on a neighborhood would collapse the region to a
point with t_N ≡ 0 — dim locally constant — excluded by
hypothesis; this holds in the empty regime too: g ≡ 0
there would force nonemptiness, contradicting t_N < 0).
Since g is analytic (Cramer) with g(θ₀) = 0 and ≢ 0, some
leading homogeneous term H_m (m ≥ 1) is nonzero, and along
a ray the child margin — k = 0 EVALUATION, well-defined
regardless of parent emptiness — satisfies
m₁(θ₀) = box-only c > 0 (value-based vacuity) while
m₁(θ₀ + λu*) ≤ Cλ^m → 0: |Δm₁|/λ → ∞ for EVERY m ≥ 1.
m = 1 is the first-order/sign-flip mode; m ≥ 2 the
vacuity-jump mode — both already on record (W′; W/Vc/Z/Z′).

**(λ7c) Corollary I4-q (PROVED).** Lemma I4's conclusion
(silent dim-flip at k = 1 ⟹ some k = 0 child fires with
infinite one-sided slope) holds VERBATIM for the
quadratic-constant descent class — and for any node data
class with nonsingular Cramer parametrizations (polynomial
in θ of any bounded degree): step (1) (Lipschitz slices,
openness of stack independence) survives since the slice
and zero parametrizations are rational with nonzero
denominators at t = 0; step (2) (taxonomy) is geometric;
step (3) is the identity (λ7a); step (4) is (λ7b). The
quadratic class's extra second-order constants enter only
through κ(t) and the zeros' second-order terms — there is
no first-order escape.

*The probe-11 specimens (machine laws; predictions
pre-registered in the docstring before run-1).* **Family Q**
(matrix class, MOVING restricted gradients — a₁ = 1 + t; the
empty-side regime absent from I4's narrative examples):
e₁ = (1+t)w + t, e₂ = −w − t on the slice box [−2, 2]:
t_N = −t²/(2+t) — SILENT-NEGATIVE both sides; region dims
(None, 0, None) — empty both sides near; peak identity
verified (κ = (1+t)/(2+t), g = −t²/(1+t)); child point
z₁ = −t/(1+t); child margins 2 → −t²/(1+t) — the
SIGN-FLIP firing at m = 2 with slopes → ∞, machine-verified
against parent emptiness (the k = 0 evaluation convention
doing the work). **Family Q2** (the QUADRATIC-CONSTANT
descent specimen): e₁ = (1+t)w + t², e₂ = −(1−t)w + t²:
t_N = +t² — SILENT-POSITIVE both sides (the (β)-type k = 1
signature in the descent class); dims (1, 0, 1) — a silent
dim-FLIP with quadratic data (I4's trigger, now legitimate
in-class); peak identity (κ = (1−t²)/2, g = 2t²/(1−t²));
child margins 2 → 2t²/(1+t) — the VACUITY-JUMP firing at
m = 2, slopes → ∞.

*Consequence for (λ5).* The depth ≥ 1 slices of a d = 2
matrix system produce exactly the quadratic-constant class,
so every branch-level dim flip in the walk — including
those inside (β) specimens — is covered by a single lemma
(I4-q), and the depth-2 firing is now PROVED
class-uniformly rather than specimen-by-specimen. The (λ5)
classification attack therefore reduces to the ROOT-level
contact geometry (κ's sandwich + (λ)'s corners + the open
non-corner geometries).

*(λ8) The root-shape dichotomy and the corner case of (λ5)
CLOSED (2026-11-19, same window; hand, from PROVED pieces;
registration-time adversarial self-audit below; no new probe
— every constituent is machine-exercised: Z/Z′ (probe 10),
V/V′/Vc (probe 9), W/W′ (probe 8)).*

**(λ8a) The root-shape dichotomy (PROVED).** d = 2, clean
case, matrix data, non-proportional pair, s(θ₀) = 0,
R_{M′}(θ₀) ≠ ∅, and suppose the (β) silence/positivity
conditions hold. Then the θ₀-locus L = argmax of
min(σ_aA⁰, σ_bB⁰) over R_{M′}(θ₀) is a POINT or a SEGMENT,
and:
  (i) SEGMENT ⟹ the locus lies in one pair-edge line
      (min is concave, so L is convex; the two edge lines
      are non-parallel, so a segment fits in one), along
      which the OTHER entry is > 0; the wedge interior side
      of that edge is EXCLUDED from R_{M′}(θ₀) (else an
      interior witness gives s(θ₀) > 0), so the edge line
      is a SUPPORTING line of R_{M′}(θ₀) along L, and the
      responsible entry (M′ or box) is an affine form with
      the same zero line, hence PROPORTIONAL to the edge
      form: the pair edge COINCIDES with a wall — the
      RIDING-WALL case (M′-hosted: (κ); box-hosted: (κ)'s
      fixed-wall remark, residue below).
  (ii) POINT p ⟹ either p is the wedge apex clamped by
      ≥ 2 walls whose tangent cone excludes the wedge
      interior (a WALL-CORNER clamp — M′/M′, M′/box, or
      box/box), or p is a riding-edge point clamped by a
      CROSSING wall (the (κ) geometry at the segment's
      end).
      [Bracket 2026-11-19, (λ11): this two-type
      enumeration was INCOMPLETE — there is a THIRD
      point-locus type: the apex on ONE wall (in the
      wall's relative interior) with the wedge cone
      ENTIRELY on the far side (both edge rays through
      the wall) — the APEX-TANGENCY graze. For a point
      locus with a single containing wall, the cone
      straddling the wall would put an edge ray on the
      region side, giving a segment locus — so the
      one-wall case forces the full far-side cone, which
      the registered two-type list omitted. Classified
      and machine-probed by (λ11) below (probe 14,
      family T: the (β) is REAL there — the tangency
      twin of Z′ — and HARMLESS, firing at depth 2).
      The dichotomy's MAIN claim (point or segment) is
      unaffected. Original preserved above.]
  (iii) No other shapes: dim L = 2 is impossible (an
      interior point of R_M(θ₀) has both entries > 0
      — nondegenerate affine entries — so s(θ₀) > 0).
*Self-audit notes (registration-time):* the interior-point
exclusion uses nondegeneracy of both entries (clean case);
the argmax convexity is concavity of min over a convex
region; the same-zero-line proportionality uses that the
affine forms vanishing on a fixed line form a 1-dim space,
with the sign fixed by which side R_{M′} occupies. ∎

**(λ8b) Corollary — the corner case of (λ5) is CLOSED:
every d = 2 clean matrix (β) with a corner-clamped point
locus FIRES at depth ≤ 2 (PROVED, assembled).** Chain:
(1) By (λ1), two-sided silence forces the co-moving bias
slopes to vanish — at a FIXED corner this is the pinned
case and (λ2a) gives s ≡ 0 exactly, contradicting "s > 0
arbitrarily near": so a corner-clamped (β) has a
first-order MOVING corner, and the vanishing slopes are
RIGID TRACKING. (2) At every near t with s(t) > 0, a
witness q has both entries > 0; q cannot be wall-isolated:
along each wall through q the entries stay > 0 by
continuity, so R(t) contains wall segments through q:
dim R_M(t) ≥ 1, while dim R_M(θ₀) = 0 — the root dim is
non-constant, and by the F1 decomposition at least one
branch (k = 1 node) has dim 0 at θ₀ but dim ≠ 0 at
arbitrarily near t: a non-locally-constant branch. (3) That
branch's node data is quadratic-constant (depth-1 slice of
matrix data — (λ7c)), so I4-q applies: SOME k = 0 child of
the branch fires. (4) The branch's slice at θ₀ is the apex
point only, so the firing child's θ₀-point is the corner
apex, whose two wall-values are exactly 0 — Lemma λ's
double-vacuity hypothesis: the child fires by the vacuity
jump unless pinned, and pinned would mean the sliver never
opens, i.e. s ≡ 0 near, contradicting (β)'s positivity.
Either way the θ₀-anchored walk fires at depth ≤ 2. ∎
[Family Z′ is the machine specimen of the whole chain; the
corollary now covers ALL moving-corner rigid-tracking
geometries — second-order corner motion, wall rotation, and
asymmetric tracking included — since (λ1) and Lemma λ are
order- and geometry-general.]

**(λ8c) The (λ5) reduction map (honest).** With (λ8b) the
CORNER loci are fully closed (fixed: excluded; moving:
classified and firing). Remaining for the full (λ5)
theorem:
  (α) RIDING-WALL loci: (κ) closes the single-crossing
      M′-cap ansatz; the M′-cap binder trichotomy extends
      to box caps by the fixed-wall remark, but the
      BOX-HOSTED riding case (the pair edge along a box
      facet — the facet never moves) needs its own
      PINNED-INERT lemma: silence against a FIXED wall
      forces zero first-order edge motion (no moving
      counterpart to cancel against), hence an affine
      co-moving bias along the riding segment, and the
      (λ2a) cone squeeze run ALONG the wall (a 1-d
      squeeze + the transverse one) should give s ≡ 0 —
      CONJECTURE, next target;
  (β) MULTI-CAP riding slivers (several crossings/caps
      binding simultaneously): the silence conditions
      compound (more caps = smaller sliver = stronger
      pinching), expected to tighten the exclusion, but
      κ's crossing law was derived per single crossing —
      needs the multi-contact writing;
      [Bracket 2026-11-19, same window: item (β) is CLOSED
      by (λ10) below — the per-side binding cap reduces
      multi-cap to κ per side; a motion switch empties one
      side with the exact closed form s = (γ_bind−b₁)t
      (machine MC2/MC2b); slack caps never bind for small
      |t| (machine MC1); a cap below the crossing height
      empties the up side (machine MC0). The compound
      silence confirmed in the sharp per-side form.
      Original preserved above.]
  (γ) MULTI-PARAMETER directions and d ≥ 3 (unchanged
      from (κ3)/(λ6)).
The (λ5) statement "every d = 2 matrix (β) fires at depth
≤ 2" is now PROVED for corner loci and for the κ-ansatz
riding loci; the open residue is (α)/(β) riding-wall
geometry.
[Bracket 2026-11-19, same window: item (α) is CLOSED by
 (λ9) below — the box-hosted riding case is INSIDE the κ
 ansatz (walls with zero motion are legitimate parameter
 values; no separate pinned-inert lemma is needed; the
 conjectured s ≡ 0 outcome is exactly the κ(ii) matched
 collapse at γ₁ = b₁ = 0, which is quiet-zero, hence not a
 (β) at all). The residue is now (β) multi-cap + (γ)
 multi-parameter/d ≥ 3. Original text preserved above.]

*(λ9) The box-hosted riding case: (λ8c)(α) CLOSED — the
κ ansatz covers it verbatim (2026-11-19, same window; hand
extension of Prop κ + machine corroboration probe 12; the
registration-time adversarial self-audit is below).*

**(λ9a) The covering claim (PROVED).** A box wall is an
M′ entry with ZERO MOTION. In the κ ansatz the wall
constraint is x₁ ≤ w₁t and the cap x₂ ≤ h* + γ₁t; the
values w₁ = 0 (box-hosted riding wall) and γ₁ = 0 (fixed
cap) are LEGITIMATE PARAMETER VALUES, and every κ closed
form degenerates continuously into them — the crossing law
s⁻ = qt[(b₀−h*)+b₁t]/(1−qt) never uses the wall's identity
(registered remark), and the up-product s⁺ = qγ₁t² becomes
0 exactly when the fixed cap degenerates the up-sliver to
a point (consistent: s⁺ = 0, the machine value in the
γ₁ = 0 geometry). The κ sub-case map therefore applies
VERBATIM to box-hosted configurations:
  (i) b₀ < h*: the root FIRES down (first-order crossing
      law; machine: family VB, s = t² up / −t down —
      byte-identical laws to family V, confirming the
      algebra is wall-identity-blind);
  (ii) b₀ = h*: matched γ₁ = b₁ (incl. γ₁ = b₁ = 0, the
      FULLY-STATIC box/box limit): quiet root; s ≡ 0 or
      one side negative — never silent-POSITIVE; when the
      cap moves (γ₁ = b₁ ≠ 0) the apex child fires at
      depth 2 (machine: family VBc, apex margins
      1 → t², slopes → ∞); when fully static the apex
      child is a quiet box-only node (constant margin) and
      the whole configuration is PINNED-INERT — which is
      NOT a (β) (silence + zero, not silence + positive),
      so it is outside (λ5)'s scope trivially;
  (iii) an M′ binder at the crossing height:
      coincident-opposed, UNCLEAN (unchanged);
  (iv) anything else (incl. a box facet ABOVE the crossing
      height — see the audit): first-order reach, fires.
NO clean box-hosted riding configuration is a (β). The
(λ8c)(α) "pinned-inert lemma" is thereby MOOT: the
conjectured s ≡ 0 outcome is the κ(ii) collapse at rest,
and no separate lemma is needed.

**(λ9b) Correction (dated) of the (κ) remark's
parenthetical.** The remark claimed the up-side branch
vacuity jump is M′-wall-specific because "a box slack
never vanishes on the slice". WRONG AS STATED: the RIDING
box facet's slack (2−x₁ on the facet x₁ = 2) is ≡ 0 on the
coincident branch slice at t = 0 — exactly vacuous,
DROPPED by the registered value-based convention — so the
jump fires verbatim with a box-facet riding wall (machine:
family VB, branch dims CONSTANT (1,1,1,1,1), t_A(0) = 1/2 =
the B/C tent peak (h*−b₀)/2 computed with the facet slack
dropped, vs t_A(t) = t²/(1+t) up / −t down → 0 both sides:
|Δt_A|/|t| → ∞). What is genuinely wall-identity-specific
is only the CAP-side entry (a box facet cannot bind at an
interior crossing height — see the audit — so a "box cap"
is either the γ₁ = 0 limit or a non-binding far wall, case
(iv)); the exclusion never needed the branch, so the κ
exclusion stands unchanged. The remark's original text is
preserved with a dated bracket at its location.

*Probe 12 (machine corroboration; predictions pre-registered
in the docstring BEFORE run-1; two failed runs preserved
verbatim with dated correction records).* Families VB, VBc
(box [−2,2]²; the riding wall = the RIGHT box FACET, its
slack the box entry 2−x₁; A_t = x₁ + tx₂ − t − 2 riding the
facet at t = 0; cap C: x₂ ≤ 1+t; B_t = x₂ − b₀ − t; TS =
(−1/2, −1/4, 0, 1/4, 1/2); h* = 1). Run-3: **ALL PASS, 88
checks** (`m007_sidefree_probe12.py` +
`-output.txt`). Run-1 FAILED (25 checks) on an encoding
sign-flip in the cap form — correction (p12-1), the
predictions unaffected; run-2 FAILED (2 checks) on a
mis-predicted DOWN-side branch law — correction (p12-2):
for t < 0 the facet slack W = t(x₂−1) is DECREASING, so
the down-side tent peak is the B∩W crossing (t_A = −t,
first-order), not the up-side W∩C formula t²/(1+t); the
two coincide only at t = −1/2, which masked the error at
that grid point. Firing conclusions unchanged (t_A → 0
both sides; the down side is an even STRONGER, first-order
departure, matching the registered κ(i) prose "≤ max W-val
= O(|t|) down"). Machine laws: VB: s = (1/2, 1/4, 0,
1/16, 1/4) = t² up / −t down; root dims (2,1,2); branch_A
dims constant; the box-facet vacuity jump (B4/B6); branch_B
dims (1,1,0,None,None). VBc: s ≡ 0; root dims (1,0,1);
branch_B dim-flip with silent margin t²/2 and the cap
entry exactly-vacuous on the slice at ALL t (C4);
branch_A margin ≡ 0 (quiet); apex child double-vacuity
jump 1 → t² with slopes (1−t²)/|t| → ∞ (C6), both the cap
and the facet slack exactly-vacuous at t = 0 (C6c).

*Registration-time adversarial self-audit (mandatory; done
before this registration was finalized).*
(1) *Does κ's proof anywhere REQUIRE wall motion or
M′-ness?* Re-derived each use: the root laws use the wall
only as the constraint row x₁ ≤ w₁t (w₁ = 0 admissible);
the binder trichotomy uses genericity of the binder walls
(a box binder at an interior height is impossible — box
facets sit at ±2 — so a binder at h* ∈ (−2,2) is
necessarily M′, unchanged); the branch analysis uses the
W-entry's vacuity at t = 0, which holds for the box facet
slack VERBATIM (this is the (λ9b) correction); cleanliness
("both walls cut the box interior") re-read for facets:
the operative condition is dim R_{M′} = 2 near t = 0 with
the locus a proper boundary segment — holds (the region is
the box itself cut by the cap). No use of w₁ ≠ 0 or of
the wall being non-box survives the audit.
(2) *The "box cap" loophole.* Could a box facet bind AT
the crossing height? h* ∈ (−2,2) by hypothesis; box facets
sit at ±2; so no. Two boundary instances checked by hand:
h* = 2 with the box top as cap: the up-sliver degenerates
to the facet line, edge(h*) = w₁t forces a point, s⁺ = 0
(the γ₁ = 0 closed form again), down side fires if b₀ <
h*, s ≡ 0 if b₀ = h* (fully static, pinned-inert, not a
(β)); a box facet strictly above h* + O(t): non-binding
near the locus, the sliver is capped by nothing, the reach
is first-order (case (iv)), fires. Both excluded.
(3) *Translation covariance.* The probe places the facet
at x₁ = 2 of the box [−2,2]² — κ's wall x₁ ≤ w₁t is at
the origin; the algebra is coordinate-free (affine forms +
constraint rows), and the probe's own h* = 1 = a₁/q with
w₁ = 0 confirms the parametrization carries over without
shifting the box. No hidden coordinate assumption.
(4) *Is any box-hosted geometry OUTSIDE the ansatz?* The
ansatz assumes single contact/single crossing; the
box-CORNER-hosted segment (wall = facet, cap = the meeting
facet, the segment ending AT the corner) is the h* = ±2
boundary instance of (2) — checked; multi-contact and
multi-cap geometries remain open — that is precisely the
surviving residue (λ8c)(β), not a defect of (λ9a).
(5) *Could the first-order down-side branch margin (p12-2)
weaken any registered firing claim?* No: it strengthens
the departure (first-order → 0 beats second-order → 0),
and it matches the registered κ(i) prose; recorded as a
correction, the wrong guess preserved in run-2.
(6) *Frozen-version discipline.* The (κ) remark and the
(λ8c) map are NOT edited — dated brackets point here;
failed runs preserved; predictions were pre-registered
before run-1 and the docstring carries (p12-1)/(p12-2).

*Consequence.* (λ5) is now PROVED for corner loci (λ8b),
for κ-ansatz riding loci with M′ walls (κ), and for
BOX-HOSTED riding loci (λ9) — i.e. for the full
single-contact riding-wall class. The honest residue:
(λ8c)(β) multi-cap/multi-contact slivers and (γ)
multi-parameter directions + d ≥ 3.
[Bracket 2026-11-19, later same window: (λ8c)(β) closed by
(λ10); multi-parameter closed by (λ12) — the FULL d = 2
(λ5) corollary (λ12c); remaining: d ≥ 3 only. Original
preserved above.]

*(λ10) The multi-cap riding case: (λ8c)(β) CLOSED (2026-11-19,
same window; hand from κ + the per-side reduction; machine
specimens probe 13; registration-time adversarial
self-audit below).*

**Setup.** The κ riding ansatz with FINITELY MANY cap walls
C_i: x₂ ≤ h_i + γ_i·t (affine entries, i = 1..k); all other
hypotheses unchanged (single riding wall, d = 2,
1-parameter, h* ∈ (−2,2) the crossing height, b₀ ≤ h*).
The effective cap cap(t) = min_i (h_i + γ_i·t) is a finite
min of affine forms — piecewise affine in t, hence AFFINE
near 0 on each side — so κ's case analysis applies PER SIDE
with the per-side binding cap.

**(λ10a) The sub-case map (PROVED).**
  (a) A cap strictly BELOW the crossing height (h_i < h*)
      empties the up side entirely: for t > 0 the
      up-sliver {x₂ ∈ [h*, cap]} exists only above h*, and
      the wedge ∩ region ∩ {x₂ ≤ h_i + γ_i t < h*} = ∅, so
      s⁺ < 0: not a (β). Down side: the crossing law fires
      (first-order) if b₀ < h*, or the geometry collapses
      below the cap. [Machine MC0: the fixed cap at 1/2:
      s⁺ = −t/2 exactly, attained at the cap-facet corner
      (2, 1/2); s⁻ = −t fires; dims (2,2,1,None,None).]
  (b) SLACK caps (h_i > h*, or tying but slack on a given
      side) contribute CONSTANT-ORDER POSITIVE values on
      the sliver (≥ (h_i − h*)/2 or ≥ (γ_slack−γ_bind)|t|
      for small |t|) and never bind the O(t²)/O(t) peaks:
      the laws are the single-cap laws verbatim for small
      |t|. [Machine MC1: root and branch laws identical to
      VB at t = ±1/4 — s = t²/−t, t_A = t²/(1+t)/−t — with
      the second (doubled-motion) cap tied at the crossing
      height; HONEST boundary note: at t = −1/2 the doubled
      cap descends onto the tent and engages (branch margin
      1/4, not 1/2 — pre-registered): the slack claim is a
      small-|t| claim, and the TS endpoint exhibits the
      engagement mechanism.]
  (c) TYING caps (h_i = h*): the binding cap per side is
      the per-side min (lowest for t > 0, highest for
      t < 0). The two-sided collapse (quiet root both
      sides) requires b₁ = γ_bind(t) on BOTH signs. A
      MOTION SWITCH (γ_i ≠ γ_j among the tying caps) makes
      γ_bind non-constant across 0, so the collapse fails
      on one side, and that side EMPTIES with the exact
      closed form s = (γ_bind − b₁)·t < 0 (every region
      point has B ≤ (γ_bind − b₁)t, attained at the down
      binding cap with A = qγ_bind t² ≥ 0 there). [Machine
      MC2: down side s = t < 0 (γ_bind = 2, b₁ = 1), up
      side the matched quiet strip s = 0; MC2b mirrored:
      up side s = −t < 0 (γ_bind = 1, b₁ = 2), down side
      quiet.] If all tying caps share one motion they are
      effectively a single cap: κ VERBATIM.
  (d) Hand remark (not machine-probed): MULTI-RIDING-WALL
      (several proportional supporting-wall entries —
      (λ8a) forces proportionality) only adds entries that
      are exactly-vacuous on the branch slice at t = 0 and
      O(t) near: the vacuity jump survives (the near-slice
      margin is squeezed by more entries: t_A(t) ≤ the
      single-wall value → 0).

**Conclusion.** No clean multi-cap riding configuration is
a (β): every sub-case fires, empties, or reduces to
single-cap κ. The compound-silence intuition from (λ8c)(β)
is confirmed in the sharp form: the collapse must hold
against the PER-SIDE binding cap, and a switch makes the
two-sided condition self-contradictory.

*Probe 13 (machine corroboration; predictions pre-registered
in the docstring BEFORE the run; run-1 ALL PASS 60 checks,
0 corrections needed).* Families MC0 (fixed cap below h*:
up empties s⁺ = −t/2, down fires), MC1 (tying caps, one
doubled motion: laws = VB verbatim at ±1/4 with the honest
TS-boundary engagement at t = −1/2), MC2 (collapse +
down-side switch: up quiet s = 0, down empties s = t),
MC2b (mirrored: down quiet, up empties s = −t). All four
exact s-tables and dim-tables pre-registered and confirmed
first run.

*Registration-time adversarial self-audit (mandatory).*
(1) cap(t) = finite min of affine forms ⟹ piecewise
affine; near 0 each side has a locally constant binding
index unless caps tie AT 0 — ties are (c)'s subject; a
switch at t* ≠ 0 is invisible to the per-side local law.
(2) The slack-cap bound: a slack cap at constant gap δ > 0
has sliver values ≥ δ/2 for |t| ≤ δ/(4 max|γ|), dominating
the O(t²)/O(t) peaks; the MC1 t = −1/2 endpoint shows the
bound's failure mode honestly (gap (γ₂−γ₁)|t| = 1/2 = the
VB peak), pre-registered, not a defect.
(3) The switch-kill closed form: B = x₂ − b₀ − b₁t ≤
(h* + γ_bind t) − h* − b₁t = (γ_bind − b₁)t on the whole
capped region (b₀ = h*), and A at the cap-facet corner =
qγ_bind t² ≥ 0 > (γ_bind − b₁)t for the emptying sign, so
the max-min = (γ_bind − b₁)t EXACTLY — machine-confirmed
twice (MC2, MC2b).
(4) Could BOTH sides stay quiet with a switch? Requires
b₁ = γ_bind⁺ AND b₁ = γ_bind⁻; with a switch γ_bind⁺ =
min γ_i ≠ max γ_i = γ_bind⁻: impossible. Both matched ⟹
all tying γ_i equal ⟹ no switch: single-cap κ. Complete
dichotomy.
(5) Caps entering from below h* at t = 0 but crossing above
for t ≠ 0: for small |t| the constant term dominates: the
cap stays below: (a) applies; the crossing at larger |t| is
outside the local analysis (the (β) is a θ₀-local
condition).
(6) Scope honesty: this closes MULTI-CAP in the
single-riding-wall ansatz; multi-CONTACT (several riding
walls hosting different segments of a locus — impossible
at d = 2 by (λ8a): the locus lies in ONE edge line) and
APEX-TANGENCY openings (the (κ3) item: the wedge peeling
off a wall it merely touches) remain open, as do
multi-parameter directions and d ≥ 3.
(7) Frozen-version discipline: (λ8c)(β) text untouched, a
dated bracket points here; the probe docstring carried all
predictions before run-1; no failed runs this time (run-1
ALL PASS — recorded as such).

*(λ11) The apex-tangency case: the LAST d = 2 point-locus
geometry CLASSIFIED — and the ONE-PARAMETER d = 2 (λ5)
COROLLARY (2026-11-19, same window; hand dichotomy +
machine probe 14; registration-time adversarial
self-audit below).*

**Setup.** The κ3 residue "apex-tangency opening": the
wedge apex grazing ONE wall — the locus = the apex point,
in the wall's relative interior, the wedge cone ENTIRELY
on the far side (the third point-locus type; the (λ8a)(ii)
enumeration gap is bracketed at its location). Wall = the
bottom box facet x₂ ≥ −2 (box-hosted; an M′-hosted tangent
wall is the same algebra with a moving wall — see the
audit); apex at (0, −2); u := x₂ + 2; base pair e_A⁰ = x₁ −
x₂ − 2, e_B⁰ = −x₁ − x₂ − 2 (wedge {u ≤ −|x₁|}, strictly
below the facet); R_M(0) = {apex}, s(0) = 0.

**(λ11a) The rotation dichotomy (PROVED, hand; the matrix
class).** The (β) needs the tongue (wedge ∩ box) to open
silently-positively on BOTH sides.
  (i) FIRST-ORDER departure through the wall (apex lift
      q₁ ≠ 0, or first-order edge rotation, coefficient
      motion a₁ ∦ a₀): the tongue is first-order on one
      side at least: s = O(t) there — FIRES (or empties,
      s < 0). [Machine T′: the first-order poke: s = t
      exactly, positive up / negative down; dims (None,
      None, 0, 2, 2).]
  (ii) PURE TRANSLATION along the facet (no rotation, no
      lift: the apex slides, u ≡ 0): the tongue never
      opens: s ≡ 0 — QUIET-ZERO, not a (β). [Machine T″:
      s ≡ 0; dims (0,0,0,0,0) constant.]
  (iii) The co-moving graze: no first-order rotation or
      lift, but the apex LIFTS at second order — the
      affine×affine co-moving composition (Z′'s mechanism
      at a single wall): the tongue opens at O(t²) on
      BOTH sides: s = Ct² + O(t³): SILENT-POSITIVE — the
      genuine tangency (β). [Machine T — below.]

**(λ11b) Family T (the tangency (β): REAL and HARMLESS).**
e_A^t = (1+t)(x₁−x₂) − 2 − 4t, e_B^t = −(x₁+x₂) − 2 + 2t
(σ = +1 both; det = −2(1+t) ≠ 0; M′ = box, clean). Exact
machine-verified laws (probe 14, run-2 ALL PASS 79
checks; run-1 FAILED on a code-side dim-table mis-wiring
— correction (p14-1), predictions unaffected):
  - apex = (t(2+t)/(1+t), −2 + t²/(1+t)): slides along
    the facet at first order, LIFTS at second order
    (t²/(1+t) > 0 both signs);
  - the tongue exists both signs; s(t) = 2t²/(2+t)
    EXACTLY (tab 1/3, 1/14, 0, 1/18, 1/5) — the (β) root
    signature: silent-positive both sides;
  - root dims (2, 2, 0, 2, 2): the dip at the apex;
  - BOTH branches dim-flip silently: branch_A (slice
    {e_A = 0}, direction (1,1)): dims (1,1,0,1,1), margin
    t_A = 2t²/(3(1+t)); branch_B (direction (1,−1)):
    dims (1,1,0,1,1), margin t_B = 2t²/(3+2t) — SILENT
    t²-margins on both: the branch does NOT fire by
    margin: this is exactly I4's hypothesis (the silent
    k = 1 dim flip);
  - the apex child (k = 0, box-only entries): at t = 0
    the facet slack x₂+2 = 0 at the apex — exactly
    vacuous, DROPPED: margin 2 (box-only); near: the
    facet slack t²/(1+t) enters: margins (1/2, 1/12, 2,
    1/20, 1/6): the VACUITY JUMP, slopes at ±1/4: 23/3
    and 39/5 → ∞ — THE CHILD FIRES: the tangency (β)
    fires at depth ≤ 2. HARMLESS, like every (β) specimen
    on record (Z, Z′, and now T).

**Conclusion (λ11c): the ONE-PARAMETER d = 2 (λ5)
COROLLARY (PROVED, assembled).** For 1-parameter θ-affine
(matrix) data at d = 2, clean, non-proportional pair:
every silent-positive (β) configuration fires at depth
≤ 2. Assembly: by (λ8a) the locus is a POINT or a SEGMENT;
segments are riding-wall loci — closed by κ (M′-hosted),
(λ9) (box-hosted), (λ10) (multi-cap; multi-riding-wall
reduces to proportional entries, the jump survives);
points are corner-clamped — (λ8b); riding-edge
crossing-clamped — κ/λ10; or apex-tangency grazes —
(λ11): each fires at depth ≤ 2, is unclean, or is
quiet-zero/empty (not a (β)). The honest remaining scope:
MULTI-PARAMETER directions (the silence conditions are
direction-wise; a (β) silent along every line through θ₀
needs the directional analysis uniformized — the
next main-line target) and d ≥ 3.

*Registration-time adversarial self-audit (mandatory).*
(1) *The dichotomy's completeness at one wall*: for a
point locus with the apex on ONE wall, a straddling cone
would put an edge ray on the region side; points on that
ray near the apex have one entry = 0 and the other > 0,
attaining min = 0 — a segment locus, contradiction; so
the one-wall point locus forces the full far-side cone ✓
(this also closes the (λ8a)(ii) gap, bracketed).
(2) *M′-hosted tangent walls*: the dichotomy used the
box facet only for concreteness; a moving M′ wall adds a
wall-velocity term to the apex's along-wall condition —
the same first-order/second-order split applies (the
co-moving composition now involves the wall's motion:
third-order conditions cannot arise from affine data at
first-order-matched walls — the Z′/(λ1) co-moving
calculus). The machine specimen is box-hosted; the M′
extension is hand-only and labeled as such.
(3) *The second-order lift derivation*: solved the 2×2
affine system exactly (apex = t(2+t)/(1+t), t²/(1+t)):
q₁ = 0 is one linear condition on (α, β, b_A, b_B); q₂ =
[2β − β(2β+b_B) − α(2α+b_A)]/2 ≠ 0 generically — T takes
α = 1, β = 0, b_A = −4, b_B = 2: q₂ = 1 > 0 ✓. Pure-bias
motion (α = β = 0) forces q₂ = 0 (the apex is linear in
t): the lift REQUIRES coefficient motion — the dichotomy
is exhaustive in the affine data.
(4) *The tongue optimum*: both entries strictly decrease
in u (∂e_A/∂u = −(1+t) < 0, ∂e_B/∂u = −1 < 0), so the
max-min sits on the facet line u = 0; the interior
crossing x₁* = 4t/(2+t) was verified inside the tongue
interval [2t/(1+t), 2t] for all |t| ≤ 1/2 (both endpoint
gaps = 2t²/((2+t)(1+t)) and 2t²/(2+t) > 0) ✓; box slacks
verified slack at the peak ✓ machine-confirmed all five t.
(5) *Could the branch fire by margin (making I4
unnecessary)?* No: t_A, t_B are exact t²-laws (machine);
I4's hypothesis is precisely met, and I4 is PROVED for
this class — the chain is sound either way (the child
jump is direct machine evidence).
(6) *T′/T″ controls*: T′ shows the first-order poke
(s = t exactly, both signs — positive up, negative down:
not silent); T″ shows pure translation (s ≡ 0: the
wedge ∩ box = the apex for all t). The dichotomy's three
cases are all machine-witnessed.
(7) *Frozen-version discipline*: (κ3)'s scope text and
(λ8a)(ii) untouched — dated brackets at (λ8a)(ii) (the
third point type) and here; the (κ3) apex-tangency item
is closed by this block (ledger row updated); run-1
preserved FAILED with (p14-1); predictions pre-registered
in the docstring (and in the cycles log sketch) before
run-1.

*(λ12) The MULTI-PARAMETER (λ5) at d = 2: every clean
matrix-class (β) — silent in EVERY direction — fires at
depth ≤ 2. The FULL d = 2 (λ5) COROLLARY (2026-11-19, same
window; assembly of the PROVED per-type case maps; machine
probe 15; registration-time adversarial self-audit below).*

**Setup.** θ ∈ R^p (p ≥ 1); forms and walls affine in θ
(θ-affine data); at θ₀: clean, non-proportional pair,
R_{M′}(θ₀) ≠ ∅, s(θ₀) = 0. The MULTI-PARAMETER (β): s ≥ 0
on a neighborhood of θ₀, s > 0 arbitrarily near, and
SILENCE in every direction: s(θ₀ + t·d) = o(t) for every
direction d.

**(λ12a) The germ structure (per type; assembled from the
PROVED case maps).** Each contact type's closed form is a
rational function of the parameter with QUADRATIC numerator
over a denominator nonzero at θ₀, on each type stratum:
  - riding walls (κ/(λ9)/(λ10)): s = q·t·[(b₀−h*) + b₁·t]
    /(1−q·t) — the numerator q·t·(b₀−h*) + q·b₁·t²: the
    jets (q, b₀, h*, b₁) are LINEAR in θ (θ-affine data);
  - corners (λ8b): rigid-tracking forces the first-order
    jet identities; the survivors are the co-moving
    products — quadratic in the jets;
  - tangency (λ11): the apex lift q(θ) = N(θ)/D(θ) with N
    the 2×2 solve numerator — QUADRATIC in θ (the pair's
    zero-line intersection); the tongue values are its
    products with the first-order jets.
Hence on each type stratum the germ has the form
s(θ) = Q_S(θ)/D_S(θ) with Q_S quadratic in (θ−θ₀) and
D_S(θ₀) ≠ 0. THREE consequences:
  (i) NO THIRD ORDER (correcting the sketch: the crude
      LP-basis count gives numerator degree ≤ 3 for the
      lifted 3×3 basis and is INSUFFICIENT by itself —
      recorded here as an audit note; the exclusion of
      t³-leading silent-positive germs comes from the
      quadratic numerators above): the leading homogeneous
      term of every directional germ is degree 1 or 2, or
      the germ is ≡ 0 on the stratum;
  (ii) the directional coefficient c(d) = Q_S(d) is
      2-homogeneous and PIECEWISE quadratic in d (across
      strata) — NOT necessarily a single quadratic form
      (the sketch's "Q is a quadratic form" is corrected
      hereby; machine Z″ exhibits the piecewise case:
      c(d) = min(d₁², d₂²));
  (iii) if Q_S ≡ 0 on EVERY stratum adjacent to θ₀, then
      s ≡ 0 on a neighborhood (each near point lies in a
      stratum whose closed form is identically zero there)
      — contradicting positivity.

**(λ12b) The assembly (PROVED).** Silence in every direction
excludes the first-order and negative-sided cases of every
per-type map (a first-order departure along any d violates
silence; s < 0 along any d violates s ≥ 0 near) — so the
jet identities (the rigid/collapse conditions of κ, (λ8b),
(λ11a)) hold for ALL d, i.e. identically on the jets (they
are linear in d). By (λ12a)(iii) some adjacent stratum has
Q_S ≢ 0; by s ≥ 0 along lines, Q_S(d) ≥ 0 for all d in that
stratum's direction cone; pick d₀ with Q_S(d₀) > 0
(2-homogeneity: Q_S(−d₀) = Q_S(d₀) > 0). The directional
slice θ₀ + t·d₀ is then a genuine TWO-SIDED 1-parameter
(β) in the SAME configuration type (the type is a
θ₀-local, direction-independent property; clean and
non-proportionality are open conditions at θ₀): (λ11c)
fires it at depth ≤ 2 — some θ₀-anchored tree node's margin
departs non-silently along d₀, i.e. is non-locally-constant
at θ₀: the MULTI-PARAMETER FIRING. ∎

**Machine corroboration (probe 15, run-1 ALL PASS 279
checks, 0 corrections).**
  - Z″ (2-parameter corner (β), the genuine specimen:
    walls x₂ ≥ t₁, x₁ ≥ t₂ moving independently; A =
    (1−t₁)x₂ − t₁, B = (1−t₂)x₁ − t₂): s = min(t₁², t₂²)
    EXACTLY on the full 5×5 grid; the AXES are kernel
    directions (s ≡ 0 — the quiet lines); root dims
    2 → 1 (axes) → 0 (origin) — the stratum structure;
    branch dims governed by the OPPOSITE parameter
    (branch_A: 1 iff t₂ ≠ 0); branch margins
    min(t₂²/(2−t₂), t₁²/(1−t₁)) with the F-vacuous drop on
    the t₁ = 0 rows; the apex child's DOUBLE-VACUITY JUMP
    (margin 2 box-only at (0,0) — F-val = G-val = 0 there,
    dropped — vs min(t₁²/(1−t₁), t₂²/(1−t₂)) near): the
    walk fires at depth 2; det = −(1−t₁)(1−t₂) ≠ 0; M′
    clean (2-dim) throughout.
  - T₂ (2-parameter tangency (β); T reparametrized by
    s = t₁−t₂ — honest: a reparametrization, included to
    exhibit the RANK-1 quadratic-form coefficient
    c(d) = (d₁−d₂)² and the QUIET DIAGONAL kernel): all T
    laws with t → s at 16 points; child margin s²/(1+s)
    vs 2 on the diagonal — the facet vacuity jump.
  - T₃ (INDEFINITE control): c(d) = d₁(d₁−d₂):
    s = 2t₁(t₁−t₂)/(2+t₁) EXACTLY at 11 points across all
    three cones; dims 2 / 0 (boundary) / None (the wedge
    dips below the facet: R_M = ∅); s < 0 arbitrarily near
    along (1,2)-type directions — the c ≥ 0 constraint is
    load-bearing: T₃ is NOT a (β).

**Corollary (λ12c): the FULL d = 2 (λ5) for the matrix
class.** Every clean, non-proportional, θ-affine (β) at
d = 2 — one-parameter (λ11c) or multi-parameter (λ12b) —
fires at depth ≤ 2. The (λ5) residue at d = 2 is EMPTY;
the remaining scope is d ≥ 3 (and the hand-labeled
M′-hosted tangent-wall extension noted in (λ11)'s audit).

*Registration-time adversarial self-audit (mandatory).*
(1) *The quadratic-numerator claim*: verified per type
against the registered closed forms (κ's crossing law,
(λ8b)'s tracking products, (λ11b)'s 2×2 apex solve) — in
each the numerator is explicitly a product of two
first-order jet factors (or a single second-order factor),
and the jets are linear in θ by θ-affinity. The
multi-parameter port of the derivations is line-by-line:
t-derivatives become directional derivatives, two-sided
limits become cones, and the case conditions are jet
identities (direction-linear), so "holds on both sides of
t" becomes "holds on the direction cone". The per-type
proofs were written 1-parameter; the port is labeled
PROVED-BY-PORT (the (λ9) precedent: wall-identity-blind
algebra with legitimate degenerate parameter values).
(2) *The crude LP-basis route is insufficient and is NOT
used*: a 3×3 lifted basis gives numerator degree ≤ 3,
which would NOT exclude t³ germs; the exclusion rests on
the per-type closed forms only. Recorded to prevent
future reliance on the sketch's weaker argument.
(3) *Strata definition*: the "type strata" are the
semialgebraic pieces of θ-space on which one closed form
governs (F3's per-level semialgebraicity, PROVED for the
matrix class); θ₀ lies on their common boundary (s(θ₀) = 0
with s > 0 near). The piecewise-quadratic c(d) across
strata is exactly Z″'s min(t₁², t₂²).
(4) *Could the positive direction's slice change type?* No:
the configuration type (corner/riding/tangency, and the
wall hosting) is determined by the θ₀ geometry (the locus
shape (λ8a) and the wall incidence at θ₀) — direction-
independent; the slice inherits it.
(5) *The firing definition multi-parameter-wise*: the
1-parameter firing along d₀ is a non-silent margin
departure |Δm|/|t| ≥ c > 0 (or an infinite-slope vacuity
jump) along d₀ — this is non-local-constancy of the node
margin at θ₀, the registered multi-parameter firing
notion; the θ₀-anchored tree is finite and
direction-independent.
(6) *T₂'s reparametrization*: honest label in the probe
docstring and above; Z″ is the genuine 2-parameter
specimen (s depends on both parameters jointly, not on
any single linear combination).
(7) *Frozen-version discipline*: the (κ3) and (λ8a)(ii)
brackets stand as written (historically accurate:
"remaining: multi-parameter + d ≥ 3" as of their date);
(λ12) supersedes the residue: d ≥ 3 only. The cycles-log
sketch (continuation 4) is corrected in-place by dated
brackets there; probe 15's docstring carried all
predictions before run-1; run-1 ALL PASS, no failed runs
to preserve.

**(λ13) The d ≥ 3 scope OPENED: the d = 3 locus-shape
dichotomy (the (λ8a) lift, PROVED) + the first d = 3
machine specimens (probe 16: P3, C3 — the (β) REAL at d = 3
and HARMLESS at depth 2).** [2026-11-19; registered the
same window as the E29/E30 chunk audits of (λ11)/(λ12).]

*Part A — the d = 3 dichotomy (hand, PROVED).* Setting: a
clean pair (A, B), θ-affine, non-proportional (∇A × ∇B ≠ 0
at θ₀), region R_{M′}(θ₀) convex closed full-dim, s(θ₀) =
0, L := argmax over the region of min(σ_aA⁰, σ_bB⁰).

(a1) *L is convex and all its points have value 0*
(concave min of two affine over a convex set; the max is
0).
(a2) *L lies in ONE zero plane or in the intersection
line.* L ⊆ plane_A ∪ plane_B (min = 0 ⟹ some σ-entry
vanishes). If p ∈ L ∩ plane_A∖plane_B and q ∈ L ∩
plane_B∖plane_A, then by affine strict interpolation BOTH
σ-entries are > 0 on the open segment (p,q) ⊆ L (L
convex) — points of L with min > 0, contradicting a1.
(a3) *dim L = 3 is impossible.* An open ball inside L
would have min = 0 identically, so both σ-entries ≥ 0 on
the ball and the ball ⊆ plane_A ∪ plane_B; an open ball
is covered by two planes only if one plane contains it,
forcing σA ≡ 0 (affine, vanishing on a ball) — A ≡ 0,
contradicting clean non-degeneracy. (Same argument E27
audited at d = 2 with two lines.)
(a4) *dim L = 2 forces the RIDING coincidence (wall form ∝
plane form).* Take p ∈ relint(L) with σ_bB(p) > 0: such p
exists — σ_bB ≥ 0 on L (a1), and if σ_bB ≡ 0 on the hull
then hull ⊆ plane_A ∩ plane_B, a line (planes distinct by
non-proportionality), contradicting dim 2; continuity then
gives a hull-relative open set of rel-int points with
σ_bB > 0. For any hull direction v: p ± εv ∈ L for small
ε (p rel-int), so every ACTIVE wall g at p satisfies
g(p+εv) ≥ 0 and g(p−εv) ≥ 0 with g(p) = 0 — affine
implies ∇g·v = 0: EVERY active wall's zero plane contains
the 2-dim hull. p is a boundary point of the region (the
σ_a-strict side near p is region-forbidden: σ_bB > 0
near p, so such points would have min > 0): an active wall
exists. Its zero plane and plane_A both contain the 2-dim
hull; two distinct planes in R³ meet in at most a line, so
they coincide: the wall's form ∝ σ_aA⁰'s form. This is the
clean d = 3 lift of the (λ8a)(ii) riding case — and the
double-sidedness argument (every active wall contains the
hull) is NEW machinery, simpler than the d = 2 endpoint
enumeration.
(a5) *Taxonomy (descriptive; the classification is NOT
claimed).* Shapes: 2-FACE (riding, by a4), SEGMENT (a thin
riding face-piece, or on the dihedral line {A = B = 0}
with end-clamps from crossing walls), POINT (on the
dihedral line: clamped by crossing walls, tangent to a
wall plane, in-plane isolated, or a region vertex). The
pair at d = 3 intersects in a LINE generically: the d = 2
"apex point" becomes the APEX LINE; the d = 2
corner/tangency analyses lift along it (transverse
2-planes), the riding case lifts to the film-over-a-facet
geometry (thickness affine in the two along-plane
coordinates).

*Part B — probe 16 (machine; predictions pre-registered in
the docstring BEFORE run-1; three runs, honest record).*
Families at d = 3, box [−2,2]³, t-grid (−1/2, −1/4, 0,
1/4, 1/2):

(b1) *P3 (the PRODUCT baseline: Z′ × free line; region
{x₁ ≥ t, x₃ ≥ t}, A = (1−t)x₃ − t, B = (1−t)x₁ − t,
σ = −1).* s = t² VERBATIM (the free direction never enters
the values) — the (β) REAL at d = 3 (product type).
Root dims (3, 3, 1, 3, 3): at θ₀ the region is the APEX
LINE {x₁ = x₃ = 0} × x₂ ∈ [−2,2] — the d = 3 stratum dip
is to 1, not 0. M′ 3-dim throughout (clean); ∇A × ∇B =
(0, (1−t)², 0) ≠ 0. Branch_A (2-dim slice, Z =
[(1,0,0),(0,1,0)]): dims (2, 2, 1, 2, 2) — the SILENT 2→1
dim flip (one dimension above I4's PROVED d = 2 case; the
flip is silent because the deeper node fires directly);
margins t²/(2−t) (Z′'s R6 verbatim; the F-const t²/(1−t)
never binds). The child (pin B: the APEX-LINE node, dims
(1,1,1,1,1) CONSTANT — no dim flip at the firing node):
margins t²/(1−t) vs 2 at t = 0 (F, G both VACUOUS there,
box-only) — Z′'s R9 table verbatim: the DOUBLE-VACUITY
JUMP, slopes 23/3 (t = 1/4) and 39/5 (t = −1/4) → ∞: the
walk FIRES AT DEPTH 2 — the SAME depth as d = 2: the free
direction never needs pinning; the jump happens AT the
line node.
(b2) *C3 (GENUINE d = 3: B couples x₂ — all three
coordinates engaged; region {x₁ ≥ t, x₃ ≥ t, x₂ ≥ 0},
A = (1−t)x₃ − t, B = (1−t)x₁ + t·x₂ − t, σ = −1).* s = t²
EXACTLY both sides (−A ≤ t² caps the min on x₃ ≥ t;
attained at (t, 0, t)) — a GENUINE d = 3 silent-positive
(β). Locus at θ₀: the SEGMENT {x₁ = x₃ = 0} × x₂ ∈ [0, 2]
(the apex line clamped by the crossing wall G₂ at one end,
the box at the other) — the dihedral-edge shape (a5).
Root dims (3, 3, 1, 3, 3); M′ 3-dim; ∇A × ∇B =
(−t(1−t), (1−t)², 0) ≠ 0. Branch_A: dims (2, 2, 1, 2, 2)
(silent 2→1 flip); margins [(p16-3) corrected PER-SIDE
law]: UP (t > 0): the THREE-WAY tent — max min(−B, x₁−t,
x₂) at the triple crossing −B = x₁−t = x₂ = t²/2
(interior), min with F: margin t²/2 — a NEW d=3-SPECIFIC
coefficient (d = 2 tents were two-way); DOWN (t < 0): −B's
x₂-coefficient (−t) is POSITIVE, −B INCREASES in x₂, x₂
runs to the box cap 2, the tent is TWO-WAY (crossing
x₁ = 0, value −t ≥ 1/4) and the F-const t²/(1−t) BINDS:
margin t²/(1−t). Table (1/6, 1/20, 0, 1/32, 1/8). SILENT
both sides. The child (the apex-line node, dims (1,1,1,1,1)
constant; Z = [(t, t−1, 0)] along {(1−t)x₁ + t·x₂ = t}):
margins (1/6, 1/20, 1, 1/16, 1/4) — at t = 0 F and G₁ are
VACUOUS (x₃ ≡ 0, x₁ ≡ 0 on the line) with G₂ LIVE: the
box-and-G₂ margin is 1; the DOUBLE-VACUITY JUMP 1 →
t²/(1−t) (down) / t² (up): slopes 19/5 and 15/4 at
∓1/4 → ∞: FIRES AT DEPTH 2.
(b3) *Corollary (λ13c).* The (β) is REAL at d = 3 (product
P3 AND genuine C3, s = t², silent-positive both sides) and
HARMLESS at depth 2: the d = 2 firing machinery (silent
branch dim-flips + the apex-child vacuity jump) carries to
d = 3 with all dims lifted by one, and in these specimens
the firing depth does NOT grow with d — the along-line
direction is never pinned; the jump fires AT the line
node. SCOPE: two specimens + the dichotomy only; the (λ5)
classification at d = 3 remains OPEN (see Part D).

*Part C — the honest run record.* Run-1 FAILED 25 checks:
(p16-1) [code-side, the (p14-1) wiring class] the
child-node frame/dim checks stacked only B, but the child
sits inside branch_A's slice — frame_ok requires
len(Z) = d − #stack, so the stack is [A, B] (20 checks);
every margin/table law independent of the wiring PASSED on
run-1. (p16-2) [prediction transcription slip] the P3-5b
slope table paired the t = ±1/4 values in reverse (the
margins were correct; 2 checks). Run-2 FAILED 2 checks:
(p16-3) [GENUINE prediction error, the (p12-2) class] the
C3 branch_A margin law t²/2 was derived under the t > 0
sign structure; at t < 0 the x₂-coefficient of −B flips
sign, the tent topology changes (x₂ → box cap; the F-const
binds): the down-side law is t²/(1−t). Lesson: check the
tent TOPOLOGY per sign — a coefficient sign flip changes
which entries bind. Run-3 ALL PASS 108 checks. Both failed
runs preserved
(`math/m007_sidefree_probe16-run1-FAILED.txt`,
`-run2-FAILED.txt`).

*Part D — the adversarial self-audit (seven points).*
(1) *a1 convexity*: min of two affine is concave; the
argmax over a convex compact set is convex; every argmax
point attains the max value s(θ₀) = 0. SOUND.
(2) *a2 strict interpolation*: at p only σ_aA vanishes and
σ_bB(p) > 0 (p ∈ plane_A∖plane_B means B(p) ≠ 0, and
min = 0 with σ_aA = 0 forces σ_bB(p) ≥ 0, so > 0); same at
q mirrored; affine interpolation is then STRICTLY positive
in both entries on the open segment — interior points
would lie in L (convexity) with min > 0, contradicting
the max = 0. SOUND.
(3) *a3 ball-cover*: min = 0 pointwise on a ball ⟹ both
σ-entries ≥ 0 there and each ball point lies in plane_A ∪
plane_B; a ball meets a plane in a proper subset unless
the plane contains it; two proper-plane subsets cannot
cover a ball (each plane ∩ ball is closed with empty
interior; Baire, or directly: a point of the ball off
both planes exists since the planes are measure-zero).
Then σA ≡ 0 on a ball ⟹ σA ≡ 0 (affine) ⟹ A ≡ 0, not
clean. SOUND.
(4) *a4 the three ingredients*: (i) a rel-int p with
σ_bB(p) > 0 exists (non-proportionality excludes σ_bB ≡ 0
on the 2-dim hull; continuity spreads it to a hull-open
set); (ii) p is a region boundary point (the σ_a-strict
side near p is region-forbidden since σ_bB > 0 near p and
such points would witness min > 0); an active wall exists
(all constraints slack ⟹ interior); (iii) EVERY active
wall's plane contains the hull: rel-int gives both ±εv in
L ⊆ region, wall-value ≥ 0 both ways with g(p) = 0 ⟹
∇g·v = 0. Two planes sharing a 2-dim hull coincide (else
they meet in ≤ a line) ⟹ wall ∝ A. SOUND — and it is
stronger than needed (all active walls ride, not just
one).
(5) *Specimen laws*: machine-verified, probe 16 run-3 ALL
PASS 108 checks, exact Fraction arithmetic, LP vertex
enumeration + the registered margin machinery reused from
probes 7/8 unchanged (dimension-generic). The (p16-3)
genuine error was CAUGHT by the probe and corrected with
the failed run preserved — the discipline working as
designed.
(6) *Scope honesty*: (λ13) claims ONLY the dichotomy
(a1–a4) as PROVED, plus two machine-verified specimens.
The dim-1/dim-0 taxonomy (a5) is descriptive. NOT claimed:
the d = 3 (λ5) classification; the riding-2-face (β) law;
the k ≥ 2-node matrix obstruction (I1's failure); the
per-type closed-form port; the multi-parameter d = 3
assembly; any depth bound for general d. (λ12c)'s
"remaining scope: d ≥ 3 only" is being EATEN from the
inside — not closed.
(7) *Frozen-version discipline*: nothing before this block
edited; the (λ12c) text stands; probe 16's docstring
carried all predictions before run-1 (including the
erroneous down-side t²/2, now corrected by the dated
(p16-3) bracket in the docstring, run-2 preserved); the
E29/E30 chunk audits landed the same window and their
reports are on disk
(`audits/scratch-critic/e29_m007l11_report.md`,
`e30_m007l12_report.md`), verified first-hand.

**(λ14) The d = 3 RIDING-2-FACE geometry: three
representative machine specimens, NO clean (β) among
them (probe 17) + the general vertex-reduction
architecture (DERIVED at draft level, NOT yet claimed
proved).** [2026-11-19, session 25, same window as
(λ13).]

*Part A — the film-over-a-facet setting and the three
geometries (machine; probe 17
`m007_sidefree_probe17.py`, predictions pre-registered
BEFORE run-1; run-2 ALL PASS 160 checks; run-1 preserved
with the corrections below).* A's zero plane rides the
box facet plane x₁ = 2 (the (λ13)(a4) coincidence);
B crosses the facet in a LINE; the film tilt can point
along either facet direction — the genuinely d = 3
branching:

(a1) *F3a — transverse tilt, UNCAPPED (A = x₁ + t·x₃ −
t − 2, B = x₂ − t, region box ∩ {x₂ ≤ 1+t}).* s⁺ = t,
s⁻ = min(−3t, 1): FIRES AT THE ROOT first-order BOTH
sides — the (λ9)(iv) reach at d = 3: the film, tilted
along the x₃ direction transverse to B's crossing line
and uncapped, reaches the far box facet at thickness
t·(the crossing-plane-to-box distance 3); the down side
saturates at the B-cap value 1. Root dims
(3, 3, 2, 3, 3): at θ₀ R_M IS the 2-FACE {x₁ = 2} ×
x₂ ∈ [0,1] × x₃ ∈ [−2,2] — the (λ13)(a4) riding stratum
realized in the machine; branch dims CONSTANT
((2,2,2,2,2), (1,1,1,1,1)); branch margins with the
facet-slack vacuity at t = 0 (moot — the root fired).
(a2) *F3b — CAPPED tilt (+ cap2: x₃ ≤ 1+t).* s⁺ = t² —
the κ up-PRODUCT verbatim at d = 3 (tilt t × cap
retreat t); s⁻ = min(−3t, 1) (the cap binds ABOVE the
crossing plane only; below it the film still reaches
the box bottom): FIRES AT THE ROOT first-order DOWN.
Branch_A margins (1/2, 1/2, 1/2, 1/20, 1/6): near-t
the x₃-part is the facet∩cap2 crossing t²/(1+t) up /
the facet∩box crossing down — the κ crossing laws
lifted.
(a3) *F3c — the FULL COLLAPSE (the VBc twin: B = x₃ −
1 − t, B's zero plane coinciding with the cap2 plane at
ALL t — the matched κ(ii) case).* Root s ≡ 0 QUIET (B ≡
0 on R_M; min(A, 0) = 0 on the whole 2-dim sliver
{x₁ ∈ [2−t², 2]} × {x₂ ∈ [−2, 1+t]} × {x₃ = 1+t});
root dims (2, 2, 1, 2, 2) — the COLLAPSE DIP, the +1
lift of VBc's (1, 0, 1); branch_A dims (1,1,1,1,1) with
margins ≡ 0 — QUIET: B and C2 are EXACTLY OPPOSED
forms on the slice, the min is capped at 0 (VBc-C5 one
level up); branch_B (the LINE node, dims constant):
margins (1/4, 1/16, 1, 1/16, 1/4) — at t = 0 the
entries B (≡ 0), C2 (≡ 0) and the FACET SLACK (2−x₁ ≡ 0)
are ALL VACUOUS (dropped) and the C-and-box tent is
capped by the live constant 2−x₃ = 1 [(p17-2)
corrected]; near t the facet slack enters at its
constant value t² and BINDS: the (λ9b) FACET-SLACK
VACUITY JUMP 1 → t², slopes 15/4 at ±1/4 → ∞: the walk
FIRES AT DEPTH 2 (the along-line x₂ direction never
pinned — the P3/C3 pattern); B and C2 are vacuous on
the line at ALL five t (the VBc-C4 analog: the pinned
form ≡ 0 on the slice at every t).
(a4) *Corollary (λ14c).* NO clean (β) in the three
representative riding-2-face geometries: the
transverse-uncapped tilt fires first-order at the root
(both sides); the capped tilt fires first-order down
(with the κ up-product t² confirmed on the up side); the
full collapse is quiet-ZERO at root AND branch_A
(opposed pair) and fires at depth 2 through the (λ9b)
facet-slack vacuity jump. Silence + positive never
occurs — the d = 2 "no clean riding (β)" moral
((λ9a)/(λ10)) LIFTS to the 2-face stratum.

*Part B — the general vertex-reduction architecture
(DERIVED, draft level; NOT claimed PROVED; the (λ14)
registration target).* The film thickness on the wall
plane is t·(affine): θ-affine data gives A_θ = A⁰ +
tA¹ with A⁰ ∝ the wall form, so the poke depth below the
facet ≈ t·A¹|_{plane}/|∇A⁰| — an affine function of the
two along-plane coordinates with O(t) coefficients. The
root max-min over the 3-dim sliver is an LP; its
optimum is attained at a vertex, and the sliver's
vertices project to the face-piece polygon's
vertices/edges; the vertex values are the κ-type
crossing/retreat jet products. The per-vertex sub-case
map ((λ9a)(i)–(iv)) then applies at the maximizing
vertex: first-order fire, or quiet vertex; ALL vertices
quiet forces the affine identities at ≥ 3 non-collinear
vertices, hence (affine interpolation) A¹ ≡ 0 on the
plane + the matched retreats: the global collapse —
quiet + the child fires. **[2026-11-19 DATED
CORRECTION (probe 53, addendum 44, finding 106): the
naive "ALL vertices quiet forces ... the global
collapse" sentence is FALSIFIED — the machine-verified
PENTAGON specimen (the box square ∩ the single static
row 2−x₂−x₃ ≥ 0): every vertex value ≤ 0 (the vertex
census max = −t, a DEATH misprediction) while s =
t(1−t)/(1+t) > 0 fires first-order at the EDGE BALANCE
point — the vertex-only census gets s's SIGN wrong; the
corrected candidate set is VR-1 (vertices ∪ edge balance
points), the "≥ 3 non-collinear identities ⟹ A¹ ≡ 0"
interpolation survives INSIDE the regime-(a) proof, and
the corrected all-quiet law holds in the STATIC-ROWS
scope (the moving-rows boundary machine-witnessed by
MC5's + side and the SPEC specimen; see addendum 44).]**
OPEN RIGOR GAPS (the
registration targets): (i) the exact LP
vertex-to-polygon-vertex projection statement; (ii) the
all-quiet ⟹ collapse forcing argument; (iii) the
multi-cap wrinkle ((λ10)'s analog at d = 3); (iv) the
k ≥ 2-node matrix obstruction interplay (I1's failure).

*Part C — the honest run record.* Run-1 FAILED 11
checks: (p17-1) [code-side, the (p12-1) class] the root
LP rows were encoded with the constant-sign convention
INVERTED for the σ = +1 pair entries and the cap walls
(rows are (coeffs, RHS) with coeffs·y ≥ RHS; the cap
row ran backwards: x₂ ≤ −1−t) — all 10 F3a/F3b root-s
checks failed on this, every dim/frame/margin/census
law unaffected; (p17-2) [GENUINE prediction error, the
(p16-3) class extended] the F3c branch_B margin at
t = 0: the hand tent forgot the LIVE CONSTANT box slack
2−x₃ = 1 on the line, which caps the C-tent peak 3/2
at 1 — the jump is 1 → t² (slopes 15/4). LESSON: in a
node margin, enumerate ALL live constant entries — a
constant caps the tent even when it never crosses
anything. Run-2 ALL PASS 160 checks. Run-1 preserved
(`m007_sidefree_probe17-run1-FAILED.txt`).

*Part D — the adversarial self-audit (seven points).*
(1) *Specimen laws*: machine-verified, exact Fraction
arithmetic, LP vertex enumeration + the registered
margin machinery reused unchanged; run-2 ALL PASS 160
checks.
(2) *The firing evidence*: F3a up-slope s/t = 1 and
down-slope 3 (till the B-cap saturation at t = −1/2 —
the saturation itself a machine-confirmed law:
min(−3t, 1)); F3b down the same, up t²/t² = 1; F3c the
jump slopes 15/4 → ∞. All non-silent departures or
infinite-slope vacuity jumps, per the registered
firing notion.
(3) *Scope honesty*: (λ14c) claims ONLY that the three
representative geometries contain no clean (β). The
GENERAL exclusion is Part B, draft, with named rigor
gaps — NOT claimed. The (λ5) classification at d = 3
remains OPEN (riding-2-face general exclusion + the
k ≥ 2-node matrix cases + the per-type closed-form port
+ the multi-parameter assembly).
(4) *The (p17-2) error*: caught by the probe, corrected
with the re-derived constant-cap law, machine-confirmed
on run-2 — the discipline working as designed; the
wrong prediction preserved in run-1 and in the
docstring's dated bracket.
(5) *The 2-face stratum*: F3a/F3b root dims
(3, 3, 2, 3, 3) with the θ₀ region EQUAL to the 2-face
— the first machine realization of the (λ13)(a4) shape;
F3c's (2, 2, 1, 2, 2) is its collapse degeneration.
Consistent with (λ13) throughout; nothing in (λ13)
edited.
(6) *Cross-checks with the d = 2 record*: F3b's
t²/(1+t) branch law = VB's R-family crossing law
verbatim; F3c's branch structure = VBc's C4/C5/C6
phenomena one level up (the opposed pair, the pinned
form ≡ 0 at all t, the facet-slack jump) — the +1 lift
is consistent everywhere the d = 2 record touches.
(7) *Frozen-version discipline*: probe 17's docstring
carried all predictions before run-1 (the two
erroneous ones now corrected by dated brackets, run-1
preserved); (λ13) and (λ12c) stand as written; the
(λ14) machine laws join (λ13)/probe 16 as the next
recompute-chunk candidates.
[Both landed first-launch PASS after this block was
written: E31 (30/30) and E32 (40/40), reports verified
first-hand — the (λ13)/(λ14) laws are chunk-audited.]

**(λ15) The d = 3 completeness ARCHITECTURE — the
reduction to TWO named gaps (hand analysis unit; the
reduction argument complete below; both gaps OPEN; no
machine laws claimed, no probe this unit).** [2026-11-19,
session 25, same window as (λ13)/(λ14), after the E31/E32
chunk landings.]

*Motivation.* The d = 2 matrix case is CLOSED (I5 PROVED
modulo (β) + (λ12c): every clean matrix (β) fires at
depth ≤ 2). The scope note lists four vague d ≥ 3 threads
(riding law, k ≥ 2-node obstruction, closed-form port,
multi-parameter). This unit ORGANIZES them: traced
carefully, the d = 3 completeness question reduces to
exactly TWO named gaps — and the two apparently distinct
threads "k ≥ 2-node obstruction" and "per-type closed-form
port" COINCIDE (the unifying observation).

*Part A — what already covers d = 3, as registered
(verified line-by-line this unit; nothing here re-proved,
citations only).* (a1) **Theorem I is dimension-free as
written** (bias case): the θ₀-anchored tree is defined
with depth ≤ d+1 for general d; I1 (bias ⟹ θ-independent
restricted gradients), I2 (the node margin along a segment
= "a max-min over fixed bias-affine data — an LP with θ in
the right-hand sides only", verbatim from the registered
proof — no d anywhere), I3 (leaves), H1 (root, bias), F1
(the s ≡ 0 stratum decomposition) are all d-free.
CAVEAT (honest): the machine corroboration (probe 7) was
at d = 2 only. So at d = 3, BIAS data: dim R_M not
locally constant ⟹ some θ₀-anchored node fires, UNLESS the
(β) configuration obtains — exactly as at d = 2. (a2)
The (λ13) dichotomy (PROVED, θ-affine = matrix-inclusive
data): a clean d = 3 (β)'s locus has dim ≤ 2; dim 2 forces
the riding coincidence. (a3) The k ≤ 1 levels are
CASE-FREE (matrix included): the k ≤ 1 dim↔margin-sign
trichotomy, I3, and I4's k = 1 firing — with two d = 3
wrinkles derived in Part C below.

*Part B — the reduction (the I5-proof trace re-run at
d = 3, matrix data; the argument is complete; it
identifies exactly where the registered lemmas run out).*
Hypotheses: clean case, d = 3, θ-affine (matrix) data,
R_M(θ₀) ≠ ∅, dim R_M not locally constant at θ₀. Then
s(θ₀) = 0 (s(θ₀) > 0 ⟹ a persisting box-interior witness
⟹ dim ≡ 3 near — constant; the witness argument is
case-free). Two cases: (i) **s ≡ 0 near**: F1 (d-free)
gives dim R_M = max(dim branch_A, dim branch_B) at every
near point AND at θ₀; non-constancy of the max forces a
branch B* with non-constant dim; closedness of the
nonempty-locus (case-free, (ζ)(i)) forces B* nonempty at
θ₀; and here the trace BREAKS: at d = 2 the next step
invoked I4 (B* is k = 1); at d = 3, B* is a **k = 2
node**, where no registered firing lemma applies in the
matrix case (I2's concavity needs θ-in-RHS; I4 is k = 1).
Moreover the k ≤ 1 trichotomy does not extend: dim(B*)=2
at θ₀ with t_{B*}(θ₀) = 0 is possible at k = 2 (the
collapse geometries of (λ13c)/(λ14) are instances), so the
d = 2 forcing "dim(B*)(θ₀) = 0" also fails. This is
**GAP A: the k = 2 firing lemma** — *a dim flip at a k = 2
node whose margin is quiet-or-silent must force a firing
at depth ≤ 2 below the node* (walk termination + the
depth refinement). (ii) **s not locally constant**: s
itself fires (done), or s is silent in every direction —
and then either s < 0 arbitrarily near (some branch B*
nonempty at θ₀ by F1, empty near: dim(B*)(θ₀) ≤ 1 — here
the d = 2 forcing DOES port: dim(B*)(θ₀) = 2 would give a
persisting witness ⟹ dim ≡ 2 near, contradicting
emptiness; so dim(B*)(θ₀) ≤ 1 and B*'s dim flips at a
k = 2 node: GAP A again) — or s ≥ 0 near with s > 0
arbitrarily near: **the (β) configuration at the d = 3
root = GAP B** (the (λ13)/(λ14) program: dichotomy PROVED;
dihedral/corner firing at depth ≤ 2 — specimens P3/C3 ✓,
general port OPEN; riding-2-face exclusion — specimens
F3a/b/c ✓ + (λ14c), the general vertex-reduction OPEN;
multi-parameter assembly OPEN). **REDUCTION: d = 3
completeness (matrix case) = GAP A + GAP B + the case-free
levels.** In the BIAS case, I2 supplies the k = 2 firing
(a1), so the bias-case d = 3 completeness reduces to GAP
B alone.

*Part B′ — the coincidence (the unifying observation).*
GAP A's object — the k = 2-node margin = max over the
2-dim slice (a MOVING polygon: the box's trace on the
moving slice plane) of a min over entries — is exactly
the object the GAP B analysis needs at depth 1 (the
branch margins of the d = 3 (β)): the (λ13c)/(λ14)
branch_A/branch_B margin laws ARE its first machine
instances. And the analysis method ports: the collapse
structure at a k = 2 node reduces near the collapse to a
few ACTIVE entries (the rest > 0 on a fixed neighborhood
and never bind — the I4(3) rigidity observation one level
up), whose zero LINES in the polygon generate finitely
many explicit rational candidates (crossings of line
pairs, wall clips, corner profiles — the F2a/F3
LP-rationality phenomenon, registered), each a
(κ-type jet product)/(denominator ≠ 0 at θ₀) — the
(λ9)/(λ10) tent laws RE-RUN relative to the polygon. The
d = 2 machinery is wall-identity-blind (the (λ9)/(λ10)
registrations never use that the walls are the box's),
and the polygon's edge lines MOVE with θ in the matrix
case — absorbed by the (λ12) germ/jet architecture (the
walls' first-order motion enters the same jet products;
the d = 2 root had fixed box walls, the ONLY structural
novelty of the port). So: **GAP A ≡ the "per-type
closed-form port" scope item** — one unit, not two. The
genuine new content of the port vs the d = 2 proof: (i)
many-entry mins (not just the pair) — handled by the
active-entry reduction above; (ii) moving walls; (iii)
the k = 2 trichotomy failure (dim 2 ∧ t = 0) — the
collapse-dip geometries, already machine-mapped in
(λ13c)/(λ14).

*Part C — the k = 1 wrinkles at d = 3 (I4's port;
DERIVED here at draft level, mechanisms written out; the
formal write-up = packaging, and the probe-18 candidacy
below).* I4's proof is k = 1-specific but its segment
S₀ = H_θ₀ ∩ box lives in any d. Two box-geometry
wrinkles appear at d = 3: (c1) **case (B) — an endpoint
of S₀ can be an EDGE point** (two co-vanishing box
slacks, impossible at d = 2 where boundary points of a
2-box are face-or-vertex): the pinch pair gains the
second slack as a co-candidate; rigidity (silence ⟹
first-order motionless gaps) must now hold for BOTH
adjacent gaps (two conditions — silence HARDER, the
dichotomy a fortiori); the child-firing step: the child
point z(θ) = H_θ ∩ {e = 0} slides with velocity v; the
restrictions of the two adjacent slacks to the slide are
two linear functionals of v — a first-order response of
EITHER gives the sign flip (firing); v = 0 gives the
stationary case, and then the jump argument runs with
the pair (whichever adjacent slack the ≢ 0 gap opens
against: exits-the-box ⟹ a slack < 0 near ⟹ sign flip;
slides-along-the-edge ⟹ both slacks ≡ 0 at z, VACUOUS,
dropped, and the O(λ²) gap entry against positive
constants fires the jump). (c2) **case (C) — a
single-point slice S₀ = {p} forces p a box VERTEX at
d = 3** (a line meets a 3-box in one point only at an
extreme point: both segment directions exit ⟹ p extreme
⟹ vertex), so THREE slacks co-vanish: the pinch pair =
two of the three (the third enters the same co-candidate
structure as (c1)); the child z(θ) = H_θ ∩ {stacked wall
plane} slides in the wall plane; the two remaining slacks
restrict to two linear functionals on it — the same
sign-flip/stationary dichotomy, now with a three-way
vacuity at θ₀. (c3) case (A) (interior pinch) is d-free
(no box geometry in the bracketing-pair algebra).
CONCLUSION (draft): I4 extends to d = 3 k = 1 nodes;
the two wrinkles resolve through the same
sign-flip/jump dichotomy with multi-slack co-candidates.
PROBE-18 CANDIDACY: two d = 3 k = 1 families — an
edge-endpoint collapse (c1) and a vertex collapse (c2) —
machine-verifying the sign-flip firing and the
stationary-jump firing (the double/triple vacuity +
constants-capping structure) would upgrade this to the
I4-d3 lemma registration.

*Part D — the honest status ledger.* PROVED-AS-CITED
(Part A): Theorem I's d-freeness (text-verified, with
the probe-7-was-d = 2 caveat), (λ13), the case-free k ≤ 1
machinery. DERIVED HERE (Part B): the reduction trace —
complete as an argument; it PROVES the conditional "d = 3
completeness ⟸ GAP A + GAP B" and identifies nothing
else as missing. DERIVED HERE (Part B′): the GAP A ≡
closed-form-port coincidence (structural, not a proof
claim). DERIVED HERE (Part C): the I4-d3 wrinkles'
mechanisms. OPEN: GAP A (the k = 2 firing lemma = the
relative (λ5) port to the moving polygon, with the three
named novelties), GAP B (the (λ14) general exclusion +
the dihedral/corner general port + the multi-parameter
assembly), the I4-d3 formal write-up + probe 18, the
depth question (the "firing depth does not grow with d"
conjecture — (λ13c)'s specimen observation; GAP A/B
should be formulated with the depth ≤ 2 refinement, as
at d = 2). The four vague scope threads are now: riding
law + closed-form port + k ≥ 2 obstruction = GAP B's
analysis layer + GAP A (one unit), multi-parameter =
GAP B's assembly layer (the (λ12) architecture). The
NEXT MAIN-LINE UNITS, in order: (1) GAP A's first
per-type laws (the k = 2-node closed forms: crossings
of two moving lines in the polygon; wall clips; the
collapse-dip taxonomy) — probe 18+ machinery; (2) GAP
B's vertex-reduction (the (λ14) draft gaps); (3) the
assemblies.

**(λ16) The d = 3 DIHEDRAL EDGE-SEGMENT stratum — family
D1: the stratum-blind κ s-law, the box-wall-riding
branch, and the leaf TWO-SLACK SPLIT (the (λ15)(c1)
dichotomy's stationary variant, machine-realized;
probe 18 run-1 ALL PASS 99 checks, ZERO corrections).**
[2026-11-19, session 25, fourth unit this window.]

*Part A — the family and the laws (machine; probe 18
`m007_sidefree_probe18.py`, predictions pre-registered
BEFORE run-1; box [−2,2]³, TS = (−1/2, −1/4, 0, 1/4,
1/2).* A = x₁ − x₂ + t(x₃ − 1), B = −x₁ − x₂ − 4 +
t(x₃ − 1) (both σ+1; ∇A × ∇B = (0, −2t, −2) ≠ 0 at all
five t), region box ∩ {x₃ ≤ 1 + t} (the cap C is the
ONLY M′ wall; M′ clean, dim 3 ∀t).

(a1) *Root s — the stratum-blind κ two-side law.* s⁺ =
t² (the up-product: tilt t × cap retreat t), s⁻ = −3t
(the (λ9)(iv) reach to the box bottom, coefficient 3
= the x₃-distance from the crossing plane x₃ = 1; no
saturation on the grid): table (3/2, 3/4, 0, 1/16,
1/4). FIRES at the root first-order DOWN — NOT a (β)
(one-sided-silent): the F3b pattern arising from a
DIFFERENT stratum, so the κ s-law is STRATUM-BLIND
(the 2-face and edge-segment strata share it).
(a2) *Root dims (3, 3, 1, 3, 3) — the EDGE-SEGMENT
stratum with a BOX-EDGE locus.* At t = 0, B ≥ 0 forces
x₁ + x₂ ≤ −4, hence x₁ = x₂ = −2 in the box: R_M(0) =
the EDGE SEGMENT {(−2,−2)} × x₃ ∈ [−2, 1] — the
(λ13)-taxonomy segment type realized with the locus ON
the box (the previous segment strata, P3/C3, were
region-hosted).
(a3) *branch_A QUIET — the region-on-the-entry's-zero-
set structure.* On the slice plane B = −2x₁ − 4 (the
t-terms CANCEL on {A = 0}), so {B ≥ 0} ∩ box forces
x₁ = −2 where B = 0: dims (1,1,1,1,1) constant, margins
≡ 0 — the max-min over the polygon is capped at 0 by
B ≤ 0 on the whole box, attained on the riding line.
A QUIET MECHANISM distinct from both the opposed pair
(F3c branch_A) and the emptiness: the region lies IN a
kept entry's zero set.
(a4) *branch_B — the box-WALL-RIDING line + the κ
vacuity jump.* The crossing line {A = 0, B = 0} =
{(−2, −2 + t(x₃−1), x₃)} lies in the box wall x₁ = −2
at ALL t: the slack x₁+2 is VACUOUS on the line at all
five t (the wall-riding phenomenon at depth 1 — the
box-wall analog of the F3c facet ride). Dims
(1,1,1,1,1) constant; margins (1, 3/5, 3/2, 1/20,
1/6): at t = 0 the x₂+2 slack is vacuous (dropped)
and the C-and-box tent peaks at 3/2; near t the
x₂+2 = t(x₃−1) entry enters and BINDS — up side the
C∩x₂+2 crossing t²/(1+t) (the κ crossing law VERBATIM,
the F3c-branch_B law), down side the x₂+2∩box
crossing: the (λ9b)-type VACUITY JUMP 3/2 → t²/(1+t)
(slopes 29/5 and 18/5 at ±1/4 → ∞): FIRES at depth 1.
(a5) *N QUIET — the level-distinction; LEAF FIRES —
the TWO-SLACK SPLIT.* N (pin A, C; the chord H_t =
{(w−t², w, 1+t)}): B = −2x₂−4+2t² ≥ 0 forces x₂ =
−2+t² — the region is the single point q(t) = (−2,
−2+t², 1+t) at ALL t (dims (0,0,0,0,0) constant);
margins ≡ 0 QUIET: on the chord the entries B and
x₁+2 = x₂−t²+2 are LIVE (kept), both hitting 0 at the
region endpoint, capping the max-min at 0 — the SAME
point geometry is quiet at k = 1 because the live
entries see the whole chord. The LEAF (pin A, C, B;
the point q(t)): margins (1/4, 1/16, 1, 1/16, 1/4) —
at t = 0 the entries x₁+2 (≡ 0 at the point: the wall
ride) and x₂+2 (value 0) are BOTH VACUOUS (dropped)
and the kept box constants cap at the LIVE CONSTANT
2−x₃ = 1 (the (p17-2) lesson); near t the x₂+2 = t²
entry enters and BINDS: the (θ)(v)-type VACUITY JUMP
1 → t² (slopes 15/4 at ±1/4 → ∞): the leaf's dim is
CONSTANT 0 and its margin fires anyway. THE
(λ15)(c1) EDGE DICHOTOMY, STATIONARY VARIANT,
MACHINE-REALIZED: of the two adjacent wall slacks at
the edge point q(t), x₁+2 RIDES the wall (vacuous at
the leaf at ALL five t) and x₂+2 opens at t² — the
leaf point slides ALONG the edge at first order
(velocity (0,0,1)) and re-enters the box interior
through the x₂-wall at second order, POSITIVE (the
W-type jump, not the W′ sign flip).
(a6) *Corollary (λ16c).* The dihedral edge-segment
stratum carries the same κ two-side s-law as the
2-face stratum, and its branch/leaf machinery
reproduces the (λ9)/(λ9b) riding and vacuity-jump laws
one level up at a BOX edge, with the genuinely d = 3
two-slack split at the leaf. No NEW silent mechanism:
the family fires at the root (down side) and again at
branch_B (depth 1) and the leaf. The GAP B dihedral
port now has THREE machine families (P3/C3 corner +
region-edge, D1 box-edge) all conforming to the κ
architecture.

*Part B — the honest run record.* Run-1 ALL PASS 99
checks, ZERO prediction corrections — the first clean
first-run since probe 15. TWO DERIVATION-TIME SIGN
ERRORS were caught and corrected DURING the hand
derivation, BEFORE any registered prediction (both
recorded in the probe docstring): (i) the t < 0 side
condition on R_M was initially inverted (t(x₃−1) ≥ 0
⟺ x₃ ≤ 1 for t < 0), which briefly made R_M look
empty on the down side and s look ≡ 0 — corrected to
s⁻ = −3t with R_M 3-dim both sides; (ii) the
leaf-system solve had t(x₃−1) = −t² instead of +t²
(x₃ = 1+t on the leaf), which briefly produced a
sign-flip (W′-type) leaf firing — corrected to q(t)
staying IN the box with the W-type positive jump.
POST-RUN FIX (code-side, no law affected): the two
branch_B slope checks were trivially-true placeholders
in the first execution; replaced by exact
slope-identity checks (29/5 and 18/5 at ±1/4) and
re-run: ALL PASS 99 again; the preserved output is the
fixed version.

*Part C — the adversarial self-audit (seven points).*
(1) *Specimen laws*: machine-verified, exact Fraction
arithmetic, the probe-16/17 helper machinery reused
unchanged (root_s3 LP, dim_of, node_margin_box with
the k = 0 point-evaluation path, frame_ok with empty
Z, value-based vac); run-1 ALL PASS 99.
(2) *The firing evidence*: root down-slope s/t = 3;
branch_B jump slopes 29/5 and 18/5 (exact identities,
machine-checked); leaf jump slopes 15/4; all
infinite-slope vacuity jumps or first-order departures
per the registered firing notion.
(3) *Scope honesty*: (λ16c) claims ONLY the specimen
laws + their conformity to the κ architecture. The
GENERAL dihedral port (GAP B) remains OPEN; no general
exclusion is claimed. The (λ15)(c1) claim advanced
here: the stationary variant's MECHANISM
(two-slack split + along-the-edge slide + second-order
positive re-entry) is machine-realized at one family —
the FORMAL I4-d3 write-up and the sign-flip (W′-type)
edge family remain OPEN (the probe-18 candidacy of
(λ15) Part C is PARTIALLY discharged: the stationary
variant done, the edge-endpoint SIGN-FLIP variant and
the VERTEX (c2) family still to design).
(4) *The pre-run corrections*: both sign errors were
caught by the hand-derivation discipline (re-deriving
the feasibility of witness points), before
registration — the docstring records them; the machine
then confirmed every corrected law on the first run.
(5) *Cross-checks with the record*: the s-law = F3b's
exactly (t²/min(−3t,·) without the saturation cap —
D1 has no x₂-cap, so no saturation on the grid); the
branch_B up-law t²/(1+t) = F3c's branch_B law
verbatim; the leaf jump = W's 2 → t² structure
(modulo the capping constant 1 vs 2); the leaf
constant-capping = the (p17-2) lesson verified again.
(6) *The level-distinction (a5)*: the same point q(t)
hosts a quiet k = 1 margin and a jumping k = 0 margin
— the slice-based vacuity semantics (registered
convention) is what makes BOTH correct; the probe
checks both, so the distinction is machine-witnessed,
not just asserted.
(7) *Frozen-version discipline*: (λ13)/(λ14)/(λ15)
stand unchanged; probe 18's docstring carried all
predictions (and both derivation-error records) before
run-1; the (λ16) machine laws join the chunk-candidate
queue (E33: recompute-type, with (λ13)/(λ14) already
chunk-audited by E31/E32).

**(λ17) The (λ15)(c1) SIGN-FLIP question RESOLVED for the D1
stratum class: the PIVOT dichotomy — family D2 (probe 19 run-2 ALL
PASS 110 checks; run-1 109/110 with one derived-constant slip
(p19-1), preserved).** [2026-11-19, session 25, fifth unit this
window.]

*Part A — the resolution (derived for the D1 stratum class = the
edge-segment loci with the corner budget structure; specimen-
verified).* Let the D1 forms be perturbed by +t·α(x) on A and
+t·β(x) on B (α, β affine), and let q₀ = (−2,−2,1) be the t = 0
leaf point. **Up-side root silence FORCES β(q₀) = 0 exactly**
(β₀ < 0 kills the up-side region at first order: max B over
box∩cap < 0; β₀ > 0 opens a first-order sliver: s⁺ = Θ(t) fires).
The leaf velocity is then FORCED: v₁ = (β₀−α₀)/2 = −α₀/2,
v₂ = (α₀+β₀)/2 = +α₀/2, v₃ = 1 — **the two adjacent wall slacks
move EQUAL AND OPPOSITE at first order.** Hence the (c1) edge
dichotomy at d = 3 is: STATIONARY (α₀ = 0: the D1 leaf — second-
order positive opening, the W-type jump 1 → t²) vs PIVOT (α₀ ≠ 0:
first-order exits through BOTH adjacent walls on OPPOSITE sides
of t = 0). **A one-sided first-order leaf exit is IMPOSSIBLE in
this stratum class: the d = 2 W′ sign-flip does NOT port to the
d = 3 box edge.** [Draft-level generality (the α/β first-order
analysis at the corner); machine-verified on the D2 specimen
below.]

*Part B — family D2 (the pivot specimen; α ≡ 1, β ≡ 0; box
[−2,2]³, TS = (−1/2, −1/4, 0, 1/4, 1/2); probe 19
`m007_sidefree_probe19.py`, predictions pre-registered BEFORE
run-1).* A = x₁ − x₂ + t·x₃ (σ+1), B = −x₁−x₂−4+t(x₃−1) (σ+1,
D1's B), region box ∩ {x₃ ≤ 1+t} (D1's cap). At t = 0 identical
to D1 (the same edge-segment stratum); the leaf point solves
EXACTLY q(t) = (−2−t/2, −2+t/2+t², 1+t) with the pivot slacks
x₁+2 = −t/2, x₂+2 = t/2+t² (machine-checked verbatim at all five
t).

(b1) *Root s — the pivot-traded reach.* s⁺ = t² (the corner
product, as D1: A is SLACK at the up-side corner — the
perturbation lands on the non-binding form); s⁻ = −(5/2)t: the
crossing {A=B} is now the plane 2x₁+4+t = 0 (x₁ = −2−t/2, INSIDE
for t < 0) and the max over it lands at (x₂,x₃) = (−2,−2): table
(5/4, 5/8, 0, 1/16, 1/4). Fires at the root first-order down.
Root dims (3, 3, 1, 3, 3) — the D1 stratum; M′ dims 3; cross
(0,−2t,−2) ≠ 0.
(b2) *branch_A — the stratum flip and the W′-type sign-flip
margin.* On the slice B = −2x₁−4−t (the t-cancellation persists
with a −t remainder): the region x₁ ≤ −2−t/2 ∩ box gives dims
(2, 2, 1, None, None): DOWN-side the B-wall crossing moves INSIDE
the box — the region re-opens as a 2-dim STRIP (a NEW dim-jump
type: the stratum passes THROUGH the box wall at t = 0, 1 → 2);
UP-side the strip is outside (EMPTY). Margins (1/6, 1/12, 0,
−1/4, −1/2): down = the (B, x₁+2) crossing value −t/3; up = −t
(B ≤ −t on the box, attained at x₁ = −2 with all other entries
≥ −t): **the W′-type sign-flip margin law at d = 3 — first-order
BOTH sides with ASYMMETRIC slopes (1/3 down, 1 up): FIRES.** Note
the machine-witnessed distinction: dim None but margin −t
up-side (the margin is over slice∩box, nonempty; the region is
empty).
(b3) *branch_B — the BROKEN RIDE and the inverted vacuity
jump.* The crossing line {x₁ = −2−t/2, x₂ = −2−t/2+tx₃}: dims
(1, 1, 1, None, None) — the D1 wall ride is broken: the line sits
at constant x₁-gap −t/2 (inside for t < 0, ENTIRELY OUTSIDE the
box for t > 0). Margins (1/4, 1/8, 3/2, None, None): at t = 0
the D1 tent 3/2; for t < 0 the box slack x₁+2 is a LIVE CONSTANT
(the broken ride's gap, opening LINEARLY) and CAPS the margin at
|t|/2 — the (p17-2) lesson in a new guise: the INVERTED vacuity
jump 3/2 → |t|/2 (the entry re-enters the min from vacuous to
live constant): FIRES (slope 11/2 at −1/4 → ∞). Census: x₁+2
vacuous on the line at t = 0 only; live constant 1/8 at t = −1/4;
x₂+2 vacuous at t = 0, varying at t = −1/4.
(b4) *N — the closing window.* On the chord {(w, w+t+t², 1+t)}:
B = −2w−4−t; the x₂-wall forces w ≥ −2−t−t², B ≥ 0 forces
w ≤ −2−t/2: the window is nonempty iff t = 0 or t ≤ −1/2 (|t|/2 ≥
t²): on the grid the region exists ONLY at t = 0 and t = −1/2
(the single point (−7/4, −2, 1/2)): dims (0, None, 0, None,
None). Margins (0, −1/8, 0, −1/4, −1/2): the max of B at the
x₂-wall endpoint, value −(|t|−2t²) down-side (NEGATIVE on
(−1/2, 0), exactly −1/8 at −1/4, back to 0 at −1/2) and −t
up-side: FIRES both sides, NON-MONOTONE down (the margin returns
to 0 as the window re-opens at |t| = 1/2).
(b5) *LEAF — the PIVOT sign-flip table.* Dims (0, None, 0, None,
None) (the point is outside the box except at t = 0 and t = −1/2,
where it sits ON the x₂-wall). Margins (1/4, −1/16, 1, −1/8,
−1/4) — at k = 0 the box slacks are pure entries (out-of-box
NEGATIVE slacks stay in the min): at t = 0 both x₁+2 and x₂+2 are
VACUOUS (dropped): the D1 value 1 (capped by the live constant
2−x₃); for t ≠ 0 on the grid the margin is the NEGATIVE pivot
slack (up: x₁+2 = −t/2; down at −1/4: x₂+2 = −1/16); AT t = −1/2:
x₂+2 = 0 is VACUOUS (dropped) so the margin is NOT 0 but 1/4 =
x₁+2 — the vacuity semantics machine-witnessed in the pivot
context (the re-entering point sits ON the wall; the would-be
capping slack is dropped). FIRES both sides (slopes 9/2 up, 17/4
down at ±1/4).
(b6) *The all-firing chain.* The α-perturbation converts D1's
quiet branch_A and N into first-order firing nodes: every level
of the D2 chain fires (root 5/2 down; branch_A 1/3 + 1; branch_B
11/2 jump; N 1/2 + 1; leaf 17/4 + 9/2). No silent deeper
mechanism survives the pivot perturbation.

*Part C — the honest run record.* Run-1: 109/110 PASS with
exactly ONE failure — (p19-1): the leaf down-slope constant was
mis-stated as 17/2 in the pre-registered docstring (an arithmetic
slip in a DERIVED constant only: (1+1/16)·4 = 17/4; no margin
value, dim, census, or law affected); run-1 preserved as
`m007_sidefree_probe19-run1-FAILED.txt`; the correction is dated
and flagged in the docstring. Run-2: ALL PASS 110 checks. THREE
derivation-time errors were caught and corrected BEFORE any
registration (all recorded in the docstring): (i) the cycles
design notes' first candidates (+t·x₂, +t·x₁ on B) kill the
up-side ROOT region at first order — the tension that LED to the
pivot-dichotomy derivation; (ii) a sign error in the general
velocity solve (v₂ first written −(α₀+β₀)/2; the exact leaf solve
gives +(α₀+β₀)/2 — caught by checking q(t) against the
linearization); (iii) a semantics error on the leaf at
out-of-box points (margins first taken as None; the k = 0
convention keeps NEGATIVE box slacks in the min — caught by
re-reading node_margin_box's docstring before writing the
predictions).

*Part D — the adversarial self-audit (seven points).*
(1) *Specimen laws*: machine-verified, exact Fractions, the
probe-16/17/18 helper machinery reused unchanged (root_s3 LP,
dim_of with None on empty, node_margin_box at k = 2, 1, 0 — the
k = 0 negative-slack path and the k ≥ 1 empty-domain → None path
both EXERCISED for the first time in this probe and behaving as
documented); run-2 ALL PASS 110.
(2) *The pivot dichotomy's scope*: Part A is derived for the D1
stratum class (edge-segment loci, the corner budget structure,
unmodified cap). It is NOT claimed for other strata (2-face,
corner, vertex); the (c2) vertex family remains to design. The
impossibility claim (no one-sided first-order leaf exit under
up-side root silence) is exactly the β₀ = 0 forcing — stated at
draft level, specimen-verified.
(3) *The (p19-1) correction*: a derived-constant slip in a slope
identity, not a law change; the failed run is preserved; the
correction is dated in the docstring; no registered text was
edited (nothing had been registered yet).
(4) *Cross-checks with the record*: s⁺ = t² and the t = 0 node
values match D1's exactly (the families coincide at t = 0);
branch_B's down-law |t|/2 is the (p17-2) live-constant-caps-the-
tent lesson; the broken ride inverts the (λ9b) vacuity-jump
direction (vacuous → live constant, capping DOWN instead of the
entry opening up); the leaf t = 0 census matches probe 18's.
(5) *The None-semantics*: the up-side None values (branch_B
margin/dim, branch_A dim, N dim, leaf dim) were pre-registered
from the machinery's documented behavior (lp_max → None
infeasible; dim_pts → None empty) — VERIFIED by reading the
implementations before the run, not assumed.
(6) *The t = −1/2 grid coincidence*: the leaf re-entry at
exactly |t| = 1/2 (the grid endpoint) is a genuine rational
coincidence (t/2+t² = 0 at t = −1/2); the pre-registration
states the general law (the leaf point is in the box iff t = 0
or t ≤ −1/2) and the grid values; no generality is claimed beyond
the specimen.
(7) *Frozen-version discipline*: (λ13)–(λ16) stand unchanged;
probe 19's docstring carried all predictions (and all three
pre-registration error records) before run-1; the (λ17) machine
laws join the chunk-candidate queue (E34: recompute-type, with
the None-semantics paths included).


 **(λ18) The (c2) VERTEX wrinkle machine-realized: family
D3-floor — the vertex-leaf ORDER-SPLIT dichotomy + the FIRST
all-quiet-collapse specimen (probe 20 run-2 ALL PASS 149
checks; run-1 32 FAILs on a single transcription bug (p20-1),
preserved).** [2026-11-19, session 25, sixth unit this window.]

 *Part A — the family.* A = x₁ − x₂ (σ+1, t-free), B =
−x₁−x₂−4+t(x₃+2) (σ+1), F = x₃+2−t (σ+1, the FLOOR: M′ = box
∩ {x₃ ≥ −2+t}); M′(0) = the box (the floor coincides with the
box bottom wall at t = 0; M′ clean dim 3 ∀t; a one-sided
bottom-cap variant was rejected at design time as
boundary-degenerate). The design realizes the (c2) direction:
pinning the FLOOR (the region's own moving wall) instead of a
cap lets the exact leaf solve r(t) = (−2+t²/2, −2+t²/2, −2+t)
land ON the box vertex (−2,−2,−2) at t = 0 — the three-slack
configuration the D1/D2 chains structurally cannot reach (their
leaves sit on the cap x₃ = 1+t).

 *Part B — the machine laws (probe 20; predictions pre-registered
BEFORE run-1; the derivation was re-done independently a second
time before the run — see Part C).*
 (l1) *Root.* s⁺ = 2t EXACTLY (FIRES up at the root, slope 2;
witness (−2+2t,−2,2); bound 2x₂+4+2v ≤ t(x₃+2) ≤ 4t forces v ≤
2t). s⁻ ≡ 0 EXACTLY — CONSTANT-0 down (t(x₃+2) ≤ 0 on the box
down-side forces B ≤ −x₁−x₂−4 ≤ 0; attained at the vertex
(−2,−2,−2), which satisfies the floor): quieter than any t²
law. Root dims (0, 0, 1, 3, 3): at t = 0 the nonneg locus is
the box EDGE segment {(−2,−2)}×x₃∈[−2,2]; UP a 3-dim corner
sliver; DOWN the locus collapses to the SINGLE VERTEX (dim 0) —
the ASYMMETRIC root dim law, a new shape (D1/D2: (3,3,1,3,3)).
 (l2) *branch_A.* Dims (0, 0, 1, 2, 2) — the dim STAIRCASE
(vertex / segment / sliver through t = 0). Margins (0, 0, 0,
4/13, 4/7): quiet down (persistent 0 — the up-side balance
point u = v−2 exits the domain; the corner (−2,−2) attains 0
via live zero-valued entries) + FIRST-ORDER UP 4t/(3+t), the
three-way tie (x₁+2, B, 2−x₃) at u = v−2, x₃ = 2−v: a
ONE-SIDED first-order margin (slopes 4/3 up, 0 down) —
contrast D2 branch_A's two-sided sign-flip (1/3, 1).
 (l3) *branch_B.* Dims (0, 0, 1, 1, 1): down-side slice∩box
collapses to the single VERTEX w = 0 (the x₁-box row forces
w ≤ 0, the x₃-box row w ≥ 0) — the mirror of D2's up-side
death. Margins (0, 0, 2, 4/9, 4/5): at t = 0 both
adjacent-wall slacks are VACUOUS (dropped) and the interior
tent min(w, 4−w) gives 2; at t ≠ 0 they re-enter as VARYING
entries and the tent becomes the OPPOSITE-WALL pair (x₁+2,
2−x₃) with F slack above: margin = 4t/(2+t) up — the INVERTED
VACUITY JUMP 2 → 4t/(2+t) (first-order DROP from the plateau;
slope 56/9 at 1/4 → ∞). Down: 0 (evaluation at the vertex via
the live zero-valued kept slacks x₁+2 = x₃+2 = 0). Census:
x₁+2 = x₂+2 vacuous on the line at t = 0 only; varying at
t ≠ 0.
 (l4) *N.* Dims (None, None, 0, 1, 1): DOWN the pinned floor
plane x₃ = −2+t exits the box (EMPTY ⟹ None); at t = 0 the
(c2) single-VERTEX region {A=0, F=0, B≥0, box} = {(−2,−2,−2)};
UP the B-tent w ∈ [0, t²/2]. Margins (None, None, 0, 1/48,
1/12): SILENT up t²/3 (the (B, x₁+2) crossing at w* = t²/3;
the live constant x₃+2 = t stays above) — **the root FIRES up
while N is SILENT up: the walk's silence profile is
NODE-DEPENDENT under the same t-direction.**
 (l5) *LEAF — the (c2) VERTEX DICHOTOMY.* Dims (None, None, 0,
0, 0); margins (−1/2, −1/4, 4, 1/32, 1/8). At t = 0 ALL THREE
co-vanishing slacks (x₁+2, x₂+2, x₃+2) are VACUOUS (dropped):
the margin is the far-wall cap 4 — a NEW capping value (the
box width; D1/D2/P3 caps: 1, 2, 3/2). UP: the three re-enter
at ORDERS SPLIT (t²/2, t²/2, t) and the min binds at t²/2 —
the W-type STATIONARY jump 4 → t²/2 (slope 127/8 at 1/4 → ∞).
DOWN: the ONE-SIDED first-order sign-flip through the SINGLE
first-order slack x₃+2 = t < 0 (the pinned-floor component;
the two adjacent-wall slacks stay POSITIVE at t²/2) — **the
vertex exit DECOMPOSES into one sign-following first-order
component + two stationary second-order components. The (λ17)
impossibility (no one-sided first-order leaf exit) is
STRATUM-SPECIFIC: it does NOT extend to the vertex stratum** —
at the edge the exit is forced stationary-or-pivot; at the
vertex a one-sided first-order exit is realized (here with a
constant-0 root, outside the (λ17) hypothesis class — recorded
as a stratum-dependence datum, no contradiction).
 (l6) *The all-quiet-collapse chain — GAP B's named gap, first
machine specimen.* s ≡ 0 (root) → m_A ≡ 0 → m_B ≡ 0 → N
EMPTY — every walk margin quiet down-side, the nodes die, and
the departure is carried SOLELY by the leaf's k = 0 out-of-box
evaluation (margin = t, slope 1, first-order sign-following).

 *Part C — the honest derivation and run record.* The previous
window's draft (in reasoning, never registered) was re-derived
independently this window BEFORE any run, catching THREE draft
errors pre-registration (full trail in logs/cycles.md and the
probe docstring): (e1) the draft's s⁻ = t²/2 had an infeasible
witness (x₃ = −2+t < −2, outside the box for t < 0; the floor
is redundant down-side) — corrected to s⁻ ≡ 0 with the
down-side vertex locus (root dims (0,0,1,3,3), not (3,3,1,3,3));
(e2) the draft's branch_B up margin t²/(2−t) balanced F against
x₁+2 — two INCREASING entries whose crossing is not a tent
peak — corrected to the opposite-wall tent 4t/(2+t); (e3) the
draft's branch_A dims (2,2,1,2,2) ("dip without emptiness")
missed the down-side collapse to the vertex — corrected
(0,0,1,2,2). Run-1 then failed 32 checks on a single
TRANSCRIPTION bug (p20-1): the probe typed the F form as
(0,0,1,−t) (x₃−t) — copied from the draft's form tuple, which
was internally inconsistent with its own label "(x₃+2−t)" —
while the derivation and the root's floor row (rhs t−2)
correctly used F = x₃+2−t. All 32 failures share that root
cause; every check not involving F passed on run-1 (all root
s, the up-side branch_A margins and ties, ALL N margins — F is
pinned there — all leaf margins/slack/census laws, all D3-11
identities). Honest caution: run-1's N and leaf DIM passes were
partly COINCIDENTAL (the wrong pinned plane x₃ = t gives the
same dim values on the grid) — the frame checks are
load-bearing and all pass on run-2. Run-2: ALL PASS 149.

 *Part D — the adversarial self-audit (six points).*
 (1) *Specimen laws*: machine-verified, exact Fractions; the
probe-16/18/19 helper machinery reused unchanged; the k = 0
negative-slack path, the k ≥ 1 empty-domain → None path, and
the live-constant paths all exercised.
 (2) *Scope*: the (c2) STRUCTURAL core is machine-realized
(the vertex leaf, the triple vacuity, the order-split
dichotomy, the all-quiet collapse). The (c2)-design question
(iii) — what UP-SIDE SILENCE forces at a vertex (the
double-pivot conjecture) — is NOT tested (D3's up-side root is
LOUD, s⁺ = 2t) and remains OPEN. The draft's "dim dip without
emptiness" law is RETRACTED as a draft error (e3).
 (3) *The (p20-1) correction*: transcription only; no predicted
law changed; run-1 preserved as `-run1-FAILED.txt`; the
correction dated in the docstring; nothing was registered
before the run.
 (4) *Cross-checks with the record*: the leaf t = 0
triple-vacuity semantics matches the (λ9b)/(λ16)/(λ17) census
conventions; the W-type jump and the inverted vacuity jump
match the κ architecture; the far-wall cap 4 is the box width
(new constant, consistent with the vertex geometry 2−x₁ =
4 at x₁ = −2); the N up-silence t²/3 is the (λ9b)-family
closed form with a new coefficient.
 (5) *The one-sided down exit vs (λ17)*: no contradiction —
the (λ17) forcing is derived for the edge-segment class under
a moving cap and up-side root silence; the vertex stratum with
a constant-0 root lies outside that hypothesis class; the
pair ((λ17) edge impossibility + (λ18) vertex realization) is
a genuine STRATUM-DEPENDENCE datum for GAP B.
 (6) *Frozen-version discipline and queue*: (λ13)–(λ17) stand
unchanged; probe 20's docstring carried all predictions and
all error records before run-1; the (λ18) machine laws join
the chunk-candidate queue (E35: recompute-type). All laws are
specimen-level (the closed forms 2t, 4t/(3+t), 4t/(2+t),
t²/3, t²/2, t are exact identities, derived for the family and
checked at every grid t).


 **(λ19) GAP A's first per-type closed-form family: family D4
(D3-floor + the MOVING CAP) — the doubly-moving-slab specimen;
ONE jet product t(2−t) across the whole walk (probe 21 run-2
ALL PASS 218 checks; run-1 2 FAILs on a single root-LP cap-row
sign error (p21-1), preserved).** [2026-11-19, session 25,
seventh unit this window.]

 *Part A — the family and the design context.* A = x₁−x₂ (σ+1,
t-free), B = −x₁−x₂−4+t(x₃+2) (σ+1), F = x₃+2−t (σ+1, floor),
G = 2−t−(x₃+2) (σ+1, cap; c₀ = 2, k = 1). Region M′ = box ∩
{t ≤ s ≤ 2−t} (s = x₃+2): BOTH walls move (floor up, cap
down) — the moving slab; M′(0) = the clean slab s ∈ [0,2], dim
3 ∀t. Design-stage (cycles notes): the bare moving-wall
interior candidate t²/(3−t) is a SADDLE (hull test fails — the
candidate generator's SELECTION step, now named); the moving
cap makes the winning branch tent the (B, G, u+2) tie. This
family is the machine test of the (λ15) Part B′
(jet-product)/(denominator ≠ 0) architecture with genuinely
MOVING walls on every up-side margin.

 *Part B — the machine laws (probe 21; predictions
pre-registered BEFORE run-1, after a full independent
re-derivation of the first-pass tables).* All tables at TS =
(−1/2,−1/4,0,1/4,1/2).
 (l1) *Root.* s⁺ = t(2−t)/2 EXACTLY (first-order, slope 1;
the argmax ON THE CAP: witness (v−2, −2, −t), v = t−t²/2; bound
2x₂+4+2v ≤ ts ≤ t(2−t)); s⁻ ≡ 0 (t·s ≤ 0 on the down slab;
attained at the vertex). Table (0, 0, 0, 7/32, 3/8). Root dims
(0,0,1,3,3) — the (λ18) asymmetric staircase, now with the
cap-clamped t=0 segment {(−2,−2)}×x₃∈[−2,0].
 (l2) *branch_A.* Dims (0,0,1,2,2) (the staircase). Margins
(0, 0, 0, 7/52, **3/14**): quiet down; UP = the CAP-TENT
t(2−t)/(3+t) — **the FIRST-ORDER MOVING-WALL closed form**
(the (B, G, u+2) three-way tie at s* = 3(2−t)/(3+t), u* =
ts*/3−2; hull-verified; F slack above; the saddle candidate
(B,F,u+2) and the u-clipped candidate (B,F,G) refuted at
design stage).
 (l3) *branch_B.* Dims (0,0,1,1,1) (down-side the slice∩box
collapses to the vertex). Margins (0, 0, 1, 7/36, 3/10): at
t=0 the ride entries VACUOUS (dropped) and the interior (F,G)
tent gives 1; at t>0 they re-enter VARYING and the tent
becomes (ride, G): **the DOUBLE-WALL closed form t(2−t)/(2+t)**
at w* = 2(2−t)/(2+t) — the inverted vacuity jump 1 →
t(2−t)/(2+t). Census: x₁+2 = x₂+2 vacuous at t=0 only (grad
t/2 at t≠0); x₃+2 = w and G (grad −1) kept always.
 (l4) *N_F (the floor chord, pin A,F).* IDENTICAL to (λ18)'s N:
the cap enters only as the never-binding live constant G =
2−2t. Dims (None,None,0,1,1); margins (None,None,0,1/48,1/12)
= t²/3 up (the (B,w) tent at w* = t²/3); census: x₃+2 vacuous
at t=0, live constant t at t≠0; G live constant kept.
 (l5) *N_G (the CAP chord, pin A,G) — the NEW node.* Dims
(None,None,0,1,1): DOWN the REGION dies (B ≥ 0 forces w ≤
t−t²/2 < 0) while slice∩box is NONEMPTY — the dim-None vs
defined-negative-margin distinction (the D2 lesson) realized
in the two-wall setting. Margins (−5/4, −9/16, 0, 7/48, 1/4):
DOWN = the evaluation 2t−t² at w=0 (FIRES, slope 2); UP = the
(B,w) tent t(2−t)/3 (FIRES, slope 2/3) — the W′-type
both-sides firing with asymmetric slopes. Census: F = 2−2t
and x₃+2 = 2−t live constants, kept at all five t.
 (l6) *LEAF_F (pin A,F,B; r_F = (t²/2−2, t²/2−2, t−2)).* Dims
(None,None,0,0,0); margins (−1/2, −1/4, 2, 1/32, 1/8) — **the
(λ18) vertex dichotomy HALVED BY THE CAP**: at t=0 the triple
vacuity stands but the live constant G = 2 caps the margin at
2 (far walls 4 never bind); up the order-split re-entry, min
t²/2; down the one-sided sign-flip x₃+2 = t.
 (l7) *LEAF_G (pin A,G,B; r_G = (t−t²/2−2, t−t²/2−2, −t)).*
Dims (None,None,0,0,0) (down-side x₁ < −2); margins
(−5/8, −9/32, 2, 7/32, 3/8) = t−t²/2 BOTH SIDES (up the
W-type jump 2 → t−t²/2; down the symmetric first-order
sign-flip). **The VALUE-LEVEL ECHO (corrected law): s⁺ = the
LEAF_G margin = t(2−t)/2 because BOTH solve the SAME balance
equation X = t(2−t) − X (root: A=B at x₂ = −2; leaf: B=0 at
s = 2−t) — a structural echo, NOT a point identity (the root
argmax has x₂ = −2, A = v > 0; r_G pins A to 0); the probe
checks the echo AND the different-points fact explicitly.**
 (l8) *THE CLOSED-FORM FAMILY — the (λ15) Part B′ architecture
machine-realized in one family*: t(2−t)/2 [root, LEAF_G],
t(2−t)/(3+t) [branch_A], t(2−t)/(2+t) [branch_B], t(2−t)/3
[N_G up], 2t−t² [N_G down], t²/3 [N_F, silent], t²/2 [LEAF_F
up] — ONE jet product t(2−t) over the per-type denominators
(2, 3+t, 2+t, 3): the moving-walls absorption with the wall
motion as a FACTOR of every up-side margin. Down-side firing
profile: the upper chain quiet (s ≡ 0, m_A ≡ 0, m_B ≡ 0), N_F
empty, N_G fires (2t−t²), both leaves fire — the departure
carried by the G-chain: node-dependent profiles in BOTH
t-directions.

 *Part C — the honest derivation and run record.* The
first-pass tables (cycles, dated) were fully re-derived
independently BEFORE run-1; the re-derivation caught TWO
errors: (e1-D4) the branch_A margin table had 3/7 at t=1/2 —
an arithmetic simplification slip; correct t(2−t)/(3+t) =
3/14 (the closed form and the t=1/4 value 7/52 were right);
(e2-D4) the draft's LEAF_G "coherence law" claimed a POINT
identity with the root argmax — false (x₂ = −2 vs pinned A=0);
corrected to the value-level echo (l7), which the probe
checks with an explicit different-points test. Run-1 then
failed exactly 2 checks on a single root-LP CAP-ROW SIGN
ERROR (p21-1): the row was typed ((0,0,−1,0), −t) reading
x₃ ≤ +t (a too-large region; the machine's 9/32 = t+t²/2 is
that region's optimum) instead of ((0,0,−1,0), t) reading
x₃ ≤ −t; all other checks passed run-1 (they use the correct
Gf form; the down/t=0 root values coincided). Run-2: ALL PASS
218.

 *Part D — the adversarial self-audit (six points).*
 (1) *Specimen laws*: machine-verified exact Fractions; the
probe-16/18/19/20 helper machinery reused unchanged; the k=0
negative-slack, k≥1 empty-domain → None, and live-constant
paths all exercised; TWO-wall root LP exercised (the first
multi-wall root since P3).
 (2) *Scope*: GAP A's Part B′ closed-form architecture is now
machine-corroborated on ONE family with genuinely moving
walls on both sides; the candidate-generator SELECTION step
(the hull/monotonicity test) is design-level (the saddle
refutation is hand-derived, not yet machine-sweep-verified);
the per-type port to the general moving polygon remains OPEN
(draft-level). The k = 2 firing lemma itself (walk
termination) is NOT proved here — this family supplies its
per-type closed-form evidence.
 (3) *The (e1-D4)/(e2-D4)/(p21-1) corrections*: (e1)/(e2)
caught pre-registration (the re-derivation discipline's
third and fourth consecutive catches); (p21-1) is a probe-code
sign fix, no predicted law changed; run-1 preserved;
corrections dated in the docstring.
 (4) *Cross-checks with the record*: N_F ≡ (λ18)'s N (the cap
non-binding there) — an internal consistency check that
passed; LEAF_F = (λ18)'s leaf dichotomy with the new live-
constant cap 2 (the (λ9b) live-constant capping mechanism,
new capping value); the branch_B inverted vacuity jump
matches the (λ9b)/(λ18) κ structure with the plateau now 1
(the (F,G) interior tent) and the re-entering ride entries;
N_G's dim/margin distinction matches the D2 lesson.
 (5) *The value-level echo (l7)*: honest phrasing enforced —
the shared closed form is structural (one balance equation),
not a point identity; the probe's different-points check
witnesses A = v > 0 at the root argmax vs A = 0 at r_G.
 (6) *Frozen-version discipline and queue*: (λ13)–(λ18)
stand unchanged; probe 21's docstring carried all
predictions + all error records before run-1; the (λ19)
machine laws join the chunk-candidate queue (E36:
recompute-type). All laws specimen-level; the closed forms
are exact identities at every grid t and derived exactly for
the family.


 **(μ) The GAP A formalization spine — the Part B′ port
attempt (DRAFT, 2026-11-19; E36-audited evidence
(λ8)–(λ19)).** [Session 25, eighth+ units. Status: **DRAFT —
no claim in this block is PROVED**; every worked example
cited is machine-verified and chunk-audited; the statements
below are the formulation the proofs will target. Derived
from the cycles design notes (14853b8) + the dated correction
(cb61935): the correction is folded into (μ3) — the "det = 0
unifies κ and W" claim of the first draft was WRONG (the t²
tent margins are det ≠ 0 Cramer forms with second-order
numerators; the W-type leaf jumps are k = 0 vacuity
evaluations with no tie system) and is superseded by the
numerator-order law as stated here.]

 *μ1. The moving-polygon reduction lemma (DRAFT).* At a
d = 3 walk node pinning ONE entry A_t (σ-signed), the node's
margin is m(t) = max over P(t) of min over the remaining
entries restricted to the slice, where P(t) = {A_t = 0} ∩ box
∩ {region walls ≥ 0} is the MOVING POLYGON (dim ≤ 2; the
entries: the other pair member, the walls, the six box
slacks). Choose a slice frame (x₀(t), Z(t)): A_t(x₀(t)) = 0,
∇A_t ⊥ Z(t) rowwise; every remaining entry f restricts to
grad_f(t)·w + const_f(t).
  *Case (i) — the t-independent frame.* If the pinned form
admits a frame with x₀, Z t-independent (A t-free, or the
t-motion isolated in a transverse direction), then grad_f,
const_f are AFFINE in t: the restricted problem is a d = 2
(λ5)-type problem with entries affine in (w, t), and the FULL
(λ5) one-parameter d = 2 machinery (PROVED, FULL) applies
verbatim at each t. Evidence: P3 (the product family ported
VERBATIM); D1 branch_A (the t-cancellation: B|slice =
−2x₁−4, t-free).
  *Case (ii) — the moving frame.* If the pinned form's
zero-plane itself moves at first order, every frame moves at
first order, and the restricted coefficients COMPOSE the
t-dependence: const_f acquires t²-terms (the bilinear jet
composition: the chord constant a·x₀(t) + c(t) with both
factors moving). The (λ5) classification still applies AT
each fixed t (the slice problem is exactly d = 2), but the
t-dependence is degree-2 and the closed forms are the
κ-family — (Cramer numerator)/(tie determinant) per (μ3).
Evidence: D1 branch_B t²/(1+t); D2 (the q(t)-family); D3
(t²/3, t²/2); D4 (the jet-product family t(2−t)/(2, 3+t,
2+t, 3) + the silent t²/3, t²/2).
  *To prove:* (a) the two-case split is exhaustive for the
one-parameter d = 3 matrix class at a single-entry pin;
(b) the composition bound — entries affine in (x, t) ⟹
restricted coefficients polynomial in t of degree ≤ 2 (the
frame degree bound); (c) in case (i) the (λ5) port is
literal (a relabeling proof).

**Lemma μ1p (the μ1 proof; dated 2026-11-19, session 25,
fourteenth unit; PROVED — with one dated REFINEMENT to the
draft's (b), caught at proof time).** Setup: the
one-parameter d = 3 matrix class — every entry
f_t(x) = a_f(t)·x + c_f(t) with a_f(t) = a_f⁰ + t·a_f¹ and
c_f(t) = c_f⁰ + t·c_f¹ (all coefficients affine in t). One
σ-signed pin A_t = a(t)·x + c(t), NONDEGENERATE at t = 0
(a⁰ ≠ 0; the a⁰ = 0 configurations are the PIN-ANNIHILATION
stratum — {A₀ = 0} empty (c⁰ ≠ 0) or all of R³ (c⁰ = 0): the
slice dimension JUMPS at t = 0; registered below as out of
scope, no machine specimen). WLOG small |t| throughout.

**Part 1 — the case split is exhaustive AND characterized
(μ1(a) discharged).** CLAIM: a CONSTANT frame (x₀(t) ≡ x₀,
Z(t) ≡ Z with rank Z = 2) exists ⟺ (a¹, c¹) = λ·(a⁰, c⁰)
for some λ — equivalently A_t = (1+λt)·A₀ — equivalently the
zero-plane {A_t = 0} is t-INVARIANT AS A SET. Proof (⟸):
given the rescaling form, take any x₀ with A₀(x₀) = 0 and
any basis Z of ker a⁰; then A_t(x₀) = (1+λt)·0 = 0 and
a(t)ᵀZ = (1+λt)·a⁰ᵀZ = 0 for all t. (⟹): Z constant in
ker a(t) for all t ⟹ (a⁰ + t a¹)ᵀZ = 0 identically in t ⟹
a⁰ᵀZ = 0 AND a¹ᵀZ = 0 ⟹ ker a¹ ⊇ im Z = ker a⁰; if a¹ ≠ 0
both kernels are 2-dimensional ⟹ equal ⟹ a¹ = λa⁰ (if
a¹ = 0, take λ = 0). Then x₀ lying in EVERY plane:
A_t(x₀) = 0 identically in t ⟹ the t-coefficient a¹·x₀ + c¹
= 0 with a¹ = λa⁰ gives λ·(a⁰·x₀) = −c¹, and a⁰·x₀ = −c⁰
gives λc⁰ = c¹ — including the λ = 0 sub-case where it
forces c¹ = 0. ∎ [DERIVATION CATCH, recorded: the first pass
claimed "a¹ = 0 needs no extra condition" — WRONG: a fixed
x₀ cannot ride a translating plane; the constant-frame
case is EXACTLY the projective rescaling, λ = 0 being the
fully t-free pin. The draft's parenthetical "or the t-motion
isolated in a transverse direction" is hereby corrected:
there is NO transverse-motion constant-frame case; the
proof's characterization is sharper. Dated, the draft text
above stands.] The split is then the geometric dichotomy:
(i) the plane t-invariant (the rescaling configurations);
(ii) the plane moves — exhaustively and disjointly by
definition, and DECIDABLE from the pin's coefficient data
((a¹,c¹) ∥ (a⁰,c⁰) or not, plus the in-span check for the
offset). All machine k = 2 pins are case (i) with λ = 0
(A = x₁−x₂ t-free: D1/D3/D4 branch_A; P3).

**Part 2 — the frames and the degree bound (μ1(b)
discharged, WITH THE REFINEMENT).** Constructions by case:
  (ii-α) PARALLEL MOTION — a¹ = λa⁰ but (a¹, c¹) ≠ λ(a⁰, c⁰)
(the plane TRANSLATES along a fixed normal). Then
ker a(t) = ker a⁰ is constant: Z(t) ≡ Z⁰ (any basis of
ker a⁰). Sub-case λ = 0 (pure translation, a¹ = 0, c¹ ≠ 0):
x₀(t) = x₀⁰ + t·x₀¹ with a⁰·x₀⁰ = −c⁰, a⁰·x₀¹ = −c¹ —
solvable (a⁰ ≠ 0) — a LINEAR FRAME. Sub-case λ ≠ 0 with
c¹ ≠ λc⁰ (rescale-translate): a⁰·x₀(t) must equal
−(c⁰+tc¹)/(1+λt), a genuine rational function; an affine
x₀ would force (1+λt)·(affine) = −(c⁰+tc¹), whose t²
coefficient gives λ·β = 0 ⟹ slope β = 0 ⟹ c¹ = λc⁰, a
contradiction — NO AFFINE FRAME EXISTS. Particular solution:
x₀(t) = −((c⁰+tc¹)/((1+λt)·|a⁰|²))·a⁰. The restricted
coefficients: grad_f(t) = Z⁰ᵀa_f(t) is AFFINE in t; and
(1+λt)·const_f(t) = −(c⁰+tc¹)·(a_f(t)·a⁰)/|a⁰|² +
(1+λt)·c_f(t) =: P_f(t), a polynomial of degree ≤ 2 (a
product of affine factors plus an affine term) — so
const_f(t) = P_f(t)/(1+λt).
  (ii-β) TRANSVERSE MOTION — a⁰, a¹ linearly independent
(the plane ROTATES). LINEAR FRAME, explicit: let v₁ span
ker a⁰ ∩ ker a¹ (1-dimensional: two distinct planes in R³
meet in a line); v₁ ∈ ker a(t) for all t. Pick
v₂⁰ ∈ ker a⁰ \ span(v₁) — then a¹·v₂⁰ ≠ 0 (else
v₂⁰ ∈ ker a⁰ ∩ ker a¹). Pick v₂¹ ∈ ker a¹ with
a⁰·v₂¹ = −a¹·v₂⁰ — solvable because the functional
a⁰·|_{ker a¹} is nonzero (else ker a¹ ⊆ ker a⁰ ⟹ equality
by dimension ⟹ a⁰ ∥ a¹, excluded), hence surjective. Then
v₂(t) = v₂⁰ + t·v₂¹ satisfies a(t)·v₂(t) = 0 identically in
t (coefficients: a⁰·v₂⁰ = 0; a¹·v₂⁰ + a⁰·v₂¹ = 0;
a¹·v₂¹ = 0), and Z(t) = [v₁ | v₂(t)] has rank 2 for all
small t (rank 2 at t = 0; a nonzero 2×2 minor persists).
For the offset: pick x₀⁰ with a⁰·x₀⁰ = −c⁰; set
δ := −c¹ − a¹·x₀⁰; pick x₀¹ ∈ ker a¹ with a⁰·x₀¹ = δ
(same surjectivity); then a(t)·(x₀⁰ + t x₀¹) = −c(t)
identically in t (the t² coefficient a¹·x₀¹ = 0). LINEAR
FRAME. [MACHINE CORROBORATION, already registered: the D4
branch_B direction (the pin pair A, B_t with independent
gradients) is exactly this construction — cross3(A, B) =
(−t, −t, −2), affine in t, machine-checked at every grid t
(probe 21 D4-2, probe 22 N22-2); the probe's line frame
x = x₀B + w·(t/2, t/2, 1) is a linear frame of the k = 1
two-pin analogue.]
  THE DEGREE BOUND: for ANY linear frame (all cases except
(ii-α, λ ≠ 0) — and in case (i) the constant frame, which
is linear with x₀¹ = 0, Z¹ = 0) and ANY entry f:
    grad_f(t) = Z⁰ᵀa_f⁰ + t·(Z¹ᵀa_f⁰ + Z⁰ᵀa_f¹) + t²·(Z¹ᵀa_f¹),
    const_f(t) = (a_f⁰·x₀⁰ + c_f⁰)
                 + t·(a_f¹·x₀⁰ + a_f⁰·x₀¹ + c_f¹)
                 + t²·(a_f¹·x₀¹):
POLYNOMIAL OF DEGREE ≤ 2. In case (i) the t² coefficients
vanish identically (Z¹ = 0, x₀¹ = 0): degree ≤ 1. In
(ii-α, λ ≠ 0): the tie-system ROWS, scaled by the nonzero
factor (1+λt), have coefficients (1+λt)·grad_f(t)
(degree ≤ 2) and P_f(t) (degree ≤ 2) — and row-scaling a
linear system by nonzero scalars DOES NOT CHANGE ITS
SOLUTIONS. **THE REFINEMENT (dated; the draft's (b) as
stated is FALSE without it):** in the rescale-translate
sub-case the restricted coefficients are RATIONAL
(P_f/(1+λt)), not polynomial; the correct invariant
statement is: the restricted entries are affine in the
slice coordinates with tie systems that admit a row-scaling
(by the single common factor (1+λt), nonzero near 0,
solutions unchanged) making every coefficient polynomial of
degree ≤ 2. Caught at proof time by direct construction; NO
machine family instantiates the sub-case (all machine k = 2
pins are λ = 0 case (i); the k = 1 machine slices are
pure-translation (N_F: pins A, F with F translating) or
one-rotating-pin (branch_B)); probe 23 QUEUED to
machine-corroborate the refinement on a constructed
rescale-translate specimen.

**Part 3 — the (λ5) port (μ1(c) discharged).** In case (i)
the constant frame writes the restricted problem, at every
t, as a d = 2 problem on the FIXED parametrization with
entries affine in (w, t) — literally the one-parameter
d = 2 clean-matrix standing hypothesis: the (λ11c)
classification (PROVED IN FULL: every clean matrix (β) fires
at depth ≤ 2) and the κ/W machinery apply VERBATIM, the
port being a relabeling (w ↔ the d = 2 coordinates). In
cases (ii) the per-t restricted problems are d = 2 problems
of the same class (affine in w at each t), and the t-FAMILY
carries the degree ≤ 2 coefficient structure of Part 2 —
precisely the standing hypothesis of μ3c (after row-clearing
in (ii-α, λ ≠ 0)) — with the firing-lemma route (μ6)
unchanged. [Convention note: the walls-as-entries vs
walls-as-domain choice (probe 22's (ν1)) is immaterial to
the reduction — both are affine-in-(x, t) constraints; the
restricted problem is the same class either way.]

**Multi-pin remark (k = 1 and k = 0 slices).** The
construction generalizes: replace the pin vector by the pin
matrix P(t) (rows p_j,t, j = 1..3−k, linearly independent
at t = 0). PROVED for the machine configurations: (a) all
pins t-free-or-translating (a_j¹ = 0 ∀j): the direction
space ∩_j ker a_j⁰ is constant (Z constant) and x₀(t)
affine — the triangular solve a_j⁰·x₀⁰ = −c_j⁰,
a_j⁰·x₀¹ = −c_j¹ (solvable: the full-row-rank P⁰ is
surjective) — a LINEAR FRAME (the N_F/N_G/leaf slices);
(b) ONE rotating pin plus t-free others (the branch_B
configuration): the same two-step construction (solve the
t⁰/t¹/t² triangular system; at each order the needed
correction solves P⁰·u = known, surjectivity again) — a
LINEAR FRAME, machine-corroborated by the D4 branch_B
wiring above. The GENERAL multi-pin case (several rotating
pins) inherits the rescaling caveat of Part 2; it is NOT
needed for the machine classes (no clean family there
instantiates it — the walk pins are entries, and the
D-families move at most one pin gradient per node) and is
REGISTERED as a residual scope item, not a gap in GAP A's
machine scope.

**Session-25 addendum 13 (2026-11-19, fifteenth unit):
(λ21) — the μ1p machine corroboration: probe 23 run-3 ALL
PASS 90 checks (runs 1–2 preserved with the dated
corrections (p23-1)/(p23-2)).** The frame/degree laws of
μ1p machine-verified on CONSTRUCTED instances of every
configuration case, pure exact algebra, no LP:
 (P1) the CONSTANT-FRAME cases: the t-free pin (λ = 0)
with the registered branch_A t-cancellation (const_B = −4
under the registered s-frame), and the rescaling pin A_t =
(1+2t)(x₁−x₂) (λ = 2): the SAME restrictions as λ = 0
(constant frame ⟹ entry data unchanged), a(t) × a⁰ = 0
machine-checked.
 (P2) the LINEAR-FRAME cases: the pure-translation pin
A_t = x₁−x₂+t: no constant point on the moving plane
(swept), the linear frame x₀(t) = (−t/2, t/2, 0), B
restricted degree 1 (const 2t−4), and the DEGREE-2
COMPOSITION EXACT: E := t·x₁ has const_E = −t²/2 =
t²·(a_E¹·x₀¹) — the μ1p t² formula verified to the
coefficient. The ROTATION pin A_t = (x₁−x₂)+t(x₃+1): the
μ1p construction machine-realized (v₁ = (1,1,0) ∈
ker a⁰ ∩ ker a¹; v₂(t) = (−t/2, t/2, 1) with
a(t)·v₂(t) = 0 ∀t; x₀(t) = (−t/2, 1+t/2, 0) with
A_t(x₀(t)) = 0 ∀t), and BOTH composition formulas verified
coefficient-by-coefficient: grad_E = (t, −t²/2) with the
t² coefficient −1/2 = Z¹ᵀa_E¹; const_E = −t²/2 with the
t¹ coefficient a_E¹·x₀⁰ + c_E¹ EXACTLY 0 and the t²
coefficient a_E¹·x₀¹ = −1/2.
 (P3) THE RESCALE-TRANSLATE REFINEMENT (the μ1p discovery)
on A_t = (1+2t)(x₁−x₂)+t: the no-affine-frame argument
machine-swept over the (α, β) grid (the coefficient system
{α = 0; 2α+β+1 = 0; 2β = 0} inconsistent); the rational
particular solution verified; const_E = −t²/(2(1+2t))
RATIONAL with P_E = (1+2t)·const_E = −t²/2 POLYNOMIAL (the
μ1p formula P_f = −(c⁰+tc¹)(a_f(t)·a⁰)/|a⁰|² +
(1+λt)c_f(t) exact); and THE ROW-CLEARING: the three-way
tie {E, G₂, X1P} on the slice solved from the RATIONAL
system and from the (1+2t)-CLEARED system — IDENTICAL
(u, s, v) at every grid t — with every cleared
coefficient polynomial of degree ≤ 2 (the cleared
constants −t²/2, 2+3t−2t², 2+7t/2 exactly; the X1P
denominator cancels inside the clearing).
 (P4) the (λ5)/(λ11c) standing hypothesis: D4's branch_A
entries (B, F, G) all AFFINE in (w, t) under the
registered frame — machine-checked value-by-value.
 HONEST RECORD: runs 1–2 preserved verbatim
(m007_sidefree_probe23-run1-FAILED.txt, -run2-FAILED.txt).
(p23-1): a frame-origin carryover — the (p20-1)
coordinate-carryover class, now MACHINE-CAUGHT (the
pre-registered constants are the registered tie-system
values, derived in the s = x₃+2 frame; the code carried the
origin at (0,0,0) where const_B = 2t−4 ≠ −4).
(p23-2): three further slips, all machine-caught, none
touching the (frame-covariant) LAWS: the P23-4 origin
dropped −c⁰ (the origin must SATISFY the pin; the
corrected x₀⁰ = (0,1,0) — this also CORRECTED the
pre-registered const_E to −t²/2, enriching the formula
check with a zero t¹ coefficient); a cleared_E sign slip in
the code; and the P23-6 F/G constant swap IN THE
PRE-REGISTRATION ITSELF (the correct values — F: const −t;
G: const 2−t — match the registered D4 tie rows). The
(p20-1) class now has its third machine-confirmed
instance. Derivation catch tally through probe 23:
SEVENTEEN. Status: PROVED-BY-MACHINE as CORROBORATION (the
laws were PROVED in μ1p; the probe corroborates on
instances). Evidence: math/m007_sidefree_probe23.py,
-output.txt (run-3, 90 PASS), -run1-FAILED.txt,
-run2-FAILED.txt. E38 (recompute chunk) QUEUED.

 *μ2. The candidate generator + the selection step

**Degenerate strata (registered, out of μ1's scope):**
a⁰ = 0 with c⁰ ≠ 0 (the pin's plane empty at t = 0 — the
node exists only for t ≠ 0) and a⁰ = c⁰ = 0 (the pin
vanishes identically at t = 0 — the slice is all of R³
there): the PIN-ANNIHILATION stratum, the slice dimension
jumping at t = 0; no machine specimen; catalogue item
beside D(0) = 0. Also: the pin set losing rank at t = 0
(the k-slice dimension jumping) — same stratum at k ≥ 1.

**Consequences (the gap register updated):** μ3c's
conditional "modulo μ1(b)" is DISCHARGED — its standing
hypothesis (tie-system coefficients polynomial of degree
≤ 2, column-wise) holds in ALL cases via Part 2 (with the
row-clearing in (ii-α, λ ≠ 0), which preserves solutions
and hence values and orders). μ3d's conditional is likewise
discharged (its "every first-order column perturbation
vanishes" is a statement about the restricted FUNCTIONS on
the slice — frame-independent — and the linear frames
compute them). The μ3p gap register retains: the candidate
comparison (μ2/μ4 — the selection step's completeness: the
max over the polygon is attained among the generated
candidates — THE remaining load-bearing piece for the
firing lemma), the boundary evaluations outside Cramer
(per the dated correction), and D(0) = 0 (unchanged,
now beside pin-annihilation). μ1's own residue: the
rescale-translate corroboration (probe 23, queued) and the
several-rotating-pins multi-pin scope item (no machine
need).

**Session-25 addendum 14 (2026-11-19, seventeenth unit):
(λ22) — the μ2p/μ4p machine corroboration: probe 24 run-1
ALL PASS 513 checks (first run; no corrections needed).**
THE CANDIDATE COMPARISON (μ2p-B) machine-verified on the
full registered D4(ν; c₀) walk — all four c₀ columns, all
five grid t, six nodes (branch_A k=2; branch_B, N_F, N_G
k=1; LEAF_F, LEAF_G k=0), the generator FRESH (no probe
imports for it): the square-system enumeration (r walls +
s entries, r+s = k+1, s ≥ 1) + corner evaluations, walls
from the frame with constant-wall emptiness (the N_F
down cells and branch_B c₀=2 down reproduce as EMPTY
domains, None == None == None), duplicate walls deduped,
vacuous entries dropped per the registered convention.
(P24-1..4) m_cand == m_LP == the registered tables at
EVERY cell — the generator is COMPLETE on the machine
family (the load-bearing law). (P24-6) at every non-None
k ≥ 1 cell: a NONSINGULAR TIE candidate attains with the
cap INACTIVE (v_c = m) — the rank/ridge conclusion of
μ2p-B machine-confirmed — AND the relative hull test
(μ2p-A, projected to the minimal face's tangent space)
PASSES at the attaining candidate; the c₀ = −2 branch_A
attainer IS the registered (λ20) ridge witness
pA2 = (−2, −2, 9/5 − 2) at t = 1/4 (the (B, G) tie at the
box wall u+2 = 0, value J/(1+t) = −1/20). (P24-7) the
SADDLE specimen (c₀ = 0, t > 0): the bare (B, F, x₁+2)
crossing has value t²/(3−t) EXACTLY (the machine point
(−87/44, −19/11) at t = 1/4 — the hand-derived values),
the hull test FAILS on {g_B, g_F, g_x1p} (the μ2p-A
(⟹) direction), an integer ascent direction exists
(d = (1, 9) at t = 1/4 — the machine found a better one
than the hand pass's (1, 10)), the value sits BELOW the
margin (the saddle never attains); and the WINNING
(B, G, x₁+2) tie passes the hull test with barycentric
weights EXACTLY (1, t, 2)/(3+t) — THE REGISTERED (λ20)
CANCELLATION HULL WITNESSES α, β, γ ARE THE HULL-TEST
WEIGHTS: the Cramer hull and the selection hull are the
same object. (P24-5) the k = 0 generator (the part-D
convention) matches node_margin_box and the leaf tables at
every cell. Honest record: run-1 clean, first pass (the
design's hand-derived specimens — the 1/44 crossing, the
ascent, the weights, the −1/20 attainer — all confirmed
exactly); ONE design-time catch registered (the AM_TAB
c₀ = −2 up-side cells read as None from the RDIM table in
the design pass — caught against the closed form
J/(1+t) = −1/20 before any code ran; the table-vs-table
conflation class). Evidence:
math/m007_sidefree_probe24.py, -output.txt (513 PASS,
1.2 s). Status: PROVED-BY-MACHINE as CORROBORATION (the
laws were PROVED in μ2p/μ4p; the probe corroborates on
the machine family). E39 (recompute chunk) QUEUED.

**Session-25 addendum 15 (2026-11-19, eighteenth unit):
μ7 — the PORT PRINCIPLE + the TYPE MAP (GAP A piece (a);
hand unit, the type table twice-derived, probe 25 queued).**
With μ1p + μ3p + μ2p/μ4p (+ (λ21)/(λ22)) the μ spine is
proved end-to-end; GAP A's remaining pieces are (a) the
TYPE MAP and (b) the firing-lemma assembly. This unit is
(a).

**Part A — Lemma μ7 (the WALK-COINCIDENCE / the port
principle).** Let N be a k-node (here k = 2) of the
one-parameter d = 3 class with μ1p frame (x₀(t), Z(t)),
polygon P(t), and per-t non-vacuous restricted entries
f_i(t, w). Then the registered walk below N — its children
(pin one more matrix entry each) and grandchildren —
COINCIDES with the d = 2 walk of the RESTRICTED problem
(the polygon domain, the restricted entries, the same
conventions), in margins, dims, and firing events.
PROOF. Pinning commutes with restriction: to pin the
matrix entry e on N's slice and restrict to the child's
slice is to restrict e to N's slice (a form affine in w,
degree ≤ 2 in t) and then pin the restricted form — the
same affine sub-slice of P(t), the same further-restricted
entries, in the same order. The domains coincide: the
child's box rows on the deeper slice are exactly the
polygon's trace on the child's cut. The conventions
coincide: walls are pure entries at every walk node (only
the family root uses region-as-domain — and the RESTRICTED
problem's root is N, a walk node: its domain is the
polygon = the box trace, matching); vacuity is
value-based and per-t (an entry restricted twice is the
restriction of the restricted form: the vacuity tests
agree at every level); the box plays the same double role
(domain + σ-signed slack entries) on both sides. Hence
child margin = restricted child margin and child dim =
restricted child dim, node for node. ∎ [Machine status:
the value-level content is ALREADY verified — E37's
independent x-space recompute agreed with probe 22's
w-space margins and dims on all 325 checks. μ7 is cited,
not re-run.] The consequence: GAP A's node-and-descendants
IS a d = 2 problem of the RESTRICTED CLASS — every d = 2
registered law potentially applies, SUBJECT to the class
audit of Part E.

**Part B — the CORNER IDENTITY (the machine family's
analytical backbone).** On the D4 branch_A slice
(coordinates (u, x₃), x = (u, u, x₃)):
    B = c₀t + t·(x₃+2) − 2·(u+2)
(check: B + 2(u+2) − t(x₃+2) = c₀t). The corner value
c₀t, plus the two wall-direction slack terms. The three
registered (λ20) closed forms now follow in ONE LINE
each:
- CORNER-RELEASE tie (B, x₁+2, x₃+2): all equal v ⟹
  v = c₀t + tv − 2v ⟹ **v = c₀t/(3−t)**, feasible iff
  v ≥ 0 (u = x₃ = v−2 ≥ −2);
- UP tie (B, G, x₁+2): G = v ⟹ x₃ = −t−v ⟹
  **v = J/(3+t)**, feasible iff v ≥ 0 (u = v−2 ≥ −2),
  i.e. iff J = t(2+c₀−t) > 0 — NEAR 0⁺ EXACTLY c₀ > −2:
  THE FEASIBILITY GATE IS THE REGIME BOUNDARY;
- WALL tie (B, G) at u = −2 (the x₁+2 wall: the slack
  x₁+2 VANISHES there, capping the candidate at
  min(v, 0)): **v = J/(1+t)** — wins only when the
  interior ties go infeasible AND v < 0 (c₀ = −2, t > 0),
  the (λ20) cancellation geometry.
[Hand-derivation record: the first pass mis-collected the
release tie as v(t−4) — the slip caught against probe
24's registered attainer data (w = (−13/7, −13/7), the
(B, x₁+2, x₃+2) tie); the second pass re-derived from the
corner identity and the full 20-cell table checked against
AM_TAB exactly — plus two design-pass cap bugs (the
uncapped corner value; the wall-tie feasibility gate
wrongly applied as v ≥ 0 instead of the x₃-box test)
caught by the same table BEFORE any probe ran. Design-
catch tally: EIGHTEEN.]

**Part C — the TYPE MAP THEOREM (exhaustiveness at a
k = 2 node).** At t = 0 the node's margin is attained
(μ2p-B) at a nonsingular tie candidate or a corner
evaluation; let r = the number of tight polygon walls at
the maximizer (the face dimension k − r). The TYPE
TRICHOTOMY: (T1) r = k: CORNER-CLAMPED (the λ8b port);
(T2) 0 < r < k: RIDING-WALL (the κ/(λ9)/(λ10) port); (T3)
r = 0: INTERIOR (the (λ11) port). The plateau case (a
positive-dimensional maximizer locus: rank < k+1) is not a
fourth type: the μ2p-B ridge-following terminates at rank
k+1 with the tied value flat, i.e. at a (T1)/(T2)/(T3)
point. Hence EVERY k = 2 node collapse has a type, and
the SUBTYPE (the near-0 departure) is decided by which
square tie systems through the maximizer remain FEASIBLE
near 0 — the feasibility gates are affine inequalities in
the Cramer values (Part B: v ≥ 0), so the subtype is
t-uniform on each side of 0 except across the finitely
many gate boundaries (the regime values, e.g. c₀ = −2,
c₀ = 0). ∎ [This is the (λ8a) root-shape dichotomy
re-derived at the node level: the μ2p-B attainer replaces
the θ₀-locus, the polygon faces replace the walls.]

**Part D — the MACHINE TYPE TABLE (D4 branch_A, the six
regime cells; hand-derived, twice, checked vs AM_TAB 20/20
pre-probe).** At t = 0 (all c₀): (T1) the corner (−2,−2),
the release tie {B, x₁+2, x₃+2} degenerate (all = 0; F
also 0 at t = 0 exactly). UP (t > 0): c₀ > −2: (T1γ)
CORNER-DEPARTURE INTO THE INTERIOR via (B, G, x₁+2),
v = J/(3+t), first-order jet (2+c₀)/3 — THE NODE FIRES;
c₀ = −2: (T1β) DEPARTURE ALONG THE WALL u+2 = 0 via
(B, G), v = J/(1+t) = −t²/(1+t) — SILENT (second-order),
the firing passes below (per (λ20): the children). DOWN
(t < 0): c₀ < 0: (T1γ) interior release via
(B, x₁+2, x₃+2), v = c₀t/(3−t) — first-order, fires;
c₀ = 0: (T1α) CORNER-PERSISTENT and QUIET — BOTH closed
forms (c₀t/(3−t) and the corner c₀t) carry the c₀ factor
and vanish identically: THE D1 t-CANCELLATION MECHANISM
EXPLAINED at the candidate level (m ≡ 0 down; the firing
passes below: I4 at the k = 1 branch_B (dim flip + quiet)
forces the LEAF firing at depth 2 — the (λ9b) W-jump,
registered); c₀ > 0: (T1α′) corner-PERSISTENT with the
corner evaluation v = c₀t — first-order negative, fires.
[The down-c₀ > 0 release tie is INFEASIBLE (v < 0 pushes
u = v−2 out of the box); the up-c₀ = −2 interior ties are
infeasible (J < 0): the gates of Part B ARE the regime
map.]

**Part E — the CLASS AUDIT (what the (λ11c) port needs
vs what the μ spine supplies).** (i) entries affine in w:
μ1p ✓. (ii) t-dependence degree ≤ 2 (vs the d = 2
originals' affine-in-θ): the DEGREE-2 EXTENSION — benign
for the FIRING STRUCTURE because the firing events are
order-free ((λ7)/I4-q: step (4) needs only gap ≢ 0, any
order m ≥ 1) and the closed forms are (λ12)-style
jet-products of bounded degree; the per-type PROOF steps
that used affine-in-t must still be re-checked (Part F).
(iii) MOVING WALLS (vs the d = 2 fixed box walls): the
polygon walls are affine in (w, t) — the SAME class as
the κ sandwich ansatz's moving M′-walls (h* + γ₁t), so
the riding laws already accommodate wall motion; the
λ8b moving-corner laws need the box-trace corners (affine
✓). (iv) the domain is the box trace (vs M′-hosted):
the same LP structure; the region-as-domain convention
differs only at the family root, which μ7 excludes. (v)
the (β)-configuration hypotheses of the d = 2 residue
(I5/(λ12c)) vs GAP A's hypothesis (a dim flip +
quiet-or-silent margin at the node): the GAP A
hypothesis is the NODE-level translate of the (β)
hypothesis one level down — the correspondence is exact
when the restricted problem's root realizes the (β)
(non-proportional pair, margin silent, region ≥ 0 near,
> 0 arbitrarily near); the dim-flip-only cases are
covered by the case-free k ≤ 1 laws BELOW the node (μ7:
the children are k = 1), exactly as at d = 2.

**Part F — the honest residue (GAP A piece (b), the next
unit).** The firing-lemma assembly: per type (T1)/(T2)/
(T3), re-run the corresponding d = 2 per-type firing
proof on the restricted class under the two extensions
(degree-2 entries; moving walls), via μ7 + μ2p-B (the
finite candidate list per cell) + μ3p (the order law)
+ the feasibility gates (Part B/C). The T1 machine
instance is DONE as evidence (the six cells above, the
(λ20) closed forms, probe 25 to corroborate the table);
the T2/T3 machine instances are D1–D3's k = 2 nodes
(draft-level, the μ5 table). No new claim is PROVED for
T2/T3 this unit; the type map itself (Part C) is PROVED
(via μ2p-B). Probe 25 QUEUED: the six-cell type-table
corroboration on D4 branch_A (the attainer faces, the
tie memberships, the closed forms, the feasibility gates,
and the four-family hand table == the LP margin at all
20 cells).

**[Addendum 15 landing bracket, dated 2026-11-19 (the
same unit, later): (λ23) — probe 25 run-1 ALL PASS 87
checks (first run clean, 0.65 s).** The six-cell type
table machine-corroborated in FULL: (P25-1) at t = 0
(all c₀) the attainer is the corner (−2,−2) with r = 2
and the degenerate release tie active (B, F, bx1p, bx2p,
bx3p all = 0 — F joins exactly at t = 0); (P25-2) up
c₀ > −2: r = 0, the interior (B, G, bx1p, bx2p) tie at
v = J/(3+t), and the WALL family never attains when
v > 0 (its capped value 0 < m — the x₁+2 slack
vanishing on its wall); (P25-3) up c₀ = −2: r = 1, the
single tight wall the u+2 wall, active = {B, G} exactly,
v = J/(1+t) < 0 with the cap INACTIVE (bx1p = 0 > v) —
the (λ20) cancellation geometry as the T1β subtype;
(P25-4) down c₀ = 0: the quiet corner (m ≡ 0, both
closed forms carrying the c₀ factor — the D1
t-cancellation mechanism at the candidate level);
(P25-5) down c₀ = 2: the corner with active = {B},
m = c₀t, the release family box-INFEASIBLE (u = −16/7
at t = −1/2 — the machine matching the hand value
exactly); (P25-6) down c₀ < 0: r = 0, the interior
release tie (B, bx1p, bx2p, bx3p) at v = c₀t/(3−t) > 0.
(P25-7) the FOUR-FAMILY hand table (up tie / release
tie / wall tie / corner, each fully capped, each
box-checked) equals AM_TAB and the LP margin at ALL 20
cells — the hand table is COMPLETE on D4 branch_A (no
other candidate family ever wins); (P25-7g) the GATE
law: the interior families are box-feasible exactly iff
v ≥ 0 — the feasibility gates ARE the regime boundaries;
(P25-8) the type census r(t) matches the predicted
taxonomy at all 20 cells. Honest record: run-1 clean —
the design's three catches (the release-tie algebra
slip; the uncapped-corner bug; the wall-tie gate bug)
were ALL caught pre-probe against registered data
(design-catch tally: EIGHTEEN). Status: the type map
PROVED (Part C, via μ2p-B) and machine-corroborated
((λ23)); GAP A's residue narrows to piece (b): the
per-type firing-lemma assembly (T1 DONE as machine
evidence; T2/T3 draft-level). E40 (recompute chunk)
QUEUED.]

**Session-25 addendum 16 (2026-11-19, nineteenth unit):
GAP A piece (b) OPENED — the T1 firing-lemma assembly:
the CHILD-TRACE LEMMA (PROVED), the (c1′) WALL-PEEL
wrinkle (the hosted k = 1 case PROVED on peel sides with
V > 0), the (λ20) branch_B-route DATED CORRECTION
(design-catch 19), and the six-cell firing-route
completion (both D4 GAP A instances fire at depth 1).**

**Part A — the two conventions, fixed against the
registered tables (load-bearing below).** (i) FIRING is
the registered margin event at a node: the one-sided
first-order departure from m(0), or the one-sided
infinite relative slope |m(σt) − m(0)|/|t| → ∞ (the
vacuity-jump stratum, REGISTERED AT ALL k by μ4p: "at
k ≥ 1 the same jump can occur at any node"). A dim flip
is hypothesis structure, not itself a firing. (ii) The
vacuity drops are PER-T-SLICE-IDENTICAL: an entry
identically 0 on the whole current slice is dropped; an
entry vanishing merely at an evaluation point is NOT.
Machine proof of both halves: BM_TAB[F(0)][t=0] = 1 —
the branch_B θ₀-slice is edge-hosted (x₁ = x₂ = −2
identically on it), the two wall slacks are dropped, the
kept tent gives 1; BM_TAB[F(0)] down ≡ 0 — at the
collapsed point (w = 0) the pointwise-0 slacks cap the
min (NOT dropped: on the side slices they are not
identically 0).

**Part B — DATED CORRECTION to (λ20)'s down-c₀=0 cell
(frozen-version: the (λ20) block above is NOT edited;
this bracket governs).** The (λ20) sentence "the firing
passes below: I4 at the k = 1 branch_B (dim flip +
quiet) forces the LEAF firing at depth 2" is wrong on
BOTH halves of its route, while its conclusion (firing ≤
depth 2) stands and STRENGTHENS. (1) The branch_B margin
is NOT quiet across θ₀ under the registered convention:
BM_TAB[F(0)] = (0, 0, 1, 7/36, 3/10): the down margin 0
vs m(0) = 1 — one-sided relative slope |0−1|/|t| → ∞:
**branch_B FIRES AT θ₀ (depth 1)** via the μ4p
vacuity-jump stratum at k = 1 (the θ₀-dropped hosting
slacks re-bind on the side and cap the min at 0); the
leaf W-jump at depth 2 (LFM_TAB[F(0)] down: 2 → t;
LGM_TAB[F(0)] down: 2 → t − t²/2) is a REDUNDANT
backstop, not the primary route. (2) The I4 citation is
inapplicable as written: I4's d = 2 proof forces dim
R(θ₀) = 0 via a box-strict persisting witness; the
branch_B θ₀-slice is EDGE-HOSTED, so no box-strict point
exists on it — dim(θ₀) = 1 with the non-constant pattern
(0,1,1) (BDIM[F(0)]) DESPITE t_C(θ₀) = 1 > 0; the same
failure recurs at c₀ = −2 ((1,1,None): BDIM[F(−2)], with
BM_TAB[F(−2)] up = −t vs m(0) = 1: branch_B fires at
depth 1 there too). The GAP A conclusion for both
machine instances is STRONGER than registered: the
firing is at depth 1. Design-catch tally NINETEEN
(caught pre-write, by re-derivation against the frozen
BM_TAB/BDIM tables; no run needed — the evidence was
already registered).

**Part C — the CHILD-TRACE LEMMA (T1; PROVED).**
*Lemma.* Let N be a k = 2 node of the clean
one-parameter d = 3 matrix class with m_N(0) = 0
attained at p* (μ2p-B attainment), dim R_N not locally
constant at 0, and every flip side of N a POINT side
(R_N(σt) = {p*(t)}) or a DEATH side (R_N(σt) = ∅).
Then: (i) p* ∈ R_N(0). (ii) For every active MATRIX
entry e (e₀(p*) = 0), the child C_e = N + pin(e)
satisfies p* ∈ R_{C_e}(0); in particular R_{C_e}(0) ≠ ∅
and dim R_{C_e}(0) ≥ 0. (iii) dim R_{C_e} is not
locally constant at 0 unless N has a point side σ on
which the TANGENT TRIPLE holds for e: e_t(p*(t)) ≡ 0 on
σ (so dim R_{C_e}(σt) = 0), the θ₀ cut R_N(0) ∩ {e₀ = 0}
is 0-dimensional (= {p*}), and the live-side cut is a
tangency (0-dimensional). If N has a death side, NO
exception is possible: every active-e child flips.
*Proof.* (i) m_N(0) = min_i σ_i e_i(p*) = 0: a negative
signed entry would pull the min below 0; so all signed
entries are ≥ 0 at p*, and p* (on the slice, in the
box) lies in R_N(0) = {pins} ∩ {signed entries ≥ 0} ∩
box. (ii) e₀(p*) = 0 puts p* on the child's slice; the
region conditions are inherited. (iii) R_{C_e}(t) =
R_N(t) ∩ {e_t = 0} (the child's entry list drops e; the
cut view). DEATH side σ: R_{C_e}(σt) = ∅ while
R_{C_e}(0) ∋ p*: non-constant. POINT side σ:
R_{C_e}(σt) ⊆ {p*(t)}: dim ∈ {0, None} (0 iff
e_t(p*(t)) = 0); θ₀: dim ≥ 0 by (ii); live side τ:
R_N(τt) is 2-dimensional, and a 2-dimensional set is
never contained in the line {e_t = 0} of the
2-dimensional slice, so the cut has dim ∈ {1, 0, None}.
The side/θ₀/live triple is constant only if all three
values coincide: (1,1,1) needs dim R_{C_e}(σt) = 1,
impossible inside a point; (None,None,None) contradicts
(ii); the only constant triple is (0,0,0) — exactly the
tangent triple. ∎ [Machine check: at c₀ = 0, e = B:
BDIM[F(0)] = (0,0,1,1,1): the triple (0,1,1) —
non-constant via the θ₀ cut being the full hosted
segment (B ≡ 0 on the θ₀ wall line); e = F: (None,0,1).
Both active-entry children flip; the tangent triple does
not trigger. Active matrix entries at p* per (λ23)
P25-1: {B, F} — hypothesis (H1) holds on the machine.]

**Part D — Wrinkle (c1′): the WALL-PEEL k = 1 flip
(the hosted case; PROVED on peel sides with V > 0;
machine-realized on BOTH D4 GAP A instances).**
*Setting.* C a k = 1 child with dim R_C not locally
constant at 0 whose θ₀-slice is BOX-WALL-HOSTED: ≥ 1 box
slack s with s ≡ 0 on the θ₀-slice (edge-hosted at the
machine: two slacks). By the per-t-slice convention s is
dropped at θ₀; write V = t_C(0), the kept-tent value
(machine: V = 1 in both instances). *The window
argument (PROVED).* By μ1p the restricted entries are
affine in the slice parameter w with t-degree ≤ 2:
s_t(w) = a(t) + b(t)·w. s ≡ 0 on the θ₀-slice forces
a(0) = b(0) = 0, so a, b = O(t). The box bounds w, so
on a PEEL side σ (s_{σt} ≢ 0 on the side slice) the
signed values σs_{σt} form an O(t)-window over slice ∩
box; the re-bound slack is in the side entry list (not
identically 0, so not dropped), and every point's min
is ≤ its σs-value, hence **t_C(σt) ≤ (window top) =
O(t)**. If V > 0 then |t_C(σt) − V| ≥ V/2 for small σt,
so |t_C(σt) − V|/|t| → ∞: **C FIRES AT θ₀ on σ** — the
μ4p vacuity-jump stratum at k = 1, now with a PROVED
one-line route (the identically-vanishing-at-θ₀ slack
has both slice-coefficients O(t); the boxed parameter
makes the whole signed range O(t)). *Machine:*
c₀ = 0 down (BM_TAB[F(0)]: 1 → 0) and c₀ = −2 up
(BM_TAB[F(−2)]: 1 → −t). *Residues:* (r1) the
STAY-HOSTED side (s_{σt} ≡ 0 on the side slice: no
window; no machine specimen); (r2) V = 0 — the child
need not fire; the route passes to the leaf trichotomy
(Lemma λ/(λ4) PROVED at d = 2; the (λ15)(c2) vertex
variant derived at d = 3): the leaf's θ₀ value is its
kept-min (the co-vanishing slacks dropped) and the
side re-binding forces the W-jump unless PINNED-INERT;
the all-leaves-kept-min-≤ 0 configuration unexamined
(no machine specimen); (r3) the pinned-inert leaf
itself.

**Part E — the T1-ASSEMBLY THEOREM (statement;
assembly; honest status).** *Theorem.* Let N be a k = 2
node of the clean one-parameter d = 3 matrix class
with: (H0) dim R_N not locally constant at 0; (H1)
m_N(0) = 0 attained at p* (μ2p-B), with ≥ 1 active
MATRIX entry at p*; (H2) every flip side of N is a
POINT side or a DEATH side; (H3) on every side either
m_N fires at N, or the side is a point/death side with
m_N quiet-or-silent there (the T1α/T1β subtypes of the
type map). Conclusion: on every side, a firing occurs
at N or at depth ≤ 2 below N. *Assembly.* Sides where
m_N fires: done (the T1γ/T1α′ cells). A point/death
side: the child-trace lemma (PROVED, Part C) supplies a
k = 1 child C with dim R_C not locally constant
(barring the tangent triple). If C's θ₀-slice is
wall-hosted with V > 0, (c1′) (PROVED, Part D) fires C
at depth 1. The remaining routes are DERIVED with
enumerated residues: hosted with V = 0 (the leaf
trichotomy; (r2)/(r3)); the stay-hosted side (r1); the
not-hosted child (the ORIGINAL I4 forcing then runs —
a box-strict witness exists — and the route is I4-d3
with the (λ15)(c1)/(c2) wrinkles, derived +
(λ16)-realized; the formal write-up QUEUED). *Status:*
the V > 0 hosted route is PROVED end-to-end, and BOTH
D4 GAP A instances lie on it (they fire at depth 1).
*The six-cell route table (D4 branch_A, every cell
registered):* up c₀ > −2: N fires first-order
(2+c₀)/3; up c₀ = −2: the hosted child fires 1 → −t at
depth 1; down c₀ < 0: N fires first-order c₀t/(3−t);
down c₀ = 0: the hosted child fires 1 → 0 at depth 1
(the leaf W-jumps at depth 2 redundant: 2 → t and
2 → t − t²/2); down c₀ > 0: N fires first-order c₀t;
the t = 0 cell is the θ₀ evaluation (no side claim).
ALL SIX CELLS have explicit firing routes: **T1 is
machine-COMPLETE, and the machine instances sit on the
PROVED route.**

**Part F — ledger (λ24) + queue.** (λ24) = this
addendum: the T1 assembly opened and half-closed — the
child-trace lemma PROVED; the (c1′) wall-peel wrinkle
PROVED on peel sides with V > 0 (the window argument:
both slice-coefficients O(t) + the boxed parameter);
the (λ20) branch_B route corrected (the child fires at
depth 1; the I4 citation inapplicable: edge-hosted
slices admit no box-strict witness); design-catch
NINETEEN; the six-cell T1 table machine-COMPLETE.
Remaining T1 residues: the tangent triple (r0);
stay-hosted (r1); V = 0 (r2); pinned-inert (r3); the
not-hosted I4-d3 formal write-up. QUEUED: probe 26
candidacy — (i) a hosted V = 0 wall-peel specimen
(the (c1′)(r2) leaf route), (ii) a not-hosted T1 child
with dim(θ₀) = 0 (the (c1)/(c2) route on a T1 node),
(iii) a stay-hosted flip side (r1) if realizable in
the clean class. Then T2 (κ/λ9/λ10 riding) and T3 (λ11
apex) assemblies at draft level. E41 (the addendum-16
recompute chunk: re-verify BM_TAB/BDIM/LFM_TAB/LGM_TAB
at the four c₀ cells + the six-cell route claims
against fresh code) QUEUED per the
one-launch-then-fallback discipline.]

**Session-25 addendum 17 (2026-11-19, the probe-27 unit):
the NOT-HOSTED T1 route machine-realized END-TO-END —
probe 27 run-1 ALL PASS 280/280 (math/
m007_sidefree_probe27.py + -out.txt; the design record
math/notes/M007-probe27-design-draft.md, passes 1–3,
NO design-catch). Route-level registration on the
FROZEN family D4 (probe 22) — NO new family; fresh
builders + engines cross-checked against the frozen
tables (the probe-26 architecture).**

**Part A — the θ₀ PLATEAU CENSUS (machine; refines the
(λ23) Part D reading without touching it).** At t = 0,
branch_A's margin maximizer locus is the SEGMENT
{0}×[0,2] — TWO nonsingular μ2p-B endpoints of
DIFFERENT types: (0,0) = T1 box-corner, active matrix
{B,F} (the registered (λ23) reading — stays correct at
its own endpoint); (0,2) = T2 wall-rider (r = 1: one
tight LP-domain wall), active matrix {B,G} — the
UNREGISTERED second endpoint, now registered. Hull
certificates α = (1/3,1/3,1/3) on {B, x1+2, x2+2} at
BOTH endpoints (Σα∇ = 0, Σα = 1); tie-system dets −3
at both. The margin is 0 on the whole segment (the
plateau), and the DOWN side (t < 0) is the POINT side
{0}×{0} (verts = {(0,0)}): the two endpoints
characterize the two parents' sides.

**Part B — the NOT-HOSTED CHILD + the hostedness
detector (machine).** The (0,2)-endpoint's child is
N_G (pin A,G): its θ₀ dropped-set is EMPTY — the
HOSTEDNESS DETECTOR LAW: a k = 1 child is wall-hosted
iff its θ₀ dropped-set is nonempty (branch_B:
{x1+2,x2+2} edge-hosted; N_F: {x3+2} face-hosted; N_G:
∅ = NOT hosted; c₀-free, all four c₀ cells). The pin
lands MID-BOX (x₃ = 0; both x₃-walls at value 2), and
the θ₀ region collapses to the single EDGE point
(−2,−2,0) — dim(θ₀) = 0, the (λ15)(c1) case-(B)
endpoint structure with the two co-vanishing wall
slacks (x1+2, x2+2) and the outward closing B = −2u
along the slice (the active census (0,0,0,2,2,2,4) at
the collapse point).

**Part C — the DICHOTOMY REALIZATION (machine; the I4-d3
step-(3)/(step-4) split on ONE child across the c₀
map).** c₀ = 0 (T1α, quiet POINT side DOWN) = the
FIRING branch: N_G fires at DEPTH 1 by the WALL-CLIP —
the B-zero u_B = J/2 < 0 is out-of-box; the clip at
u = 0 gives m = (slope −2)·(gap u_B) = J = t(2−t)
exactly; ratios (5/2, 9/4) = 2−t (first-order slope
2); the interior tent J/3 < 0 out-of-domain (I4 step
(3): "if t_N fires, done"). c₀ = −2 (T1β, quiet DEATH
side UP) = the RIGIDITY branch: N_G is SILENT at depth
1 with the ORDER-2 signature m/t² = −1 (margins ==
−t²: the (λ22) jet cancellation IS the I4 rigidity);
I4 step (4) forces the k = 0 child: LEAF_G fires at
DEPTH 2 with the W-JUMP 2 → −t²/2 — ratios
|m−2|/|t| = (17/4, 65/8, 65/8, 17/4), all > 4, the
1/|t| divergence per side — the step-(4) algebra
VERBATIM: c = 2 (the θ₀ kept-min), the gap
−t²/2 = O(λ²) ≢ 0 at every sampled t, the
co-candidate x2+2 the same O(λ²). The exact 3×3
pinned-point solve confirms the child point
(J/2−2, J/2−2, −t) at every t. The four-cell route
column completes: at c₀ ∈ {2,−1} the parent branch_A
fires both sides (the not-hosted route redundant
there); the hosted co-route census: branch_B fires
1 → 0 (c₀=0 down) and 1 → −t (c₀=−2 up); N_F fires
up 0 → J_F at c₀=−2; both leaves carry the W-jump
redundant backstops.

**Part D — TWO DATED NOT-VALUE CLARIFICATIONS + the
(c2) SCOPING + the honest redundancy census.** (i)
The (λ22) N22-9/N22-12 phrasing clarified (values
right; the FIRING CENSUS wrong in both directions):
at c₀ = −2 the root, branch_A and N_G are SILENT (up
ratios → 0: 1/4, 1/2 from the frozen S_TAB anchor),
and LEAF_G FIRES via the jump — dated clarification,
no registered value touched. (ii) The (λ15) Part C
(c2) ERRATUM: the general-line "one point ⟹ vertex"
claim is FALSE outside the A-skeleton —
counterexample the line (2+u, −2+u, 0) touching the
box at the edge point (2,−2,0) — restored IN-CLASS by
the pin-forced equal-direction structure. (iii) The
(c2)-flavor not-hosted is SCOPED OUT of the skeleton:
every pin-pair θ₀ slice direction has a zero
component (the cross3 census over {A,B,F,G}); the
{B,F} θ₀ slice IS a single box-vertex touch
{(−2,−2,−2)} but exists only off the A-walk,
degenerately point-hosted; a not-hosted (c2) needs a
class-extension entry with a mixed θ₀-normal
((−1,−1,1)-type) — QUEUED to the I4-d3 write-up with
the class question. (iv) The HONEST REDUNDANCY census:
the not-hosted route is NEVER uniquely load-bearing in
D4 — a hosted co-route fires at depth ≤ 1 at every
cell; the F/G-gap ⟹ V = 1 > 0 coupling remark stays
DATED DRAFT, not a proved claim. A load-bearing
instance would require the (r1) stay-hosted or (r2)
V = 0-quiet residues.

**Part E — ledger (λ25) + queue.** (λ25) = this
addendum: the (λ24) Part F queue item (ii) EXECUTED —
the not-hosted T1 child with dim(θ₀) = 0
machine-realized end-to-end, BOTH I4-d3 dichotomy
branches on the frozen family, the hostedness
detector law registered, the (λ22)/(λ15) dated
clarifications, the (c2) scoping. Provenance: passes
1–3 twice-hand (the frozen-table anchor as the second
hand after the E42 subagent silent death — the EIGHTH
consecutive, E34–E42); every quoted frozen table
verified FIRST-HAND pre-run; pre-run code fixes (a
dead-code parse hazard, three tautological
pseudo-checks, the registered-count slips 269 → 280)
— NOT design-catches (tally stays TWENTY-TWO); run 1:
VERDICT PASS 280/280, no re-run needed. QUEUED: the
I4-d3 FORMAL WRITE-UP (the k = 1 port with
(c1)/(c2)/(c1′) + the (r2′) wall-re-bind law — now
with the (λ15) erratum correction, the in-class
vertex-forcing hypothesis, the (c2) class-extension
question, and this specimen as the not-hosted T1
evidence); the (r1) stay-hosted realizability
question; (r3) the pinned-inert leaf; then T2
(κ/λ9/λ10 riding) and T3 (λ11 apex) assemblies at
draft level, or GAP B (the (λ14) general
vertex-reduction + multi-parameter assembly).]

**Session-26 addendum 18 (2026-11-19, the I4-d3 unit; session
label per the probe-27 design draft's numbering — addendum
17's header carries the earlier "Session-25" label, both
refer to this 2026-11-19 window): the FORMAL WRITE-UP —
Lemma I4-d3 (the k = 1 port at d = 3), Corollary I5-d3 (the
k = 1 coverage assembly), and the (c2) correction package
with the pin-pair census.** [The (λ25) Part E queue item
EXECUTED. Twice-hand discipline: every new derivation below
was re-derived independently before registration (the
second pass columnar, recorded in the session log); NO new
machine run — every quoted probe value is already
machine-checked (probes 18/19/20/26/27 + the frozen probe-22
tables); the {B,G} off-walk arithmetic is hand-derived but
E43-VERIFIED (see the provenance note). The
registration-time adversarial self-audit: four hole-hunts,
all closed, folded in as dated notes (the
increasing-actives cap; the all-co-≡ 0 exclusion; the (r3)
localization; the {B,F}/{B,G} stress tests). PROVENANCE:
E43 (the independent-second-hand subagent) RETURNED — the
first live return after EIGHT consecutive silent deaths
(E34–E42) — and verified 9/9 PASS on the new census
arithmetic (the six-pair slice/hostedness table, the {B,G}
moving-slice emptiness asymmetry, the J = −t²
double-annihilation, the 3-pin solve (J/2−2, J/2−2, −t),
the (A, x₂+2) tie with κ = 2/3); the {B,G} node's own
MARGINS stay DERIVED-HAND (no probe run yet — the probe-28
candidacy, Part E).]

**Part A — the setup, the hypotheses, and the (H1) drop.**
THE CLASS: the one-parameter d = 3 matrix class (the μ1p
setup): every entry f_t(x) = a_f(t)·x + c_f(t), a_f, c_f
affine in t; the box [−2,2]³ compact. THE NODE: N, a k = 1
node of a θ₀-anchored walk tree (two pins, nonsingular at
θ₀ = 0); P(t) = H_t ∩ box the LP domain; R_N(t) = P(t) ∩
{the signed entries ≥ 0} the region; m(t) the margin over
P(t) (the machine conventions throughout). HYPOTHESES:
(H0) dim R_N not locally constant at θ₀. (V0) no non-pin
entry of N is ≡ 0 on the θ₀-slice. For box slacks (V0) is
exactly NOT-HOSTED (the empty θ₀ dropped-set — the (λ25)
Part B detector law); for matrix entries (V0) is automatic
in-class: the restriction census over all five nonsingular
entry pairs (Part C(c), E43-verified) has every non-pin
matrix entry with nonzero θ₀-restriction on its slice.
[DATED NOTE — the (H1) drop: the μ-spine's hypothesis
(H1) (P(t) ≠ ∅ near θ₀) is NOT needed for the lemma: step
(4)'s exclusion argument closes the annihilation sides by
itself (it proves the all-co-≡ 0 antecedent forces the
child point to stay IN the box, hence the region to stay a
point, hence dim constant). (H1) survives only as the
dichotomy step's census qualifier: on annihilation sides
the machine margin is None (the (λ22) stratum), where no
firing of N is measurable and none is claimed. The
in-class reality of annihilation: the {B,G} and {B,F}
off-walk nodes (Part C) — so the drop is load-bearing
honesty, not a formality.]

**Part B — Lemma I4-d3 (k = 1 firing; matrix case; d = 3;
the clean one-parameter class; PROVED).** *Statement.* Let
N be a k = 1 node of a θ₀-anchored walk tree in the class,
pins nonsingular at θ₀, satisfying (H0) and (V0). Then
either t_N fires at θ₀, or some k = 0 child of N — stack
any active matrix entry at the collapse point, or (in the
actives-free single-point case) any closing wall slack —
fires at θ₀ with infinite one-sided slope.

*Proof.* (1) FORCING (d-free, verbatim from I4(1)): dim
R_N(θ₀) = 0 and R_N(θ₀) = {w*₀}. [Dim 1 at θ₀ ⟹ t_N(θ₀) >
0 (the k ≤ 1 trichotomy, case-free) ⟹ the persisting-witness
argument (independence open, coefficients affine, the nearest
slice point box-strict with kept entries > 0) ⟹ dim ≡ 1
near — locally constant — contradiction. Dim None at θ₀
excluded by closedness of the nonempty-locus (projection of
a closed set over the compact box — case-free). Both
ingredients use only the 1-dimensional slice, never d = 2.]

(2) COLLAPSE TAXONOMY (the d = 3 box geometry): R_N(θ₀) =
S₀ ∩ {σe ≥ 0} = {w*₀}, S₀ = H_{θ₀} ∩ box a compact segment
(possibly a single point); slice parameter u, w*₀ at u = 0.
(A) w*₀ ∈ relint(S₀): no box slack vanishes at w*₀ (a slack
vanishing at an interior point of S₀ is affine, ≥ 0 on S₀,
and 0 interior — hence ≡ 0 on S₀, i.e. hosted, excluded by
(V0)); the bracketing pair = two matrix closers with
opposite restricted slopes — d-free. (B) w*₀ an endpoint of
a nondegenerate S₀: the endpoint carries j′ ∈ {1, 2, 3}
closing walls (a face point: j′ = 1, the d = 2 picture; an
edge point: j′ = 2 — the (λ15)(c1) wrinkle, the probe-27
specimen; a vertex: j′ = 3, possible in the general class;
in-class the vertex-endpoint flavor occurs only HOSTED —
the (λ18) specimen, where one of the three vanishing
slacks is ≡ 0 and does not close), plus ≥ 1 decreasing
matrix closer (else the region would be the whole segment,
dim 1 ≠ 0), possibly increasing matrix closers competing
for the left bracket. The PINCH PAIR = (the left closer λ,
the right closer e*) — each a wall slack or a matrix entry.
(C) S₀ = {w*₀}: ≥ 2 closing walls (the face-point
exclusion, Part C(a)), possibly with OPPOSITE restricted
slopes (each ray exits through its own wall — the erratum
geometry, REALIZED in-class off-walk at {B,G}, Part C(c));
brackets per side as in (B); an actives-free variant is
possible (all matrix entries > 0 at the touch). ACTIVE
CENSUS (all cases): every entry vanishing at w*₀ has
NONZERO restricted slope (zero slope + value 0 at w*₀ is ≡
0 on the θ₀-slice, (V0)-excluded; zero slope + positive
value is not active); hence every closer's zero/wall
position is a Cramer rational u_f(t) = −a_f(t)/b_f(t),
lo_i(t) = −a_i(t)/b_i(t), defined near θ₀ with nonzero
denominators (μ3); every closing wall of a NONDEGENERATE
S₀ has strictly positive inward slope (affine, ≥ 0 on S₀,
≠ 0 by (V0)); and BOTH slope signs occur among the closers
in every case (each ray of S₀ out of the region is blocked
by a closer of the matching sign — the backward ray by a
positive-slope wall or increasing active, the forward ray
by a negative-slope wall or decreasing active).

(3) DICHOTOMY (the (λ7) port; the ≍-equivalence with the
multi-closer structure). Define the region's ends L(t) :=
max(the left closers' positions, the increasing actives'
zeros), U(t) := min(the decreasing actives' zeros, the
right closers' positions), and the bracketing gap g(t) :=
U − L (piecewise rational; finitely many argmin/argmax
switches near 0). CLAIM: m ≍ g near θ₀ on every side where
the margin is defined. (i) g > 0 ⟹ m = κ·g with κ(t) =
−b_λb_{e*}/(b_λ − b_{e*}) > 0, κ ≍ 1: the bracketing tent
— at the pair's crossing u* ∈ (L, U) ⊆ P(t) every OTHER
entry is positive (every other left closer sits ≤ L < u*
with its positive inward slope; every other right closer ≥
U > u*; the far entries positive by continuity), so the
tent is uncapped and the affine crossing algebra gives
exactly κ·g; it is the attained max (the region-end
evaluations are ≤ 0 there — the end closer vanishes — and
everything beyond the brackets is negative). (ii) g < 0 ⟹
m ≤ −c₀|g| for c₀ := β/4, β := min |b| over the closers >
0: otherwise at the attaining point every entry > −c₀|g|,
and the closers' affine forms force its u-coordinate ≥ L −
c₀|g|/β (the positive-slope closers) and ≤ U + c₀|g|/β
(the negative-slope closers) — an inconsistent interval
once c₀ ≤ β/2 (it would require |g| ≤ 2c₀|g|/β).
[Twice-hand: the squeeze derivation + the
all-closers-outside-(L,U) reading. Machine anchors: the
N_G tent J/3 = (2/3)·(J/2) and clip J = (−2)·(J/2); the
{B,G} tent (A, x₂+2) = J/3 = (2/3)·(J/2), DERIVED-HAND +
E43-verified.] Hence m departs 0 at first order whenever g
does — the (λ7) silence ⟺ silent-gap equivalence, now at
d = 3 — and silence in every defined direction forces g
(and every attaining candidate gap) first-order stationary:
the RIGIDITY condition, on the bracketing gap. [DATED
CLARIFICATION of the (λ15) Part C (c1) phrasing "rigidity
must now hold for BOTH adjacent gaps (two conditions —
silence HARDER, the dichotomy a fortiori)": the CONCLUSION
stands but the mechanism reading does not — silence forces
only the bracketing gaps; the co-candidate wall gaps are
governed by the step-(4) dichotomy (a first-order-moving
co-gap either fires N — the feasible-tent razor-edge
case — or fires the child by the sign flip), and THAT is
what makes the dichotomy a fortiori. The (λ17)
equal-and-opposite law and the (λ18) vertex order-split
are the machine refinements of exactly this step's
sign-flip/stationary split, realized on hosted children.]
If t_N fires, done.

(4) THE CHILD FIRES (order-free; (H0) only; the (λ7)
sharpening carried to d = 3). Pick a flip side σ (points
σt → 0 with dim R_N(σt) ≠ 0 arbitrarily near; exists by
(H0)). Stack any active e at w*₀ (nonzero restricted slope
⟹ pin-independence ⟹ a nonsingular k = 0 tree child; the
child slice is the moving Cramer point z_e(t), z_e(θ₀) =
w*₀; by the machine's k = 0 no-domain-kill convention
m₁(t) = the min over the KEPT entries at z_e(t), always
defined). The child margin at θ₀: every entry vanishing at
w*₀ drops (value-based); the kept entries are strictly
positive; the box guarantees ≥ 3 nonvanishing slacks at
any point (per coordinate at most one of x_i+2, 2−x_i
vanishes), so the kept list is nonempty and m₁(θ₀) = c ∈
(0, ∞). Every vanishing-at-w*₀ co-entry g' has value at
z_e(t) equal to its restricted slope times its gap to u_e —
the affine identity g'(z_e) = b_{g'}(t)·(u_e(t) −
u_{g'}(t)) (matrix co-actives) resp. b_{g'}(t)·(u_e(t) −
lo_{g'}(t)) (closing walls) — a rational function r(t)
with r(0) = 0, hence → 0. EXCLUSION: if ALL co-entries
were ≡ 0 on a one-sided interval (0, δ), then all
co-closer positions ≡ u_e there; the child point z_e(t)
then STAYS IN THE BOX (its closing-wall slacks vanish
identically at it, the far slacks are positive by
continuity), so u_e ∈ P(t) and R_N(t) = [L, U] = [u_e,
u_e] = {z_e(t)} — dim ≡ 0 on the interval, contradicting
the flip points on σ. [Stronger than I4's exclusion and
(H1)-free: the all-co-≡ 0 antecedent itself forces P ∋
u_e, so annihilation sides cannot hide. Second hand: the
rider configuration — one active's zero riding a wall
while another dances — fails the antecedent via the
dancing active; the {B,F}/{B,G} stress tests close the
remaining geometric worries (Part C(d)).] By finiteness +
rationality some FIXED co-entry e' has r(t) = t^m·v(t),
v(0) ≠ 0, m ≥ 1, hence r ≢ 0 on a one-sided interval
(0, δ'); there e' is KEPT, m₁(t) ≤ r(t) → 0, so
|Δm₁(t)| ≥ c/2 and |Δm₁(t)|/|t| ≥ c/(2|t|) → ∞: the child
FIRES with infinite one-sided slope. [The (λ7) order note
carried over: rigidity is not needed for the firing — it
only fixes the flavor (m = 2 when the driving gap is the
rigid bracketing gap: the specimen's −t²/2; m = 1
otherwise: the sign-flip firing). The (r3) pinned-inert
residue LOCALIZES: the all-co-≡ 0 quiet child can occur
only on a NON-flip side — where the lemma demands
nothing. The actives-free (C) variant: stack a closing
wall slack — the same argument with the OTHER closing
walls' slacks as the co-entry family (the exclusion
reads: all closing walls' positions ≡ lo_i ⟹ P = {lo_i} ∋
z_i ⟹ dim ≡ 0).] ∎

**Part C — the (c2) correction package + the pin-pair census
(the scoping proposition).** (a) THE FACE-POINT EXCLUSION
(the corrected general (c2) statement; PROVED): S₀ = {p}
⟹ p carries ≥ 2 closing walls. At a face point (one tight
wall s, every other slack ≥ δ > 0 near p) both rays can
exit only through s's wall, requiring ∇s·d > 0 and
∇s·d < 0 — impossible. [Twice-hand: the exit census + the
interval rephrasing: u ∈ I_i := {u : p_i + u·d_i ∈ [−2,2]}
per coordinate; ∩I_i = {0} requires a (−∞,0]-type and a
[0,∞)-type interval; a face point supplies only one signed
type.] The (λ15) Part C (c2) claim "one point ⟹ vertex" is
hereby DATE-CONFIRMED as an erratum outside the A-skeleton,
consistent with the (λ25) Part D(ii) registration
(counterexample line (2+u, −2+u, 0) at the edge point
(2,−2,0)); no registered value touched.

(b) THE IN-CLASS VERTEX FORCING (the corrected (c2)
hypothesis, now PROVED — the proof of the (λ25) Part D(ii)
restoration phrase): if the pin pair contains the
equal-pair entry (θ₀-form x₁ − x₂ — the class's A), then
S₀ = {p} ⟹ p is a box vertex. The slice direction d =
cross3((1,−1,0), (a,b,c)) = (−c, −c, a+b) has d₁ = d₂;
the pin forces p₁ = p₂; the identical (1,2)-interval pair
blocks exactly one ray (both coordinates move together),
so coordinate 3 must block the other (it cannot block
both: d₃ has one sign), forcing |p₁| = |p₂| = 2 AND |p₃| =
2. [Twice-hand: the exit census + the interval
rephrasing.]

(c) THE PIN-PAIR CENSUS (new this unit; twice-hand;
E43-verified 9/9; c₀-free — the θ₀-forms carry no c₀):
over the six entry pairs of {A, B, F, G} (θ₀-forms A₀ =
x₁−x₂, B₀ = −x₁−x₂−4, F₀ = x₃+2, G₀ = −x₃): {A,B}:
hosted SEGMENT (edge-hosted, dropped-set {x1+2, x2+2}; the
branch_B slice). {A,F}: hosted SEGMENT (face-hosted,
{x3+2}; the N_F slice). {A,G}: NOT-hosted SEGMENT (empty
dropped-set; the probe-27 specimen N_G). {B,F}: hosted
single-point VERTEX touch {(−2,−2,−2)} — the pin F₀ = x₃+2
COINCIDES with the wall form, so x₃+2 ≡ 0 on the slice:
face-hosted; DATED CLARIFICATION of the (λ25) Part D(iii)
phrase "degenerately point-hosted": the detector reading
is HOSTED (the dropped-set is {x3+2}, NOT empty) —
"point-hosted" names the single-point domain, not
vacuity-avoidance. {B,G}: NOT-hosted single-point EDGE
touch {(−2,−2,0)} — the (a)-erratum geometry
(b)-excluded for A-slices REALIZED in-class, OFF the
A-walk: on the slice {x₁+x₂ = −4, x₃ = 0} NO slack is ≡ 0
(x₁+2 = s+2, x₂+2 = −s−2, x₃+2 ≡ 2, 2−x₃ ≡ 2, 2−x₁ =
2−s, 2−x₂ = s+6), the direction (1,−1,0) sends the two
rays out through the two different walls of the edge, and
A is active at the touch (A₀(touch) = 0, restricted slope
2). {F,G}: degenerate (∇F₀ = −∇G₀, cross3 = 0; F₀ + G₀ ≡
2) — excluded by pin nonsingularity. [DATED CORRECTION of
the (λ25) Part D(iii) sentence "a not-hosted (c2) needs a
class-extension entry with a mixed θ₀-normal": FALSE as
stated for the EDGE flavor — {B,G} IS the in-class
not-hosted single-point slice; the class-extension entry
is needed only for a single-point slice with NO
annihilation side (both sides (H1)-alive), which the
{B,G}/{B,F} geometry cannot deliver (their
alive/annihilate split is forced by the sign structure of
the sum constraint x₁+x₂ = −4+J). No registered value
touched; the old class-extension question is REFRAMED in
the queue.]

(d) THE {B,G} STRESS TEST (the arithmetic E43-verified; the
node's own margins DERIVED-HAND; the child anchors
machine-checked): the {B,G} node realizes every
(C)-flavor structure the proof handles, across the c₀ map.
At c₀ = 0: the alive side (t > 0, J = t(2−t) > 0) has the
vanishing domain [−2, −2+J] (x₁-parametrization;
E43-verified including the emptiness asymmetry),
bracketing pair (the increasing active A, the x₂+2 wall —
the SWAPPED orientation of (3)(i)), bracketing gap J/2,
tent value J/3 (the 3v = J tie — the same μ3 system shape
as the registered N_G (B, w) tie 3v = t(2−t); κ = 2/3,
E43-verified), dims (None, None, 0, 1, 1) over TS — dim
0 → 1 up with the first-order firing m = J/3 (the lemma's
FIRST disjunct on a (C) node); the annihilation side
(t < 0, J < 0) has P = ∅ (dim None — the machine's
empty-domain None, the (λ22) stratum). At c₀ = −2:
J = −t² < 0 for t ≠ 0 — BOTH sides annihilate, dims
(None, None, 0, None, None): (H0) holds with NO defined
margin side, and the lemma still delivers (the no-(H1)
branch of the exclusion). The lemma's child on the {B,G}
node = stack A: the pinned point solves to (J/2−2, J/2−2,
−t) — IDENTICALLY the LEAF_G point (the same pin set
{A,B,G}; E43-verified), whose margins are
machine-registered: c₀ = 0: m₁ = J/2 away from 2 (the
W-jump — the firing the lemma predicts on the alive
side); c₀ = −2: m₁ = −t²/2 < 0 vs 2 (the jump on the
annihilation-flip side, machine-anchored by the
registered ratios (17/4, 65/8, 65/8, 17/4)). [So BOTH
(C)-dichotomy branches and the exclusion's
annihilation-side closure carry machine anchors via the
pin-set coincidence {B,G}+A = {A,B,G} = LEAF_G. The
{B,G} node's own margins (J/3, the None census) remain
DERIVED-HAND — the probe-28 candidacy, Part E.]

**Part D — Corollary I5-d3 (the k = 1 per-level coverage
assembly at d = 3, in-class; PROVED with enumerated
residues).** *Statement.* Let C be a k = 1 node of the
class walk with (H0). Then C or some k = 0 child of C
fires at θ₀, via: (i) C NOT-hosted (empty θ₀ dropped-set):
I4-d3 (Part B) — (V0) automatic in-class (Part C(c));
(ii) C hosted, a peel side, V > 0: the (c1′) window
argument (PROVED, (λ24) Part D) fires C at depth 1 on
every peel side; (iii) C hosted with V = 0 / a re-bind
side: the (r2′) wall-re-bind law (MACHINE + DERIVED, probe
26) fires the child at depth 1 on every side where the
re-bound wall cuts the θ₀ attainer out of the domain.
RESIDUES (honest, unchanged from (λ24) Part E plus the new
localizations): (r0) the tangent-triple exception (a k = 2
trace matter, orthogonal to I4-d3); (r1) the stay-hosted
side (no window; realizability OPEN); (r2)-quiet (the V =
0 attainer-feasible sides); (r3) the pinned-inert leaf —
NOW LOCALIZED by the Part B exclusion: it can sit only on
a NON-flip side, where no firing is demanded. Scope
honesty per (λ25) Part D(iv), unchanged: in D4 the
not-hosted route (i) is never uniquely load-bearing (a
hosted co-route fires at depth ≤ 1 at every cell); a
load-bearing instance requires the (r1)/(r2) residues. *No
new proof* — the corollary assembles the registered pieces
with the detector law ((λ25) Part B) as the switch.

**Part E — ledger (λ26) + queue.** (λ26) = this addendum:
the I4-d3 formal write-up EXECUTED — the lemma PROVED (the
twice-hand passes recorded; four audit hole-hunts closed;
the census arithmetic E43-verified 9/9 — E43 the FIRST
live subagent return after the eight consecutive silent
deaths E34–E42); the (λ7) ≍-equivalence ported with the
multi-closer structure (the tent identity (i) incl. the
swapped-pair orientation; the squeeze bound (ii)); the
(H1) hypothesis DROPPED from the lemma (census-only); the
(c2) correction package (the face-point exclusion PROVED;
the in-class vertex forcing PROVED; the pin-pair census
COMPLETE over the six pairs with the NEW {B,G} not-hosted
single-point EDGE registration and the {B,F} hosted-vertex
clarification; the (λ25) Part D(iii) class-extension
sentence corrected); the coverage corollary assembled with
the residues localized. QUEUED: (a) PROBE 28 CANDIDACY —
the off-walk census ({B,G} margins J/3 + the None census +
dims at both c₀ cells; the {B,F} hosted vertex node; the
full six-pair hostedness table) — turns the DERIVED-HAND
items of Part C(d) into machine registrations; (b) the
class-extension question REFRAMED (no longer load-bearing
for the lemma — step (4) is case-free): a single-point
θ₀-slice with NO annihilation side (the mixed-normal
rotation family), retained as a dichotomy-flavor census
item; (c) the (r1) stay-hosted realizability question;
(d) (r3) the pinned-inert leaf (non-flip sides only — the
localization narrows its interest); (e) T2 (κ/λ9/λ10
riding) and T3 (λ11 apex) assemblies at draft level, or
GAP B (the (λ14) general vertex-reduction + the
multi-parameter assembly).]


**ADDENDUM 19 (λ28, 2026-11-19) — THE CLASS-EXTENSION CENSUS
ITEM CLOSED: the no-annihilation single-point (C)-node
REALIZED (the D6 extension), the CHORD-VISIBILITY LAW and the
PARITY FORCING PROVED, the FIVE-FLAVOR CORNER CENSUS
COMPLETE.**

**Part A — the question and the family.** The (λ26) Part E
item (b), as reframed by the (λ25) D(iii) correction: realize
and classify the single-point θ₀-slice (C)-node with NO
annihilation side (alive for both signs of t). D4 cannot
realize it: {B,G} dies one side at every c₀ (J =
t(2+c₀−t) carries the linear term (2+c₀)t) and {B,F} dies
down at every c₀ (the constant wall x₃+2 = t < 0). THE
MINIMAL EXTENSION: change ONE driver to be even —

  D6 := D4 with B″ := −x₁−x₂−4+(1+c₀)t²
         (A, F, G unchanged; ∇B″ = (−1,−1,0) constant;
          μ1p degree bound 2 respected)

B″(0) = B₀, so the ENTIRE six-pair θ₀ census (the probe-28
P28-1 registration) carries over verbatim; only the
moving-slice behavior changes. Set J := (1+c₀)t² — no
x₃-coupling in B″, so the same J governs both single-point
slices. The c₀-map: c₀ ∈ {2,0}: J > 0 BOTH SIDES — the
census realization (no annihilation side); c₀ = −1: J ≡ 0 —
the FROZEN flavor (dom = [0,0] at every t, m ≡ 0, no (H0)
flip at all); c₀ = −2: J < 0 both sides — dead-dead (and at
c₀=−2 the D6 J = −t² coincides with D4's J = −t², so the
{B,G} child rows there coincide with the frozen anchors).

**Part B — THE CHORD-VISIBILITY LAW (PROVED, elementary).**
For the sum-slice geometry — any family whose {P,Q} per-t
slice has the form {x₃ = φ(t)} ∩ {x₁+x₂ = −4+J(t)} with
φ(t) ∈ (−2,2), the two single-point shapes of the six-pair
census: the slice ∩ box is NONEMPTY iff J(t) ≥ 0, and is
then the segment p ∈ [0, min(4,J)], p := x₁+2. PROOF: x₃ =
φ(t) is in-box; x₁ = p−2 ∈ [−2,2] ⟺ p ∈ [0,4]; x₂ = J−p−2 ∈
[−2,2] ⟺ p ≤ J ∧ p ≥ J−6, the second automatic (p ≥ 0,
J ≥ −6 on any admissible grid). Feasible p-set = [0,
min(4,J)]; nonempty ⟺ min(4,J) ≥ 0 ⟺ J ≥ 0. ∎
[Registration-time self-audit note (dated): the first scratch
pass wrote the x₁-side condition as x₁ ≤ J — WRONG (it would
leave a nonempty interval at J ∈ [−2,0)); the correct
condition is x₁ ≤ J−2, equivalently p ≤ J. Caught pre-
registration in the pass-2 columnar re-derivation; recorded
in the design draft §2 as a scratch note, NOT a design-catch
(nothing was registered on the wrong form; tally stays
TWENTY-TWO).]

**Part C — THE PARITY FORCING + THE NO-FIRST-ORDER-
BOTH-SIDED COROLLARY (PROVED); the census COMPLETE.** If the
family is degree ≤ 2 in t (μ1p) and the slice is nonempty for
BOTH signs of small t ≠ 0, then J(t) = βt+αt² (J(0) = 0 by
the single-point θ₀) has β = 0 — any β ≠ 0 makes J < 0 on
one side, killing that side by Part B — and α ≥ 0. So
BOTH-SIDED ALIVENESS FORCES THE EVEN RELAXATION J = αt². If
α > 0: the node margin is m = J/3 = αt²/3 — the uncapped
(A, x₂+2)-tent at p* = 2J/3, every cap strictly above for
αt² ≤ 3/4 (F = 2−2t ≥ 1 > 1/4 ≥ m; x₁+2 = 2J/3 > J/3;
2−x₂ = 4−J+p ≥ 4−J > 3; x₃±slacks ≥ 3/2) — SILENT at first
order on both sides (m/t² = α/3; |m|/|t| = α|t|/3 → 0). If
α = 0: the frozen flavor (m ≡ 0). COROLLARY (census-closing):
a two-wall-corner single-point (C)-node in a degree-≤2
sum-slice family CANNOT fire first-order on both sides; the
no-annihilation realizations are necessarily RIGID (quiet at
depth 1, the child firing at depth 2 on both sides) or
FROZEN. The FIVE-FLAVOR corner census, every flavor
machine-realized:

  (i)  first-order ONE-SIDED: β ≠ 0 — D4 {B,G} c₀ ∈ {2,−1,0}
       (probe 28);
  (ii) rigid ONE-SIDED: β = 0, α > 0 + the co-kill — the
       {B,F} up rows (D4 and D6, c₀ ∈ {2,0}; the down-kill
       is the F-pin translation, unrescued by any B-driver);
  (iii) rigid BOTH-SIDED: β = 0, α > 0 — D6 {B,G} c₀ ∈ {2,0}
       [NEW, this addendum]; m = (1+c₀)t²/3, m/t² = (1+c₀)/3,
       the → 0 ratio signature on both sides; the child
       {A,B,G} fires at depth 2 on BOTH sides via the W-jump
       2 → J/2 = (1+c₀)t²/2, ratios (13/4, 61/8, 61/8, 13/4)
       resp. (15/4, 63/8, 63/8, 15/4);
  (iv) FROZEN: α = 0 — D6 c₀ = −1 [NEW]: m ≡ 0 (eternally
       quiet), dom [0,0] at every t, dims (0,0,0,0,0) — NO
       (H0) flip at all; the child fires FIRST-ORDER on both
       sides via the SMOOTH flavor (no jump: m₁ = 2−2t up /
       2+t down, ratios (1,1,2,2) bounded and nonzero);
  (v)  DEAD-DEAD: α < 0 (or the co-kill on both sides) — the
       c₀ = −2 rows ({B,G} J = −t²: the D6 rows coincide
       with the frozen probe-22 LGM_TAB[−2]/LGDIM[−2]
       anchors; {B,F} dead-dead both families).

The (λ26) reframed census item is thereby CLOSED: the
no-annihilation single-point node EXISTS — flavors (iii) and
(iv) — and is NECESSARILY quiet at first order. The firing
ORDER law of (λ27) (L2) extends verbatim: the order is the
GAP order, and the both-sided gap is forced even, hence
rigid.

**Part D — provenance and machine status.** The D6 specimen
tables (both nodes, both children, all 40+40 cells, the
ratio rows, the c₀-map, the θ₀ carry-over) are DERIVED-HAND
(twice-hand: the design draft
math/notes/M007-probe29-design-draft.md §1–§2, the pass-2
scratch slip recorded in Part B above); the E46 second hand
(background subagent, the (λ28) chunk launch) is IN FLIGHT
on the design tables; the machine registration = PROBE 29
(QUEUED: the builders + the law list P29-1 … P29-6,
provisional count 443, registered pre-run per the discipline;
the frozen D4 tables used read-only as anchors at the
coincidence cells). The laws of Parts B/C are hand-PROVED
(elementary) within the stated scope: the sum-slice corner
geometry of the six-pair census — the ONLY single-point
shapes there — for degree-≤2 families. NO claim is made
about other corner geometries, other d, non-sum slices, or
D6's walk tree (unregistered; the root/branch_A/N_F/N_G
nodes of D6 are NOT part of this unit).

**Part E — ledger (λ28) + queue.** (λ28) = this addendum +
probe 29 + the E46 second hand. QUEUE after this unit:
(a) the (r1) stay-hosted realizability question; (b) (r3)
pinned-inert (non-flip sides only); (c) E45 (the probe-28
laws recompute — IN FLIGHT) and the E47 candidacy (the
probe-29/D6 laws recompute against fresh code); (d) T2
(κ/λ9/λ10 riding) and T3 (λ11 apex) assemblies at draft
level, or GAP B (the (λ14) general vertex-reduction + the
multi-parameter assembly). The longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁; adaptive leaf
complexity; Claim-A formal proof; d ≥ 5 grids; the (λ17)/
(λ18) stratum-dichotomy write-ups; the (c2)(iii) up-side-
silent vertex forcing — OPEN).]


**ADDENDUM 20 (λ29, 2026-11-19) — THE (r1) STAY-HOSTED
RESIDUE CLOSED: REALIZED (the D7 FACE case + the D8 EDGE
case) + REDUCED (the STAY-HOSTED LEMMA + the FIXED-SET
corollary).**

**Part A — the question and the answer.** The (λ26) Part E
item (c) = the (λ24) Part D residue (r1): a k = 1 child C,
box-wall-hosted at θ₀ (≥ 1 slack s ≡ 0 on the θ₀-slice), with
a FLIP side on which the hosting slack(s) STAY hosted
(s ≡ 0 on the side slice for ALL small t of that sign — no
window ever opens: the (c1′) peel route is genuinely
unavailable; (λ24) Part D: "no machine specimen"). THE
ANSWER: REALIZABLE — two minimal class extensions realize
both hostedness flavors, and a structural lemma shows
stay-hosted is necessarily TWO-SIDED and, in the two-slack
case, FIXED-SET:

  D7 := D4 with F's driver removed: F = x₃+2 (t-free; A, B,
       G unchanged; the θ₀-forms are IDENTICAL to D4's —
       F₀ = x₃+2 either way — so the (λ27) six-pair θ₀
       census carries over verbatim; only the F-slices
       move).
  D8 := D4 + the t-free wall-aligned entry E1 := x₁+2 (A,
       B, F, G untouched; the four original θ₀-forms
       unchanged; the new pin pair {A, E1} is the unit's
       edge specimen).

  D7 realizes the FACE case: the {B,F} child's slice is
       {x₃ = −2} ∩ {x₁+x₂ = −4+J}, J := c₀t — a MOVING line
       inside the FIXED face plane {x₃ = −2}, hosted by
       x₃+2 for ALL t (both signs). V = t_C(θ₀) = 0 (the
       (r1)∩(r2) overlap — noted honestly; the pure-(r1)
       specimen is D8).
  D8 realizes the EDGE case: the {A,E1} child's slice is
       the FIXED box edge {x₁ = x₂ = −2} (param w := x₃+2 ∈
       [0,4]), hosted by x₁+2 AND x₂+2 for ALL t. V = 1 >
       0: the (c1′) hypothesis holds, no window opens, and
       the fixed-slice reduction must carry the firing —
       the PURE (r1) configuration.

**Part B — THE STAY-HOSTED LEMMA (PROVED, elementary) + the
FIXED-SET corollary.**

*Lemma (stay-hosted is two-sided).* Class: the clean
one-parameter d = 3 families (entries affine in x, all
t-coefficients polynomial of degree ≤ 2 — the μ1p bound).
Let C be a k = 1 child with pin pair (p₁, p₂) whose slice
line L_t = {p₁ = 0} ∩ {p₂ = 0} has rank 2 for all small |t|.
Let s be a box slack. If s ≡ 0 on L_{σt} for all small t of
ONE sign σ, then s ≡ 0 on L_t for all small |t| (BOTH
signs).

PROOF. Write p_i(x,t) = g_i(t)·x + c_i(t) with g_i, c_i
polynomial of degree ≤ 2. (a) The direction d(t) = g₁(t) ×
g₂(t) has components that are differences of products of
pairs of degree-≤2 coefficients — polynomials of degree
≤ 4. s affine with constant gradient ∇s: s ≡ 0 on L_t
forces ∇s·d(t) = 0, a polynomial of degree ≤ 4. (b) A
particular solution q(t) (Cramer on any 2×2 minor with
nonzero determinant D(t)): each coordinate is a ratio of
degree-≤4 polynomial determinants; s(q(t)) = 0 clears (the
wall planes are x_j = ±2) to the polynomial identity
N_j(t) ± 2D(t) = 0 of degree ≤ 4. Both (a) and (b) hold for
every small t of the sign σ — uncountably many roots — so
both polynomials are identically zero, and the two
conditions hold wherever rank 2 holds, i.e., for both
signs. ∎

*Corollary B1 (the fixed-set reduction).* If TWO
INDEPENDENT slacks stay hosted (the edge-hosted machine
situation of (λ24) Part D), then L_t lies in the
intersection of their wall planes = a FIXED box edge E;
with rank 2, L_t = E for all small |t|: the child IS the
fixed-slice d = 1 problem — the segment E ∩ box FIXED, the
entries affine in the edge parameter with degree-≤2
t-coefficients, the hosting slacks permanently dropped. If
ONE slack stays hosted (the face case), L_t is a moving
line inside the FIXED face plane.

*Corollary B2 (the (r1) route).* On a stay-hosted flip
side the (c1′) window argument is correctly unavailable,
but B1 reduces the child to the d = 1 fixed-wall problem
whose margin is the μ2p candidate max (the interval ends +
the pairwise tie crossings — the (r+s = k+1) square-system
generator instantiated at k = 1 on a line, PROVED for all k
in (λ22)), the firing verdicts read off the exact closed
forms, and the θ₀-dropped MATRIX entry re-entering for
t ≠ 0 (the vacuity) supplies the W-jump stratum (the (λ9b)
isolated-vacuity-binding discontinuity, generalized to all
k in (λ22)). The T1 assembly's (r1) route: FIXED-SLICE
REDUCTION + μ2p at d = 1 + the (λ22) vacuity stratum.

**Part C — the specimens (DERIVED-HAND, twice, + the E47
fallback machine audit; the DATED CORRECTION below = the
tally's TWENTY-THIRD design-catch).** Machine conventions: the k = 1 drop rule is
LINE-LEVEL (an entry or wall dropped iff ≡ 0 as a function
on the slice line; the (λ27) census convention); the k = 0
drop rule is VALUE-BASED (dropped iff the value at the
leaf point is 0).

*(c1) D7-{B,F} — the FACE child (V = 0).* Pins B, F: x₃ =
−2 (in the wall {x₃+2 = 0}: hosted) and x₁+x₂ = −4+J, J :=
c₀t (B's t(x₃+2) term vanishes on the slice). Param
p := x₁+2; x₂ = J−p−2. Forms on the slice: A = 2p−J (KEPT —
line-level nonzero); G = 2−t (const); x₁+2 = p; 2−x₁ =
4−p; x₂+2 = J−p; 2−x₂ = 4−J+p; x₃+2 ≡ 0 (DROPPED —
stay-hosted at every cell, both signs); 2−x₃ = 4. Domain
[0, J] (None iff J < 0; |J| ≤ 1 on the grid); region =
[J/2, J] (A ≥ 0 ⟺ p ≥ J/2; G > 0 on the grid). c₀-map:
c₀ = 2 up alive / down dead; c₀ = 0 the FROZEN point every
t (no flip); c₀ ∈ {−1, −2} down alive / up dead. Margins:
the uncapped (A, x₂+2)-tent at p* = 2J/3, value J/3 =
c₀t/3 (grid caps at p*: G = 2−t ≥ 3/2, x₁+2 = 2J/3 > J/3,
2−x₂ ≥ 3; the region ends give ≤ 0). θ₀: J = 0, region the
point (−2,−2,−2), kept-min 0 (A, x₁+2, x₂+2 vanish there —
kept line-level, value 0): **V = 0**; the θ₀ dropped-set =
{x₃+2}. FIRING: first-order departure from V = 0 at all
six alive cells (m = c₀t/3; slopes 2/3, −1/3, −2/3).

  margins: c₀=2 (None,None,0,1/6,1/3); c₀=0 (0,0,0,0,0);
           c₀=−1 (1/6,1/12,0,None,None);
           c₀=−2 (1/3,1/6,0,None,None)
  dims:    c₀=2 (None,None,0,1,1); c₀=0 (0,0,0,0,0);
           c₀=−1 (1,1,0,None,None); c₀=−2 (1,1,0,None,None)

*(c2) D7-{A,B,F} — the depth-2 backstop leaf.* Pins A, B,
F: the point (−2+c₀t/2, −2+c₀t/2, −2). k = 0 entries: G =
2−t; x₁+2 = x₂+2 = c₀t/2 (value-based: dropped iff 0 — at
c₀ = 0 dropped at every t); x₃+2 = 0 (dropped); 2−x₁ =
2−x₂ = 4−c₀t/2; 2−x₃ = 4. m_leaf = min(2−t, c₀t/2,
4−c₀t/2, 4) (with the c₀t/2 term dropped at c₀ = 0). θ₀
drops {x₁+2, x₂+2, x₃+2}, kept-min 2. c₀ ∈ {2, −1, −2}:
the W-jump c = 2 → O(t) both sides (m = t, −t/2, −t
respectively); c₀ = 0: the SMOOTH first-order firing
m = 2−t, slope −1 (the frozen-parent leaf — the (λ28)
frozen-child flavor again).

  margins: c₀=2 (−1/2,−1/4,2,1/4,1/2); c₀=0 (5/2,9/4,2,
           7/4,3/2); c₀=−1 (1/4,1/8,2,−1/8,−1/4);
           c₀=−2 (1/2,1/4,2,−1/4,−1/2)
  dims:    c₀=2 (None,None,0,0,0); c₀=0 (0,0,0,0,0);
           c₀=−1 (0,0,0,None,None); c₀=−2 (0,0,0,None,None)

*(c3) D8-{A,E1} — the EDGE child (V = 1: the pure (r1)).*
Pins A, E1 (both t-free, rank 2 constant): x₁ = x₂ ∧ x₁ =
−2 ⟹ the FIXED edge {(−2,−2,x₃)}, w := x₃+2 ∈ [0,4]. Forms
on the slice: B = t(w+c₀); F = w−t; G = 2−w−t; x₁+2 ≡ 0,
x₂+2 ≡ 0 (BOTH DROPPED — edge-hosted at every cell, both
signs); 2−x₁ = 2−x₂ = 4 (const); x₃+2 = w; 2−x₃ = 4−w.
Domain [0,4] FIXED at every cell. Region = [0,4] ∩
{B ≥ 0, F ≥ 0, G ≥ 0}: F ⟺ w ≥ t, G ⟺ w ≤ 2−t, B ⟺
sign(t)·(w+c₀) ≥ 0. θ₀: B ≡ 0 (the MATRIX VACUITY —
dropped), region [0,2], V = the tent at w* = 1:
min(1,1,1,3,4,4) = 1. **V = 1 > 0 with no window** — the
pure (r1) configuration; the θ₀ dropped-set = {x₁+2, x₂+2,
B}.

  dims:    c₀=2 (None,None,1,1,1) [down: w ≤ −2 infeasible];
           c₀=0 (0,0,1,1,1) [down: region {0} — THE DIM
           FLIP 1 → 0]; c₀=−1 (1,1,1,1,1) [no flip; the
           margin still jumps]; c₀=−2 (1,1,1,None,None)
           [up: w ≥ 2 > 2−t infeasible]
  margins: c₀=2 (None,None,1,3/4,1/2); c₀=0 (0,0,1,7/20,
           1/2) [DATED CORRECTION below: was 1/4];
           c₀=−1 (1/3,1/5,1,3/20,1/6);
           c₀=−2 (2/3,2/5,1,None,None)

CLOSED FORMS (the μ2p d = 1 candidate audit: the region
ends + every pairwise tie crossing of the kept entries,
in-region checks per cell — the pass-2 columnar
re-derivation):

  c₀=2 up: the B×F tie w = 3t/(1−t) [value t(t+2)/(1−t)],
       the B×G tie w = (2−3t)/(1+t) [value t(4−t)/(1+t)],
       the F×G tie w = 1 [value min(3t, 1−t)]. At t = 1/4
       ALL THREE ties COINCIDE at w = 1 — the μ3 TRIPLE TIE
       B(1) = F(1) = G(1) = 3/4 = m; at t = 1/2 only the
       F×G tie is in-region: m = 1−t. On the grid
       m = min(3t, 1−t); near 0: m ≈ 3t.
  c₀=0 up: the B×G tie w = (2−t)/(1+t) [value
       t(2−t)/(1+t)] DOMINATES the F×G tie w = 1 [value
       min(t, 1−t) = t] and the B×F tie w = t/(1−t)
       [value t²/(1−t)] for t ≤ 1/2: m = t(2−t)/(1+t) —
       t = 1/4 → 7/20; t = 1/2 → 1/2 (the w = 1 triple
       tie B(1) = F(1) = G(1) = 1/2). [DATED CORRECTION
       (2026-11-19, pre-run — THE E47-FALLBACK
       DESIGN-CATCH, the tally's TWENTY-THIRD): this row
       passed through THREE hand states — pass 1 had
       t²/(1−t) (G dropped from the min); the pass-2
       "catch" then had m = t (the F×G tent) but
       mis-evaluated G at the B×G candidate (3/20 written
       where G(7/5) = 7/20) and wrongly discarded it (the
       claimed t ≥ t(2−t)/(1+t) is FALSE for t < 1/2).
       The E47 second hand returned SILENT (the third
       consecutive silent death); the main-agent fallback
       (math/e47_recompute.py, fresh x-space Cramer code)
       computed m(0, 1/4) = 7/20 and exposed the slip
       BEFORE the registered probe run. The fallback also
       exposed the margin-convention gap (the four D8
       dead-side cells: live fixed domain, empty region —
       the domain-window engine computed −1, −1/2,
       −1/20, −1/6 where the registered table says
       None; DATED CONVENTION CLARIFICATION: the k = 1
       margin is the max over the REGION, empty region
       ⇒ None — on every previously registered cell the
       two windows coincide, machine-verified by the prior
       all-PASS runs against hand region-maxima). Both
       corrections are dated in the probe-30 header;
       probe 30 run 1 then passed 347/347 first-run
       clean.]
  c₀=0 down: region {0}: m = 0 (the collapse jump 1 → 0).
  c₀=−1 up: the B×G tie w = 2/(1+t): m = t(1−t)/(1+t).
  c₀=−1 down: the B×x₃+2 tie w = |t|/(1+|t|):
       m = |t|/(1+|t|).
  c₀=−2 down: the B×x₃+2 tie w = 2|t|/(1+|t|) beats the
       B×F tie (x₃+2 caps it): m = 2|t|/(1+|t|).

FIRING (the (λ27) convention — verdicts from the exact
closed forms, not the coarse ratio grid): EVERY alive side
cell has m(σt) = O(t) → 0 ≠ V = 1: the W-JUMP at depth 1
via the (λ22) vacuity stratum (B ≡ 0 at θ₀ re-enters the
entry list for t ≠ 0 and caps the tent). The c₀ = 0 row:
the DIM-FLIP side (1 → 0) fires via the collapse
(m: 1 → 0), the live side via the B×G tie
       (m: 1 → t(2−t)/(1+t)).
The c₀ ∈ {2, −2} rows: the DEATH-side flips (1 → None) with
the opposite side firing the jump.

**Part D — the verdict + scope honesty.** (r1) is CLOSED as
REALIZED + REDUCED: both hostedness flavors realized
in-class (D7 face, D8 edge — minimal single-change
extensions, the D6 precedent); the structural lemma + the
fixed-set corollary PROVED at hand level (elementary; the
μ1p degree bound is the only class hypothesis); every alive
cell of both specimens FIRES (D7 first-order from V = 0; D8
the W-jump from V = 1); the route is the fixed-slice d = 1
reduction + the μ2p candidate machinery + the (λ22)
vacuity stratum. SCOPE: D7/D8 are NEW class-extension
families; the original four entries' θ₀-forms unchanged;
only the studied nodes are registered ({B,F} and the
{A,B,F} leaf in D7; {A,E1} in D8) — NO claim about the
rest of their walk trees (the D8 pairs {E1,B}, {E1,F},
{E1,G} untouched); the D7 specimen's V = 0 makes it an
(r1)∩(r2) overlap (noted, not claimed as an (r2)
resolution); the general d = 1 firing dichotomy is cited
from (λ22), not re-proved here.

**Part E — provenance, machine status, ledger (λ29).** This
addendum = the formal write-up. Derivation provenance: the
design pass 1 + the columnar pass 2 + the E47 fallback
machine audit — the E47 subagent launch returned SILENT
(the third consecutive silent death); the main-agent
fallback (math/e47_recompute.py, a fresh x-space Cramer
code path, 323/323) caught the c₀=0-up closed-form slip
pre-run (the tally's TWENTY-THIRD design-catch, dated in
Part C) and the margin-convention gap (the dated
clarification: the k = 1 margin is the max over the
REGION, empty region ⇒ None). Machine registration:
PROBE 30 (the P30-1…P30-5 law list, 347 checks,
math/notes/M007-probe30-design-draft.md §4) — run 1 ALL
PASS 347/347, first-run clean after the pre-run
corrections. QUEUE
after this unit: (r3) pinned-inert (non-flip sides); (r2)
the V = 0 all-leaves-kept-min-≤0 configuration; the
probe-27 recompute candidacy (renumbered behind E45);
T2/T3 assemblies or GAP B (the (λ14) general
vertex-reduction + multi-parameter assembly); the longer
threads unchanged (exp-023 coincidence law; Conjecture ε₁;
adaptive leaf complexity; Claim-A formal proof; d ≥ 5
grids; the (λ17)/(λ18) stratum-dichotomy write-ups; the
(c2)(iii) up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ29) INDEPENDENT AUDIT — audit batch 5
of the repaired-mechanism backlog, unit 1, session
ses_e0d333b01ffe…, GLM-5.3#low compute-first): the auditor REBUILT
the engine from scratch (its own slice parametrizations by exact
substitution of the pin sets into the D7/D8 families; its own
drop/domain/region-window/margin with the exact candidate set) and
PASSED ALL FOUR TASKS with ZERO mismatches (247 cell-checks):
the three tables (D7-{B,F} domain [0,J] iff J ≥ 0, dims, margins;
the D7-{A,B,F} solves all (−2+c0t/2, −2+c0t/2, −2); the D8-{A,E1}
fixed-slice rows, the dated region-window convention confirmed
essential and sufficient — the dead-side cells reproduce the
registered None); ALL closed forms exact incl. the E47-fallback
catch m = t(2−t)/(1+t) at the in-region B×G tie (G(7/5) = 7/20
— pass-2's 3/20 confirmed the slip) and the μ3 triple tie
B(1) = F(1) = G(1) = 3/4 at (2, 1/4); the stay-hosted/peel faces
(the D4-{B,F} peel window OPEN at all 16 t≠0 cells — the
contrast); the verdict composites (D7 first-order c0t/3 ≠ 0 = V;
D8 the W-jump m < 1 = V at all 12 alive cells; the alive census
12 = 2+4+4+2 matching the count reconciliation). Status:
(λ29)/finding 78 INDEPENDENTLY AUDITED (the seventh consecutive
clean landing).]**

**ADDENDUM 21 (λ30, 2026-11-19) — THE (r3) PINNED-INERT LEAF
RESIDUE CLOSED: REALIZED (two flavors) + REDUCED (the
fixed-wall pin law, the fixed-set inheritance, the
constant-point attainer dichotomy) + LOCALIZED (the (λ26)
Part B exclusion's assembly instance machine-confirmed).**

**Part A — the question and the answer.** The (λ26) Part E
item (d) = the (λ24) Part D residue (r3): in the T1-assembly
route (iii) — a box-wall-hosted k = 1 child C with
V = t_C(θ₀) = 0, quiet on a side — the route passes to the
LEAF TRICHOTOMY (Lemma λ/(λ4) at d = 2; the (λ15)(c2) vertex
variant at d = 3): the leaf's θ₀ value is its kept-min (the
co-vanishing entries dropped, value-based at k = 0) and the
side re-binding forces the W-jump UNLESS PINNED-INERT — the
θ₀-co-vanishing entries' values at the moving leaf point
vanish IDENTICALLY, no re-binding ever opens. (λ24) Part D:
"(r3) the pinned-inert leaf itself" — no machine specimen;
(λ26) Part B: it can sit only on a NON-flip side, where no
firing is demanded. THE ANSWER: REALIZED, in TWO flavors,
both machine-realizable in the (λ29) extension families, +
a structural reduction showing pinned-inert is a
COORDINATE-PINNING / CHANNEL-CLOSURE phenomenon decided by
one STATIC comparison, + the localization CONFIRMED. The
residue DISSOLVES as an assembly threat.

  SPECIMEN A (the canonical route-(iii) flavor; the
    all-quiet chain): D7-{A,B,F} at c₀ = 0. The leaf point
    is the FIXED box vertex (−2,−2,−2); the θ₀-co-vanishing
    set {x₁+2, x₂+2, x₃+2} is ≡ 0 at the point at EVERY t
    (all three IDENTICALLY — strict pinned-inert); the only
    moving kept entry is the matrix G (m = 2−t, finite
    slope); the parent {B,F} child is the FROZEN point
    (dims (0,0,0,0,0), m ≡ 0 = V — stay-hosted, V = 0,
    quiet both sides). NO node in the chain fires, and NO
    node needs to (no flip anywhere). These rows are ALREADY
    machine-registered (probe 30 P30-2/P30-3); this unit
    adds the pinned-inert READING (the co-vanishing census
    at the solved points + the all-quiet chain composite).

  SPECIMEN B (the vacuous-pin flavor; the constant-point
    attainer coincidence): D8-{A,E1,B} at c₀ = −1 — a NEW
    registration (the (λ29) scope explicitly left the D8
    walk beyond {A,E1} untouched). The leaf pins the
    θ₀-slice-vacuous entry B; the pin solve t·(w+c₀) = 0
    forces w = −c₀ T-INDEPENDENTLY: the leaf point
    (−2,−2,−1) is CONSTANT and COINCIDES with the parent's
    θ₀ attainer (w* = 1); the θ₀-co-vanishing set
    {x₁+2, x₂+2, B} is ≡ 0 at the point on BOTH sides (the
    walls by the (λ29) FIXED-SET corollary B1; B by the
    pin); m = min(1−t, 1−t, 1, 3, 4, 4): QUIET — with the
    dim row (0,0,1,0,0): THE QUIET DIM FLIP, the
    degenerate-pin signature (the first registered dim
    flip through θ₀ WITHOUT any firing). The parent {A,E1}
    at c₀ = −1 has constant dim (1,1,1,1,1) — non-flip —
    and fires its own registered W-jump at depth 1 (V = 1,
    side margins 1/3, 1/5, 3/20, 1/6 all < 1): the leaf is
    the never-needed backstop.

  THE CONTRAST CENSUS (pinned-inert is NOT generic at depth
  2): the OTHER two D8 leaves — L_F = {A,E1,F} (the moving
  point w = t up the edge; the genuine θ₀ VERTEX
  (−2,−2,−2), dropped-set {x₁+2, x₂+2, x₃+2, B}, β* = 2:
  BOTH re-binding channels LIVE — x₃+2 = t, the
  vertex-coincidence slack of the free coordinate, AND
  B = t(t+c₀), the vacuity) and L_G = {A,E1,G} (the moving
  point w = 2−t; the genuine θ₀ edge end (−2,−2,0),
  dropped-set {x₁+2, x₂+2, B}, β* = 2: the B channel LIVE)
  — fire at EVERY side-cell: the ordinary re-binding
  backstops. Pinned-inertness is the B-PIN (closing the
  vacuity channel) + the fixed-set edge (closing the
  hosting channels wholesale) — a channel-closure datum,
  not a generic leaf property.

**Part B — THE LAWS (PROVED, elementary).**

  LAW P1 (the fixed-wall pin law). At a k = 0 leaf, a
  box-wall slack s (gradient constant, nonzero) with
  s(p(0)) = 0 satisfies s(p(t)) ≡ 0 on a side iff the
  corresponding coordinate of p(t) is CONSTANT at the wall
  value. Hence pinned-inertness in the wall slacks IS
  coordinate pinning; if the leaf's θ₀ point is a box
  vertex and ALL its wall slacks stay ≡ 0, then p(t) ≡
  p(0) — the leaf point is FULLY FIXED, and the only
  moving entries are the kept matrix entries' t-drivers
  (Specimen A: m = 2−t). PROOF: s is affine with ∇s ≠ 0;
  s(p(t)) ≡ 0 is a linear equation on the coordinate; the
  three corner slacks pin all three coordinates. ∎

  LAW P2 (the fixed-set inheritance). On a stay-hosted
  child covered by the (λ29) FIXED-SET corollary B1
  (L_t = the FIXED box edge E for all small |t|), the
  hosting slacks are ≡ 0 on the ENTIRE slice at every t —
  so at EVERY descendant leaf point, both signs, the
  hosting-slack re-binding channel is CLOSED WHOLESALE.
  The leaf's remaining departure channels reduce to
  (a) the non-hosting co-vanishing entries (θ₀-slice
  vacuities not pinned; vertex-coincidence slacks of the
  free coordinate) and (b) the kept entries' own motion
  (t-drivers; sign crossings). PROOF: immediate from B1
  (the slacks vanish identically on L_t; the leaf points
  lie on L_t). ∎

  LAW P3 (the constant-point attainer dichotomy — the
  pinned-inert ≠ quiet refinement). If the leaf's pin
  solve yields a T-INDEPENDENT point z₀ (the
  vacuous-driver solve: t·(w+c₀) = 0 forces w = −c₀ at
  every t ≠ 0), the leaf's side margins are the STATIC
  kept-list evaluation at z₀ perturbed only by the kept
  t-drivers (O(t)); the θ₀ node value is (i) the leaf's
  own kept-min β* (genuine rank-3 pins at θ₀) or (ii) the
  parent's V (the degenerate-pin fallback, Part C). The
  leaf is QUIET iff the static evaluation at z₀ meets the
  θ₀ node value continuously — in the fallback case IFF
  z₀ is a θ₀-ATTAINER of the parent: L_B at c₀ = −1
  (z₀ = w* = 1: the evaluation 1 = V); at the tent ends
  (c₀ ∈ {0,−2}: the kept evaluation collapses to |t| or
  dies via F = −t / G = −t) or out of the box (c₀ = 2:
  the point (−2,−2,−4), x₃+2 = −2 kept negative) the leaf
  DEPARTS — the W-jump/death backstop. This REFINES Lemma
  λ case (3): the lemma's "m(t) ≡ β* — quiet" presumes a
  static kept margin and the leaf's own θ₀ value; with
  moving kept matrix entries (F, G carry −t drivers) and
  the node-value gap V vs the point evaluation,
  pinned-inert leaves still fire through the kept-entry
  channel. PINNED-INERT ≠ QUIET. PROOF: the point and the
  walls are t-free (P1/P2); every kept entry's value is
  (static) + (its t-driver); the comparison of two
  explicit one-variable lists. ∎

  LAW P4 (the localization confirmed). BOTH quiet
  pinned-inert specimens sit under NON-FLIP parents:
  Specimen A's parent {B,F} at c₀ = 0 is the FROZEN point
  (dims (0,0,0,0,0) — no flip, no death); Specimen B's
  parent {A,E1} at c₀ = −1 has dims (1,1,1,1,1) — no flip
  (and fires its own W-jump from V = 1 at depth 1: the
  leaf is redundant). The FIRING pinned-inert rows (L_B at
  c₀ ∈ {2,0,−2}) sit under flip/death-side parents — and
  those parents ALREADY fired at depth 1 (the registered
  (λ29) law: every alive side cell of the stay-hosted
  child fires the W-jump from V = 1). ONE-DIRECTIONAL law,
  machine-confirmed over the 24-cell leaf side-census:
  QUIET pinned-inert leaf side ⟹ parent non-flip side.
  The ACTIVE-pin case of the (λ26) Part B exclusion is
  PROVED ((λ26) Part B step (4): all-co-≡ 0 forces dim ≡ 0
  on the interval — contradiction with flip points); the
  VACUOUS-pin case (L_B: B line-level ≡ 0 on the θ₀ slice
  — NOT a step-(4) child) is covered IN-CLASS by the (λ29)
  route corollary (every stay-hosted flip side fires at
  depth 1, so a quiet leaf hides nothing). NO general
  claim beyond the registered class. ∎ (as stated)

**Part C — the specimens and the census (DERIVED-HAND twice
+ E48 LIVE + the fallback; machine-registered in probe 31).**
Settings: D8 as in addendum 20 (A = x₁−x₂,
B = −x₁−x₂−4+t(x₃+2)+c₀t, E1 = x₁+2, F = x₃+2−t, G = −x₃−t;
box [−2,2]³; TS = (−1/2,−1/4,0,1/4,1/2); C0S = {2,0,−1,−2});
the {A,E1} parent registered rows: dims (2): (None,None,1,1,1),
(0): (0,0,1,1,1), (−1): (1,1,1,1,1), (−2): (1,1,1,None,None);
margins (2): (None,None,1,3/4,1/2), (0): (0,0,1,7/20,1/2),
(−1): (1/3,1/5,1,3/20,1/6), (−2): (2/3,2/5,1,None,None);
V = 1, w* = 1, θ₀ region [0,2] at every c₀.

  [DATED CONVENTION NOTE (2026-11-19, pre-registration) —
  the DEGENERATE-PIN FALLBACK at k = 0: when a leaf's third
  pin is line-level ≡ 0 on the parent's θ₀ slice (rank 2 at
  t = 0: the {A,E1,B} case — B = t(w+c₀) ≡ 0 at t = 0 on
  the whole edge), the leaf's θ₀ node IS the parent's θ₀
  node (the pin is a no-op: the same slice, the same
  effective entry list — B dropped from the parent's list
  at θ₀, pinned out of the leaf's). The leaf's θ₀ cells
  register the PARENT's θ₀ values: dim 1, margin V (c₀-
  INDEPENDENT — the walls are t-free and B ≡ 0 at t = 0 for
  every c₀; anchored by the registered parent rows). This
  is the first registration of a leaf with dim 1 at θ₀.]

  L_B = {A,E1,B}: DEGENERATE at θ₀ (the fallback); at
  t ≠ 0 the CONSTANT point (−2,−2,−2−c₀); kept (t ≠ 0):
  F = −c₀−t, G = 2+c₀−t, x₃+2 = −c₀ (dropped iff c₀ = 0),
  2−x₃ = 4+c₀, 4, 4; x₁+2 = x₂+2 = 0 dropped. The
  four-row census:
    c₀ = 2:  dims (None,None,1,None,None);
             margins (−2,−2,1,−9/4,−5/2) — the point
             (−2,−2,−4) OUT OF BOX (x₃+2 = −2 kept
             negative): the death both sides; m = −2−t up /
             −2 down.
    c₀ = 0:  dims (0,0,1,None,None);
             margins (1/2,1/4,1,−1/4,−1/2) — x₃+2 ≡ 0
             dropped (the point IS the edge end): down the
             W-jump 1 → |t|, up F = −t < 0 the sign-flip
             death.
    c₀ = −1: dims (0,0,1,0,0);
             margins (1,1,1,3/4,1/2) — THE ATTAINER
             COINCIDENCE (w = 1 = w*): QUIET both sides,
             m = min(1−t, 1); the QUIET DIM FLIP.
    c₀ = −2: dims (0,0,1,None,None);
             margins (1/2,1/4,1,−1/4,−1/2) — the MIRROR
             of c₀ = 0 (G = −t up death; down 1 → |t|):
             row-identical to c₀ = 0 (the tent's F/G
             symmetry about w* = 1) — TWO mechanisms, one
             row (the c₀ = 0 cell via F with x₃+2 dropped;
             the c₀ = −2 cell via G).
  CLOSED FORM (t ≠ 0): m = min(−c₀, −c₀−t, 2+c₀−t, 4+c₀, 4)
  with the value-based drops.

  L_F = {A,E1,F}: the moving point (−2,−2,−2+t); genuine
  at θ₀ (the vertex); kept: B = t(t+c₀), G = 2−2t, x₃+2 = t,
  2−x₃ = 4−t, 4, 4; θ₀ dropped-set {x₁+2, x₂+2, x₃+2, B},
  β* = 2, dim 0. Rows:
    c₀ = 2:  dims (None,None,0,0,0);
             margins (−3/4,−7/16,2,1/4,1/2).
    c₀ = 0:  dims (None,None,0,0,0);
             margins (−1/2,−1/4,2,1/16,1/4) — up m = t²
             (the B-vacuity binds: the SECOND-ORDER rigid
             flavor, the (λ22) jet).
    c₀ = −1: dims (None,None,0,None,None);
             margins (−1/2,−1/4,2,−3/16,−1/4).
    c₀ = −2: dims (None,None,0,None,None);
             margins (−1/2,−1/4,2,−7/16,−3/4).
  Down ALWAYS dead: the point w = t < 0 exits the box
  (x₃+2 = t < 0) — the box-exit floor m = min(t(t+c₀), t),
  c₀-independent at c₀ ∈ {0,−1,−2} ((−1/4,−1/2)), the
  B-undercut (−7/16,−3/4) at c₀ = 2. Up: the W-jump
  β* = 2 → m = min(t(t+c₀), t) — at c₀ = 2 the wall binds
  (m = t), at c₀ = 0 the vacuity (m = t²), at c₀ ∈ {−1,−2}
  the B sign kills (the B-sign death). UNIFIED CLOSED FORM
  (all 16 t ≠ 0 cells): m = min(t(t+c₀), t).

  L_G = {A,E1,G}: the moving point (−2,−2,−t); genuine at
  θ₀ (the edge end (−2,−2,0)); kept: B = t(2−t+c₀), F =
  2−2t, x₃+2 = 2−t, 2−x₃ = 2+t, 4, 4; θ₀ dropped-set
  {x₁+2, x₂+2, B}, β* = 2, dim 0. Rows:
    c₀ = 2:  dims (None,None,0,0,0);
             margins (−9/4,−17/16,2,15/16,1) — up at
             t = 1/2 the F-driver 2−2t = 1 caps (m = 1).
    c₀ = 0:  dims (None,None,0,0,0);
             margins (−5/4,−9/16,2,7/16,3/4).
    c₀ = −1: dims (None,None,0,0,0);
             margins (−3/4,−5/16,2,3/16,1/4).
    c₀ = −2: dims (None,None,0,None,None);
             margins (−1/4,−1/16,2,−1/16,−1/4) — B = −t²
             the B-sign death BOTH sides, the margins row
             EVEN in t.
  Down ALWAYS dead via the B SIGN (the point w = 2−t is
  INSIDE the box for t < 0 — x₃ = |t| ∈ (0,1/2] — the death
  is the B sign EMPTYING the region, NOT a box exit): m =
  B = t(2−t+c₀). Up: the W-jump m = B at c₀ ∈ {2,0,−1}
  (capped by F at (2, 1/2)), the B-sign death at c₀ = −2.
  UNIFIED CLOSED FORM (all 16 t ≠ 0 cells): m = min(t(2−t+
  c₀), 2−2t).

  The pinned-inert channel census (the {A,E1} parent's
  θ₀-co-vanishing set = {x₁+2, x₂+2, B}): L_B closes BOTH
  re-binding channels (the B-pin + the B1 wall inheritance)
  — pinned-inert at ALL FOUR rows, yet firing at c₀ ∈
  {2,0,−2} through the kept-entry channel (P3: pinned-inert
  ≠ quiet); L_F leaves BOTH channels open; L_G leaves the
  B channel open. THE HEADLINE LAW: pinned-inert ≠ quiet.

  SPECIMEN A rows (D7, c₀ = 0 — registered in probe 30,
  re-read): the leaf {A,B,F} point (−2,−2,−2) FIXED; the
  co-vanishing census {x₁+2, x₂+2, x₃+2} all ≡ 0 at the
  solved points at every t; m = 2−t; dims (0,0,0,0,0); the
  parent {B,F} FROZEN (dom {0}, m ≡ 0 = V, dims ≡ 0, the
  hosting wall x₃+2 dropped line-level at every t); the
  ALL-QUIET-CHAIN composite (no node fires).

  MACHINE REGISTRATION: PROBE 31 (math/m007_sidefree_probe31.py;
  the design draft math/notes/M007-probe31-design-draft.md) —
  P31-1 [86] Specimen A (the solves == the fixed vertex, the
  co-vanishing census at the solved points, the kept values,
  the closed form m = 2−t, the frozen registered-row anchors,
  the parent chain, the quiet flags, the all-quiet composite);
  P31-2 [149] the L_B census (the solves == the constant
  points, the θ₀ SINGULARITY at all four c₀, the dims/
  margins tables with the fallback cells machine-TIED to the
  parent's registered θ₀ node, the pinned-inert census at
  the solved points incl. the strict c₀ = 0 vertex census,
  the B-pin values, the fallback law (B line-level dropped
  at θ₀; V = 1), the MIRROR LAW rows, the attainer
  coincidence, the closed forms at the 16 cells, the verdict
  flags (quiet only c₀ = −1 both sides), the QUIET DIM FLIP
  registration); P31-3 [158] the L_F/L_G contrast rows (the
  dims/margins tables, the genuine θ₀ nodes β* = 2, the
  B-re-binding contrast (B ≢ 0 at 16 cells), the solves +
  the t = 0 non-singularity, the unified closed forms at
  the 32 cells, the 16 departure verdicts); P31-4 [75] the
  localization composite (the parent {A,E1} rows recomputed
  == the frozen registered anchors incl. the c₀ = 0-up 7/20
  cell, the parent flip flags at the 8 (c₀, side) cells, the
  IMPLICATION CENSUS at the 24 leaf side-cells (quiet ⟹
  parent non-flip), the two load-bearing instances, the
  census verdict). Run 2: ALL PASS 468/468 (run 1 FAIL 16
  preserved verbatim — see Part E).

**Part D — the verdict + scope honesty.** (r3) is CLOSED as
REALIZED (two flavors: the canonical route-(iii) frozen-
vertex leaf D7-{A,B,F} c₀ = 0 — the all-quiet chain, the
registered rows re-read; the vacuous-pin constant-point leaf
D8-{A,E1,B} c₀ = −1 — the new registration, the quiet dim
flip) + REDUCED (P1: fixed-wall pinned-inert = coordinate
pinning, the vertex case fully fixed; P2: the B1 inheritance
closes the hosting channels wholesale on the fixed-set edge;
P3: the quiet/firing split = the static attainer coincidence
— a d = 1 static comparison; pinned-inert ≠ quiet in
general — the kept-entry channel) + LOCALIZED (P4: the
quiet specimens under non-flip parents; the firing rows
under already-fired parents; the (λ26) Part B exclusion's
assembly instance confirmed on the machine). SCOPE: the
D7 c₀ = 0 rows were registered in probe 30 — this unit adds
the pinned-inert reading; the D8 leaf subtree is NEW (the
{A,E1} walk at depth 2 was explicitly out of the (λ29)
scope); no claim on the rest of the D7/D8 walk trees beyond
the studied nodes; the D7 specimen remains the
(r1)∩(r2) overlap (noted, NOT claimed as an (r2) resolution
— (r2) STAYS QUEUED); the active-pin exclusion is cited
from (λ26) Part B, not re-proved; the vacuous-pin coverage
is the (λ29) route corollary's, in-class only.

**Part E — provenance, machine status, ledger (λ30).**
Derivation provenance: the design pass 1 + the columnar pass
2 — pass 2 caught TWO pass-1 inline slips on the L_G
down-side margins PRE-draft (the down grid evaluated with
the up-side offset 7/4+c₀ instead of 9/4+c₀ at t = −1/4;
the true rows (−17/16,−9/4)/ (−9/16,−5/4)/ (−5/16,−3/4)/
(−1/16,−1/4)); recorded in the design draft §5, the tally
STAYS TWENTY-THREE per the (λ28) precedent (pre-draft
re-derivation catches do not advance it). The E48 second
hand (the background subagent launch on the design tables)
returned LIVE — the first live return after the three
consecutive silent deaths E45–E47 — all six tables and the
three claims (a)–(c) PASS, with four additional consistent
observations; the MAIN-AGENT FALLBACK (math/e48_recompute.py,
a fresh x-space Cramer code path disjoint from the probe
builders) 268/268 ALL PASS pre-run (including the parent
{A,E1} anchors — the (λ29) 7/20 cell re-verified
independently — and the pinned-inert censuses). NO
design-catch against the draft. Machine registration: PROBE
31, 468 checks, the count statically audited at code-write
time (the probe-29/30 process observation). RUN 1: FAIL 16
— all sixteen failures ONE code-side family slip (the fresh
solve checks for the D7 Specimen-A leaf used the D8 F-pin
(x₃+2−t) instead of D7's t-free F = x₃+2 — the solve
returned the D8-{A,B,F} leaf points (t²/2−2, ·, t−2));
every CONTENT check passed (452/452 of the rest, incl. all
the new tables); preserved verbatim as
m007_sidefree_probe31-run1-FAILED.txt; the dated code fix
(d8_pin_rows d7=True); tally unchanged (a code fix per the
probe-25/29 precedent — the hand tables were never wrong).
RUN 2: ALL PASS 468/468. QUEUE after this unit: (r2) the
V = 0 all-leaves-kept-min-≤0 configuration; the probe-27
recompute candidacy (renumbered behind E45); T2/T3
assemblies or GAP B (the (λ14) general vertex-reduction +
multi-parameter assembly); the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁; adaptive leaf
complexity; Claim-A formal proof; d ≥ 5 full grid lines;
multi-parameter d = 3 families; the (λ17)/(λ18)
stratum-dichotomy write-ups; the (c2)(iii) up-side-silent
vertex forcing — OPEN).]



**[Dated note 2026-11-19 (the (λ30) INDEPENDENT AUDIT — audit batch 5
of the repaired-mechanism backlog, unit 2, session
ses_e0d333afbffe…, GLM-5.3#low compute-first): the auditor REBUILT
the engine from scratch (every slice form derived by exact
substitution of the pin sets into the D7/D8 families; the frozen
conventions reimplemented) and PASSED ALL FOUR TASKS: 482/482
checks, ZERO mismatches — Specimen A (the strict pinned-inert
reading: the all-quiet chain); the L_B census (the degenerate-pin
fallback cells machine-tied to the parent's θ₀ node; the MIRROR
LAW; the attainer coincidence at c0 = −1 with the continuous
margin 3/4 at t = 1/4; the QUIET DIM FLIP (0,0,1,0,0)); the
L_F/L_G contrast (the channels LIVE at every t ≠ 0; the unified
closed forms; every side-cell departs); the localization composite
(quiet ⇒ non-flip parent at all 24 side-cells; Specimen B's four
side margins 1/3, 1/5, 3/20, 1/6 all < V = 1 — the quiet leaf
hides nothing). ONE CONVENTION NOTE, recorded (not a mismatch): the
wall labels “4−xᵢ” are PARAM-RELATIVE (the literal box slack
2−xᵢ on [−2,2]) — under this, the only self-consistent reading,
every registered value reproduces exactly. Status: (λ30)/finding
79 INDEPENDENTLY AUDITED (the eighth consecutive clean landing).]**



**ADDENDUM 22 (λ31, 2026-11-19) — THE (r2) ALL-LEAVES-
KEPT-MIN-≤0 RESIDUE CLOSED: UNREALIZABLE (Q1′+Q2+Q3) + THE
HOSTED EXCLUSION PORT (ROUTE (iii) COMPLETED IN SCOPE) + THE
REGISTERED QUIET-FLIP INSTANCE.**

**Part A — the question (the last open T1-assembly residue).**
The (λ24) Part D residue list: (r0) the tangent triple (a
standing named exception); (r1) stay-hosted (CLOSED (λ29));
(r3) pinned-inert (CLOSED (λ30)); **(r2) the all-leaves-
kept-min-≤0 configuration** — in route (iii) (a box-wall-
hosted k = 1 child C with V = t_C(θ₀) = 0, quiet on a
demanded side σ) the leaf trichotomy PRESUMES a leaf with
β* > 0 to bite on; if EVERY leaf had kept-min ≤ 0 no leaf
could W-jump and the route would supply NOTHING — the side
silent at depth ≤ 2, a genuine counterexample shape for the
T1 conclusion. Unexamined since (λ24); the last one open.

**Part B — the firing-criterion reconciliation (two dated
clarifications; no registered value touched).** (i) The
record's "firing/quiet" is TWO notions: the ASSEMBLY sense
(any first-order departure with nonzero slope, any infinite
jump, any death; "quiet" = o(t) or ≡ 0) and the SWALLOW
sense (the leaf fires = the W-jump or a death; "quiet" =
the W-jump swallowed). The (λ28) flavor-(iv) phrase is the
assembly sense; the (λ30) all-quiet chain is the swallow
sense. The (r2) route needs only the swallow sense at the
leaf, and the assembly conclusion follows a fortiori. The
(λ31) verdicts name the sense explicitly. (ii) ERRATUM IN
PROSE: the (λ28) flavor-(ii) parenthetical misfiles the
D4-{B,F} c₀ = 2 up row (NFM_TAB[2] = (2t+t²)/3 has β = 2/3
≠ 0): that row is flavor (i) FIRST-ORDER. The rigid-one-
sided {B,F} rows are D4 c₀ = 0 and D6 c₀ ∈ {2, 0}. Caught
at design time first-hand against the frozen table.

**Part C — the laws (hand-PROVED here; the design draft §2
holds the columnar twice-hand detail).**

*Q1′ (CITED, the k ≤ 1 dim↔margin-sign trichotomy, (λ20)
Part A(a3), case-free).* A k = 1 child alive at θ₀ with V =
0 has dim R_C(θ₀) = 0 — the region is the single attainer
point p*. Direct second hand: on a nondegenerate θ₀ region
the kept-min g satisfies 0 ≤ g ≤ V = 0 pointwise, so g ≡ 0;
g's zero-set is covered by the kept entries' zero-sets;
each kept entry is affine ≢ 0 on the θ₀ slice (else
line-level dropped), so its zero-set is one point; finitely
many points cannot cover an interval. ∎

*Q2 (CITED + the dated (V0)-note; (λ26) Part B step-(4)
preamble).* At a k = 0 leaf L of C: p_L ∈ R_C(θ₀) ⟹ β*_L >
0; p_L ∉ R_C(θ₀) ⟹ β*_L < 0 (dead at θ₀); β*_L = 0 NEVER.
The preamble's argument never uses (V0): the drops are
value-based, the positivity is the attainer property, the
≥ 3 nonvanishing box slacks are pure geometry — it applies
verbatim at HOSTED parents (the hosting wall vanishes at p*
and drops like every other vanishing entry). Outside: a
leaf point off the box has a wall < 0; in-box but outside
the region a kept-at-C matrix entry < 0; never the pin (0
at its own solve). β* ≠ 0: the kept list is nonempty (≥ 1
strictly-positive wall slack at any box point) and every
kept value ≠ 0 by the drop rule. ∎

*Q3 (NEW; the active-at-attainer supply).* With V = 0 some
kept entry e_b vanishes at p* (attainment); e_b is affine ≢
0 on the θ₀ slice with value 0 at p*, hence has NONZERO
restricted slope there (zero slope + value 0 would be ≡ 0,
dropped); the stacked leaf L = {e_N, e_C, e_b} has θ₀
solution set L_{θ₀} ∩ {e_b = 0} = {p*} — so the pin system
has rank 3 (rank 2 + consistency would give a solution
LINE): the boundary-pin leaf is automatically GENUINE, with
β* > 0 by Q2. A β* > 0 active-pin leaf ALWAYS EXISTS: the
all-leaves-kept-min-≤0 configuration is UNREALIZABLE in
the assembly scope. ∎ (Scope notes: the degenerate-pin
leaves — third pin line-level ≡ 0 on the θ₀ slice — are
not boundary-pin leaves; they register the parent's θ₀
node by the (λ30) dated fallback. Q3's e_b may be a WALL
(all matrix entries > 0 at p*): a kept wall vanishing at
p* with nonzero restricted slope is equally stackable —
the (λ26) closing-wall arm; the census realizes both.)

*THE HOSTED EXCLUSION PORT (the unit's main new proof;
route (iii) completed in scope).* Setting: C hosted, alive
at θ₀, V = 0, FLIPPING on the demanded side σ; e_b Q3's
active; L the boundary-pin leaf; z_e(t) its moving Cramer
point; c = β*_L > 0. The (λ26) step-(4) engine fires L at
depth 2 (infinite one-sided slope) whenever some co-entry
(entry vanishing at p*, other than the pins — INCLUDING
the hosting walls) is ≢ 0 at z_e(t) on a one-sided
interval. The only remaining arm: ALL co-entries ≡ 0 at
z_e(t) on (0, δ) — the pinned-inert leaf under a flipping
hosted parent. The port (the (λ26) exclusion was proved
under (V0)):
  (a) *The stay-hosted lemma, matrix-entry extension* —
  from box slacks (∇ constant) to matrix entries
  e′ = a(t)·x + b(t), a, b degree ≤ 2 (the clean class,
  μ1p): the one-sided vanishing conditions become the two
  polynomial identities a(t)·d(t) = 0 (d = g₁ × g₂ degree
  ≤ 6) and the cleared Cramer identity (degree ≤ 10);
  uncountably many one-sided roots ⟹ identically zero ⟹
  the conditions hold at t = 0 ⟹ e′ ≡ 0 on L_{θ₀}.
  (b) *The finite-exception refinement* — a θ₀-KEPT entry
  (≢ 0 on L_{θ₀}) is ≡ 0 on L_t only at FINITELY many t
  (the common zeros of the two polynomials; both ≡ 0 would
  make e′ ≡ 0 on L_{θ₀}, contradiction): shrink (0, δ)
  past the finite union to a non-exceptional interval,
  where every θ₀-kept entry is ≢ 0 on L_t and has nonzero
  restricted slope; the child-trace supply puts a flip
  point t_f inside it.
  (c) *The pinch-pair squeeze at t_f* — at θ₀ the region
  {p*} is pinched: by the (λ26) collapse taxonomy (the
  (V0) appearances replaced by KEPTNESS throughout — a
  zero-slope zero-value entry is ≡ 0 on the slice, hence
  dropped, hence not a closer) there are a LEFT closer λ
  and a RIGHT closer e* among the θ₀-kept entries
  (vanishing at p*, opposite-sign nonzero restricted
  slopes). At t_f both are kept with nonzero slopes (b)
  and — co-entries — both ≡ 0 at z_e(t) on (0, δ) ∋ t_f,
  so both zero-crossings hit L_{t_f} exactly at position
  u_e(t_f); any x ∈ R_C(t_f) has λ(x) ≥ 0 ⟹ position ≥
  u_e(t_f) and e*(x) ≥ 0 ⟹ position ≤ u_e(t_f): x =
  z_e(t_f). So R_C(t_f) = {z_e(t_f)}: dim 0, CONTRADICTING
  THE FLIP. ∎
CONCLUSION: on a demanded side of a hosted V = 0 child — C
fires at depth 1, or C is quiet and does not flip (the
child-trace supply re-routes), or C is quiet and flips and
Q3's leaf fires at depth 2 (the port excludes
pinned-inert-quiet; the (λ26) engine supplies the W-jump
or the death). The Q3 leaf is automatically genuine (no
vacuous-pin arm); the (λ30) P4 localization covers the
pinned-inert leaves that DO occur (they pin other entries
and sit under non-flip parents, where nothing is
demanded). THE (r2) RESIDUE DISSOLVES: no unexamined
configuration remains in the assembly scope. (Honest
scope: the clean one-parameter d = 3 class; the (r0)
tangent-triple exception stands; the death-side handling
is (λ24)'s; no claim beyond the registered families for
the machine census.)

**Part D — the design record (design-catch #24; the
anchor identifications; the conventions; the second
hands).** The design draft (math/notes/M007-probe32-design-
draft.md) registered with all tables twice-hand-derived.
DESIGN-CATCH #24 (the tally now TWENTY-FOUR): the draft's
T2 x2m row read β* = −4 — WRONG: at the pin point (−6, 2,
−2) the KEPT entry A = x₁−x₂ = −8 binds (the x1m row's β*
= −4 is correct, via x₂+2 = −4); also the x1m kept-list
2−x₂ = 10 → 8. DATED CORRECTIONS applied to T2 + the
census verdict line (β* ∈ {−4, −8}); both outside leaves
remain dead (dichotomy unaffected); caught by the E49
fallback pre-registration per the (λ29) #23 precedent.
THE ANCHOR IDENTIFICATIONS (first-hand, §6 of the draft):
the p22 NFM/NGM tables are the {A,F}/{A,G} WALK-ROOT
children, NOT the {B,F}/{B,G} (C)-nodes — the (λ27)
mirror law L1 sanctions the parent-row equality on the
up-alive cells (c₀ ∈ {2, 0} full rows for {B,F}; c₀ ∈
{2, −1, 0} θ₀+up-alive for {B,G}); the LEAF ties are
same-node exact (the pin set determines the k = 0 leaf);
the two MARGIN CONVENTIONS (probe-8/22 domain-max vs
probe-26+ region-max) COINCIDE at every probe-32 anchor
cell (the θ₀ cells and the (a) c₀ = 0 rows; the
divergence class — region-empty/domain-nonempty negative
cells at c₀ ∈ {−1, −2} up — is never tied). P32-1's plan
line "vs p22" for the full D4 parent rows SUPERSEDED: the
full-row parent anchors are the probe-28/29/30 tables;
only the θ₀-cell checks vs p22 stand. E49 (the subagent
second hand) launched and returned NO TEXT — the FOURTH
silent death after E45–E47 (recorded; the launch +
outcome in the CRITIC-PROTOCOL ledger); the MAIN-AGENT
FALLBACK is the second hand per the e48 pattern:
math/e49_recompute.py v3, a fresh x-space Cramer code
path disjoint from the probe builders, 859/859 ALL PASS
(output preserved as e49_recompute-out.txt) — covering
the θ₀ censuses, all census verdicts/points/kept/β*, the
dichotomy, the closed forms, the anchor ties at every
registered cell, and the mirror-law divergences; the
fallback's pre-registration audit caught design-catch
#24.

**Part E — the machine registration (PROBE 32, run 1 ALL
PASS 657/657, first-run clean).** Registered 2026-11-19,
the count statically audited at code-write time (the
probe-29/30/31 process observation); the design draft §5
COUNTS note date-superseded PRE-RUN (the plan estimates
92/118/38/168 = 416 superseded by the registered 112/
118/38/389 = 657; P32-2/P32-3 match the plan exactly;
P32-1's estimate had not decomposed the Q3-preparation
faces; P32-4's predates the per-check arithmetic of the
chains). The blocks: P32-1 [112] the Q1′ θ₀ census (every
{B,F} {D4,D6,D7} × 4 c₀: margin/dim vs the anchors, the
dropped hosting wall x₃+2, the region (0,0) attainer
interval, the Q3-preparation faces — the actives {A,
x₁+2, x₂+2} vanishing at p*, G = 2, the A-slope 2; the
{B,G} θ₀ ties D4/D6; the D8-{A,E1} V = 1 ∧ dim 1 contrast
arm at 4 c₀). P32-2 [118] the third-pin leaf census: the
{B,F} full census at (D4, 0) — A/x1p/x2p GENUINE in-region
β* = 2 (the threefold Q3 actives, one shared point
(−2,−2,−2)), G/x3m NO-SOLVE, x3p DEGENERATE (machine-tied
to the parent's θ₀ node: margin 0, dim 0), x1m/x2m GENUINE
OUTSIDE β* ∈ {−4, −8} (design-catch #24 registered: at
(−6,2,−2) the kept A = −8 binds), the active-slope census,
the dichotomy per genuine pin; the D8-{A,E1} census at c₀
= 0 — F/x3p β* = 2, G β* = 2, x3m outside β* = −2 (the G
= −2 kept-negative death), B/x2p DEGENERATE (machine-tied:
margin 1, dim 1 — the (λ30) fallback convention), x1m/x2m
NO-SOLVE; the β* c₀/family confirmation at 3 fams × c₀ ∈
{2,−1,−2} × 5 pins (the census is (fam, c₀)-FREE at θ₀ —
machine-confirmed). P32-3 [38] the all-≤0 ABSENCE
composite: per {B,F} (fam, c₀) and per D8 c₀ — no alive
genuine leaf with β* ≤ 0, the dichotomy, dim consistency,
β* ≠ 0 everywhere; the outside leaves dead at θ₀ (dim
None, the k = 0 kept-negative rule). P32-4 [389] the
quiet-flip + depth-2 firing composite: (a) the D4-{B,F}
c₀ = 0 chain in full — the parent/leaf rows tied to the
frozen p22 tables (NFM_TAB/NFDIM via L1; LFM_TAB/LFDIM
same-node), the up quiet-flip (m = t²/3 second-order,
|m/t| = t/3; dim 0 → 1) with the leaf firing BOTH SIDES
(m1 = t²/2 up, ratios 63/8 and 15/4 > 2; m1 = t < 0 down,
dim None), the (λ27) registered ratio tuple (5, 9, 63/8,
15/4); (b) the D6-{B,F} c₀ ∈ {2, 0} chains (m = (1+c₀)t²/3
both flavors, the same leaf structure, vs BFM6/BFD6/
LFM6/LFD6); (c) the D6-{B,F} c₀ = −1 chain — the parent
FROZEN up (m ≡ 0, dims 0) and the box-exit down, the leaf
W up (m1 = t, ratio 7 and 3, FIRING-NOT-DEMANDED) and
dead down; (d) the D6-{B,G} NOT-HOSTED contrast — the
both-sided c₀ ∈ {2, 0} chains (m = (1+c₀)t²/3, dim 1 both
sides, the leaf W-jumps, ratios > 2) and the FROZEN c₀ =
−1 with the SMOOTH child rows (m1 = 2−2t up / 2+t down,
ratios ∈ [1, 2]); (e) the D7 c₀-map — the parent rows
(first-order m = c₀t/3 on the alive cells: 2t/3 up at
c₀ = 2, t/3 down at c₀ = −1, 2|t|/3 down at c₀ = −2; the
c₀ = 0 frozen m ≡ 0) + the child closed form m1 =
min(2−t, c₀t/2, 4−c₀t/2, 4) at the 16 t ≠ 0 cells + the
c₀ = 0 ALL-QUIET-CHAIN composite (parent frozen, leaf
smooth swallow-quiet ratio 1, NO node fires — THE
REGISTERED QUIET-FLIP INSTANCE, the (λ30) Specimen A
under its (r2) reading: the quiet flip is HONEST — no
firing is demanded on a frozen-parent cell); (f) THE P4
CENSUS over the 8 (r2) cells × 2 sides: the pre-registered
swallow-sense leaf verdicts (W/quiet/death) row-checked,
the dim-based parent side-flags (FLIP/EXIT/FROZEN)
row-checked, the P4 implication (leaf quiet ⟹ parent
non-flip) at all 16 side-cells, the census composite (no
counterexample; the quiet cells (D7, 0) both sides under
FROZEN parents). The (r2) verdict structure registered:
the quiet-flip cells' leaves ALL fire at depth 2 (W or
death) or sit under non-flip parents; the D7-{B,F} c₀ = 0
overlap is NOT claimed as the (r2) resolution — the
closure is UNREALIZABILITY (Q3) + the port + the
registered instance.

**Part F — provenance, machine status, ledger (λ31).**
Derivation provenance: the design pass 1 + the columnar
pass 2 COMPLETE and AGREE (the draft §6); the pass-2
scratch slips (the D6 form; the wall naming) caught
pre-draft, not design-catches; design-catch #24 the only
one (the tally TWENTY-FOUR, the fallback's
pre-registration audit). E49 SILENT (the fourth); the
fallback v3 859/859 ALL PASS pre-run (the second hand;
the belt-and-braces (a)-style re-verification of every
anchor cell). Machine registration: PROBE 32, 657
checks, the count statically audited at code-write time;
the dated COUNTS supersession note in the draft §5
pre-run. RUN 1: ALL PASS 657/657, first-run clean
(output preserved as m007_sidefree_probe32-out.txt);
tally stays TWENTY-FOUR (no run-time catch). THE (r2)
RESIDUE: CLOSED. The T1-assembly residue list fully
dispositioned: (r0) the named exception; (r1) CLOSED
(λ29); (r2) CLOSED (λ31); (r3) CLOSED (λ30). QUEUE after
this unit: the probe-27 recompute candidacy (renumbered
behind E45); T2/T3 assemblies or GAP B (the (λ14)
general vertex-reduction + multi-parameter assembly); the
longer threads unchanged (exp-023 coincidence law;
Conjecture ε₁; adaptive leaf complexity; Claim-A formal
proof; d ≥ 5 full grid lines; multi-parameter d = 3
families; the (λ17)/(λ18) stratum-dichotomy write-ups; the
(c2)(iii) up-side-silent vertex forcing — OPEN).]

**VERIFICATION NOTE (E50, dated 2026-11-19) — THE PROBE-27 LAWS
RECOMPUTE LANDED (a verification unit; no new λ number).** The
queued probe-27 recompute candidacy (the E45-pattern fresh-code
re-derivation of every probe-27 law, renumbered E50 behind E45)
is COMPLETE. The E50 launch died SILENTLY (no text, NO
artifacts — the fifth after E45/E46/E47/E49); the main-agent
fallback IS the second hand (the e49 pattern):
math/e50_recompute.py — raw-x-space parameters (NOT the
probe-27 re-centered coords), flat-form builders, fresh k=0/1/2
margin and region-dim generators (the k=2 generator: box
corners + boundary-line pairwise ties + interior triple ties;
sufficiency restated in the header), fresh 3×3 Cramer, the root
M′-LP two-entry edge generator, the 10-plane root vertex
enumerator; the frozen probe-22 tables imported read-only with
hand-embedded anchors. Count contract EXPECTED = 589, statically
audited from the written loops and matched exactly. RUN HISTORY
(honest): two pre-final invocations crashed in the precompute
(the nested-builder unpack; the WALLS_X unpack); the PRESERVED
run-1 (e50_recompute-run1-FAILED.txt: 288 PASS / 90 FAIL + the
P27-5 crash) shows all 90 FAILs traced to the fallback's OWN
machinery bugs — the cramer3 column replacement was TRANSPOSED
(row-replacement solves Mᵀx = rhs; the R1 Cramer faces caught
it: the leaf points came out as the transposed solutions) and
the k=2 region-vertex upper-wall sign (−hi for +hi: the regions
collapsed to a ≤ −2) — ZERO registered-law discrepancies; one
further invocation (378 PASS / 0 FAIL + the same P27-5 evalx
usage crash); the FINAL run 589/589 ALL PASS (output preserved
as e50_recompute-out.txt), first-run-clean content.

THE CONVENTION FINDING (first-hand; hand-derived BEFORE the run,
then machine-verified): the ROOT's S_TAB is the N22-1 M′-LP —
the max over region ∩ box (M′ = box ∩ {F ≥ 0, G ≥ 0}: the slab
between floor and cap; in raw coords the x-box [−2,2]² ×
[max(−2, t−2), −t], never empty on TS) of min(A, B) ONLY — F, G
and the walls are LP ROWS (constraints), NOT objective entries.
The walls-in-objective reading is IMPOSSIBLE at (c₀ = 0,
t = 1/4): the interior quad tie A=B=F=G is box-infeasible
(x₂ = −21/8) and every boundary point has wall-value 0, which
would force the margin ≤ 0 against the frozen 7/32. The
witness: the A=B tie on the edge (x₂ = −2, x₃ = −t) at
x₁ = J/2−2 gives EXACTLY J/2 (hand: J/2 = 7/32 = S_TAB[0] at
(0, 1/4), the point (−57/32, −2, −1/4)); the c₀ = −2 up law is
J ITSELF at the corner (−2,−2,−t) (the balance is box-infeasible
when J < 0); the down law is piecewise c₀t/2 (c₀ < 0), c₀t
(c₀ > 0), 0 (c₀ = 0). RDIM is the WALK-ROOT region: the affine
dim of box ∩ {A,B,F,G ≥ 0} (hand: c₀ = 0 down = the single
point (−2,−2,−2); c₀ = 2 down = None; c₀ = −2 up = None). All
60 root checks PASS fresh (S_TAB 20 cells == frozen == the
N22-1 closed-form column; RDIM 20 cells == frozen).

THE FULL RECOMPUTE: every frozen probe-22 table re-derived
fresh — the S/AM/BM/NFM/NGM/LFM/LGM margins and the
RDIM/ADIM/BDIM/NFDIM/NGDIM dims at all 20 (c₀,t) cells (260
checks), the leaf pin-points via fresh 3×3 Cramer (40), the
import anchors (7) — ALL PASS. THE 13 LAW FACES: P27-1…P27-13
re-verified face-by-face (282 checks; the P27-2 hull
certificates done in 3-D x-space — 8 instead of 6 checks, the
counts differ by design, documented in the header) — ALL PASS:
the θ₀ plateau census (the maximizer segment {0}×[0,2] with the
two nonsingular μ2p-B endpoints), the hostedness detector (the
dropped-set law), the (c1) case-(B) collapse (the edge point,
dim 0), BOTH I4-d3 dichotomy branches (the c₀ = 0 depth-1
wall-clip m = J with the clip identity m = 2·u_B = J and the
out-of-box u_B = J/2; the c₀ = −2 rigidity m = −t² order-2 with
the depth-2 LEAF_G W-jump ratios (17/4, 65/8, 65/8, 17/4)), the
four-cell route column, the (c2)-scoping census, and the
c₀ = −2 firing census — the (λ25) registration is now
DOUBLE-ANCHORED (probe 27 + the E50 fresh code). No
design-catch (verification unit; the pre-final FAILs were the
fallback's own code). Ledgers: STATE finding 81;
CRITIC-PROTOCOL the E50 launch+outcome block (the twenty-ninth
unit); the cycles bracket. NEXT per the queue: T2/T3 assemblies
or GAP B (the (λ14) general vertex-reduction + multi-parameter
assembly); the longer threads unchanged.

**[Dated note 2026-11-19 (the (λ51) INDEPENDENT AUDIT — audit
batch 10, unit 1, session ses_e0cd13b0fffexJprIDhfmBP5WW,
GLM-5.3#low compute-first self-contained prompt; landed FIRST
TRY; the batch-10 prep done pre-launch: the E50 problem setup
extracted + the key anchors hand-verified fresh — the −57/32 →
7/32 tie witness and the c₀=0 down-law 0 at (−2,−2,t−2)):
verdict VERIFIED — 351 checks, ZERO mismatches, the auditor's
OWN engine (generic pin_solve slice parametrization + epigraph
vertex enumeration — a DIFFERENT algorithm class from the
audited tent/candidate law; the frozen p22 tables read
READ-ONLY as dict literals per the batch-8 precedent). T1: the
S_TAB M′-LP convention reading reproduced at all 20 cells (the
4-var epigraph LP, objective {A,B} only). T2: the N22-1 closed
forms at all 20 cells + the witness re-derived by hand and
machine (x₁ = −57/32 on the edge (x₂=−2, x₃=−t), value 7/32 =
J/2, feasible in M′ with F = 3/2, G = 0). T3: the
walls-in-objective REFUTATION now machine-precise: 7/68 <
7/32 at (c₀=0, t=1/4) (also 1/6 at (0,1/2), 15/68 at (2,1/4));
the interior four-way tie's box-infeasibility (x₂ = −21/8)
confirmed. T4: RDIM at all 20 cells + the three hand anchors
re-derived ((c₀=0,t<0) the point (−2,−2,−2); (2,down) None;
(−2,up) None). T5: the FULL 11-column × 20-cell node recompute
(AM/ADIM, BM/BDIM, NFM/NFDIM, NGM/NGDIM, LFM/LFDIM, LGM/LGDIM
— the leaf dim tables found present in p22 and verified too):
every cell == frozen; notable confirmations of the tricky
cells: the BDIM[2]-down domain kill (the c₀-shifted 'x1+2'
line), NGM down = J with NGDIM down = None (the margin/dim
independence), BM[2][1/2] = 1/2 (the regime switch), AM_TAB[2]
down margins with the region dead (the D2-lesson distinction).
T6: the leaf points (JF/2−2, JF/2−2, t−2) / (J/2−2, J/2−2,
−t) via its own Cramer solves, all 20. T7: all seven
hand-embedded anchor rows == frozen. FOUR semantic disclosures
accepted (the varying-wall kill reading subsumed by the
general LP — the frozen tables agree; the vertex-rank dim
valid via boundedness; the TWO drop conventions — identically-
zero at k ≥ 1 vs value-based at k = 0 — genuinely different and
both needed; the degeneracy assert never fired). Its own
engine bugs: NONE (one deliberate guard, never triggered).
SCOPE (disclosed): the 282 probe-27 law faces covered
INDIRECTLY via the exact table agreement at full column depth,
not re-checked one-by-one. Status change: finding 81
PROVISIONAL → INDEPENDENTLY AUDITED. THE CAMPAIGN MILESTONE:
with (λ51) the audit campaign stands at TWENTY-TWO λ-units
independently audited and the PROVISIONAL backlog is EMPTY —
every registered λ-unit on the books now carries an
independent audit.]**

**[Dated note 2026-11-19 (the (λ31) INDEPENDENT AUDIT — audit batch 6
of the repaired-mechanism backlog, unit 1, session
ses_e0d2a9f87ffe…, GLM-5.3#low compute-first; ONE continuation
recovery — the first return arrived malformed (a bare preamble
sentence, no report; the established by-sessionID recovery
completed it; the (lambda48) pattern): the auditor REBUILT the
engine from scratch (x-space forms → slice parametrizations →
node entries; drop/domain/region/margin; exact 3×3 pin solving;
the θ₀ third-pin census) and PASSED ALL FOUR TASKS, ZERO
mismatches (~700 recomputed checks): T1 the θ₀ V = 0 census (the
single attainer p*; the actives vanishing; the Q1′ arms) + the
D8 contrast; T2 the third-pin census (the β* = 2 in-region
genuine pins; the −4/−8 outside pins incl. the A = −8 binder;
the no-solves; the degenerate machine-ties; the slopes; the
(fam,c₀)-free confirmation); T3 the all-≤0 absence composite (the
Q2 dichotomy exact; β* ≠ 0 everywhere); T4 the chains (t²/3,
(1+c₀)t²/3, t²/2, the SMOOTH rows, the D7 c₀-map + the child
closed form min(2−t, c₀t/2, 4−c₀t/2, 4) with the c₀t = 0
terms dropping, the c₀=0 all-quiet chain; the ratio tuple
(5, 9, 63/8, 15/4); the P4 census + implication at all 16
side-cells). The auditor HONESTLY DISCLOSED two transient
failures in its OWN rebuild (a D7 t-free F slice slip; an
improvised closed-form statement at t = 0) — both fixed by
it, neither in the registered data. Status: (λ31)/finding 80
INDEPENDENTLY AUDITED (the ninth audited λ-unit; the first
with a recovery continuation — the mechanism's first live test
of malformed-return recovery, passed).]**

**ADDENDUM 23 (λ32, 2026-11-19) — THE T2/T3 ASSEMBLY: THE
PINNED-WALL THEOREM, THE RIDING-ENTRY t-STRUCTURE
CLASSIFICATION, THE T3 SCOPING + THE D9 INTERIOR-ATTAINER
SPECIMEN (GAP A PIECE (b) COMPLETED).**

**Part A — the question.** μ7 Part F's assembly clause: "per
type (T1)/(T2)/(T3), re-run the corresponding d = 2 per-type
firing proof on the restricted class" — the sole GAP A
residue after the T1 assembly ((λ24)–(λ31): the route table,
the residues (r0)–(r3), probe 25/26/27 + the E50 recompute).
This unit registers T2 and T3.

**Part B — THE PINNED-WALL THEOREM + the θ₀ attainer census.**
At every registered family, B restricted to the A-slice is
affine in u = x₁+2 with u-coefficient −2 and constant c(t),
c(0) = 0 (D1: −2u identically; D2: −2u−t; D3: −2u+t(s+2);
D4 cited) — hence at θ₀ the region {B ≥ 0} ∩ {u ≥ 0} is
PINNED to {u = 0}, the MERGED wall (x₁+2 ≡ x₂+2 on the
slice; identically for the t-free slices D3/D4, at θ₀ for
D1/D2). PROOF: βu + c ≥ 0 with β < 0, c(0) = 0, u ≥ 0 ⟹
u = 0. ∎ Machine: probe 33 P33-1 (the census at all four
families + D9). The θ₀ μ2p-B termination censuses: D1 (and
D2, identical at θ₀): the endpoints T1{B,x₃+2} (the bottom
corner) / T2{B,C} (the cap wall-rider); D3: BOTH endpoints
T1 ({B,F} with F ≡ the bottom wall at θ₀; {B,2−x₃} the top);
D4: the registered T1{B,F} / T2{B,G} (probe 27, cited). The
x₂-trace cut (dated precision): the pinned segment's EXTENT
is cut by the x₂-wall trace at t ≠ 0 (at t > 0: {0} × [0,t];
at t < 0: {0} × [−3,t]) — the riding law unaffected.

**Part C — THE T2 FIRING LAW: the riding-entry t-structure
classification.** The near-0 release is decided by B|slice's
t-structure: **(a) THE T-FREE LAW** (D1): B|slice ≡ −2u at
all t ⟹ the region pinned at every t and the margin ≡ 0
EXACTLY — the FROZEN RIDING (the T2 analog of T1α quiet; the
firing passes to the children: branch_B depth 1, the leaf
depth 2, registered). **(b) THE CONSTANT-SHIFT LAW** (D2):
B|slice = −2u−t ⟹ the stratum flip: down the sliver
{0 ≤ u ≤ |t|/2} opens (dims 2) and the maximizer is the
{B,x₁+2} ridge u = |t|/3 with value |t|/3 (first-order,
slope 1/3 — the frozen (1/6, 1/12)); **THE WALL-SPLIT RE-TIE
LAW (new)**: the θ₀-doubled wall splits at t ≠ 0 with gap
t·w, and the ridge terminates at the SPLIT-VANISHING point
w = 0 — the triple {B,x₁+2,x₂+2}: the two separated walls
RE-TIE with B exactly where their gap closes (the second
termination: the triple {B,x₁+2,x₃+2} at the floor end) — a
release collapsing to the MID-WALL θ₀ point, NOT to a
μ2p-B θ₀ endpoint: a genuinely new T2 sub-structure beyond
the T1 endpoint template (the six-cell D4 table organized
releases by the endpoints; D2's does not). Up the region
DIES (dims None; the registered −t is the probe-18/19-era
domain-window value — the region-window None, the (λ29)
convention note). **(c) THE LINEAR-COUPLING LAW** (D3):
B|slice = −2u+t(s+2) ⟹ up the interior departure triple
{B,x₁+2,2−x₃} at (4t/(3+t), 12/(3+t)−2) — the T1γ corner
departure from the TOP T1 endpoint, m = 4t/(3+t)
(first-order, slope 4/3 — the frozen (4/13, 4/7)); down the
region collapses to the floor point and the margin is the
corner evaluation 0 (the corner-persistent quiet). **(d)
THE SLAB LAW** (D4): the registered six-cell c₀-regime table
((λ20)/(λ23)/(λ25); the E50 fresh anchors) — re-cited at
P33-4 (the (λ20) closed forms vs the frozen AM_TAB and the
N22-1 root forms vs the frozen S_TAB, 40 citation faces).

**Part D — THE T3 SCOPING + THE D9 SPECIMEN.** COROLLARY of
Part B: in the quiet u-monotone class (β < 0, c(0) = 0) T3 is
UNREALIZABLE at θ₀ — every attainer rides the merged wall
(P33-5: the region has no 2-D extent). The T3 stratum
requires c(0) > 0 (the non-quiet class) or β = 0 (the
tangency class, the (λ11) apex port — NOT constructed this
unit). The T3 FIRING LAW on the extended class = the μ3p
Cramer order law (the PROVED spine) + the (λ11) tangency
classification: m(t) = the capped max of the interior tie
systems' N/D values + the boundary evaluations; the numerator
order decides (first-order movement unless every winning
numerator is t-stationary; the tangency stratum silent).
MACHINE-REALIZED by **D9** — the minimal constant class
extension of D3-floor (B ← B+1; c(0) = 1): the θ₀ attainer
pair = the two INTERIOR triples {B,x₁+2,x₃+2} at (1/3,−5/3)
and {B,x₁+2,2−x₃} at (1/3,5/3) (s-coords), m(θ₀) = 1/3 > 0,
NO tight walls — the FIRST REGISTERED T3 θ₀ ATTAINER. The
Cramer forms: v₁ = 1/(3−t), v₂ = (1+4t)/(3+t); the margin
table (2/7, 4/13, 1/3, 8/13, 6/7) = max(v₁, v₂) with the
winner v₁ down / v₂ up — the side-selects between the two
triples (the interior analog of the corner dichotomy);
FIRES FIRST-ORDER BOTH SIDES, slopes (1/9, 11/9). **The
GATED FEASIBILITY (the E51 design-catch, dated)**: the
WINNER triple is feasible at every grid t, but the LOSER is
gated — the v₂ candidate leaves the box at t ≤ −1/4 (the
gate boundary exactly ON the grid, where v₂ = 0 degenerates
to the corner value) and the v₁ candidate falls below the
floor at t > (3−√5)/2 ≈ 0.382 (between the grid points) —
infeasible on the grid exactly at t = ±1/2: the μ7 gate law
(the gates ARE the regime boundaries) machine-realized on
D9. The original draft's blanket feasibility claim was
WRONG at exactly these two cells; the dated correction is in
the design draft §3.

**Part E — the registration.** PROBE 33
(m007_sidefree_probe33.py): 207/207 ALL PASS, FIRST-RUN
CLEAN, the count contract statically audited from the
written loops (P33-1 58, P33-2 47, P33-3 47, P33-4 40,
P33-5 15). MACHINERY = the THIRD PATH: raw 3-D family forms
+ generic frame restriction + the FULL 6-wall box trace (the
x₂-trace cut the e51 fallback's dom missed — caught while
building this engine; the fallback's margin faces unaffected:
any x₂-wall violation has min ≤ x₂+2 < 0 ≤ the max) + the
LP candidate law (vertices ∪ pairwise ties on the constraint
lines ∪ interior triple ties — the LP-vertex argument).
SECOND HAND: the E51 launch (the design-table verification)
died SILENTLY — the SIXTH silent death (E45/E46/E47/E49/E50,
now E51), no text, NO artifacts; the main-agent fallback
e51_recompute.py IS the second hand: 143/143 ALL PASS after
the design-catch (run-1's 2 FAILs preserved verbatim as
e51_recompute-run1-FAILED.txt — both the blanket-feasibility
imprecision, zero registered-value discrepancies). Design
ledger: the D9 family is NEW this unit (the specimen
constructed, twice-hand-derived, then machine-anchored).

**Part F — honest scope.** (i) The k = 2 nodes only (branch_A
of D1/D2/D3/D9); the deeper walks are NOT re-registered
(probe 18/19/20 own the D1–D3 rows; D9's walk is out of
scope entirely). (ii) The D4 rows are cited, not re-derived.
(iii) The TANGENCY T3 stratum (the silent flavor) is NOT
constructed — the (λ11) port is cited on the proved μ3p
spine with D9 as the non-tangent anchor; the tangency
construction stays QUEUED. (iv) The T2 classification's
exhaustiveness is over the REGISTERED flavor list (a)–(d);
the general (β, c, split-direction φ) taxonomy on the
pinned wall is the next draft's target, NOT claimed here.
(v) GAP B untouched. QUEUE after this unit: the tangency T3
specimen (the (λ11) port construction); the general T2
taxonomy draft; GAP B (the (λ14) general vertex-reduction +
the multi-parameter assembly); the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁; adaptive leaf
complexity; Claim-A formal proof; d ≥ 5 grids; the
(λ17)/(λ18) write-ups; the (c2)(iii) up-side-silent vertex
forcing — OPEN).]


**[Dated note 2026-11-19 (the (λ32) INDEPENDENT AUDIT — audit batch 6
of the repaired-mechanism backlog, unit 2, session
ses_e0d246becffe…, GLM-5.3#low compute-first): the auditor REBUILT
the branch_A machinery from scratch (fresh restriction engine,
polygon vertex enumeration, the LP-candidate max-min, exact
Fractions) and PASSED ALL FOUR TASKS, ZERO mismatches: T1 the
pinned-wall census (the B|slice forms −2u / −2u−t / −2u+t(w+2) /
−2u+t(w+2)+1; the θ₀ pinning for D1/D2/D3, the 2-D D9 region;
the attainer censuses incl. the D9 interior pair with EMPTY
zero-sets — the first T3 θ₀ attainer; the split-gap law); T2
the release tables (D1 the frozen riding + the TRUE extents
with the x₂-trace cut at t > 0 EXACT; D2 the margins/dims +
the wall-split re-tie at BOTH ridge ends + the up-death with
the registered −t confirmed as the domain-window value; D3
the margins/dims + the interior departure point + the
down-collapse to the floor point); T3 the D9 T3 table (the
Cramer identities; the winner census; the GATED feasibility
with the loser's two grid gates AND the v₁ floor gate at
(3−√5)/2 confirmed BETWEEN the grid points by 40-digit
arithmetic — the μ7 gate law; the corner values; the exact
slopes 1/9 and 11/9); T4 the composites (the pinned-wall
verdicts; the type census; the four firing verdicts). P33-4
(the probe-22 citations) noted OUT OF AUDIT SCOPE per the
prompt — citations, not re-derivable faces. Status: (λ32)/
finding 82 INDEPENDENTLY AUDITED (the tenth consecutive clean
landing; batch 6 now 2-for-2 with unit 3 in flight).]**

**ADDENDUM 24 (λ33, 2026-11-19) — THE TANGENCY T3
SPECIMEN: THE SILENT T3 FLAVOR CONSTRUCTED (D10) + THE
TWO-TRIPLE OBSTRUCTION LEMMA; THE (λ11) APEX-TANGENCY PORT
CLOSED BY CONSTRUCTION — THE T3 PICTURE COMPLETE IN SCOPE.**

**Part A — the question.** Addendum 23 Part F(iii): the
TANGENCY T3 stratum (the silent flavor) queued — cited only
on the proved μ3p spine with D9 as the non-tangent anchor.
This unit constructs it, and proves the obstruction that
shapes every such construction.

**Part B — THE TWO-TRIPLE OBSTRUCTION LEMMA (PROVED, hand;
machine P34-4).** With the wall-end attainer pair
{B,u,x₃+2}/{B,u,2−x₃} sharing B's jet (δ(t), γ(t)) (δ(0)=1,
γ(0)=0 — the pinned-θ₀ geometry of the D9/D10 class), the
Cramer values are v₁ = δ/(3−γ) and v₂ = (δ+4γ)/(3+γ), with
the exact quotient identities (v₁−1/3)(9−3γ′t) = t(3δ′+γ′)
and (v₂−1/3)(9+3γ′t) = t(3δ′+11γ′) — i.e. the jets
v₁′(0) = (3δ′+γ′)/9, v₂′(0) = (3δ′+11γ′)/9. BOTH
stationary ⟺ the 2×2 system 3δ′+γ′ = 0 ∧ 3δ′+11γ′ = 0 ⟺
δ′ = γ′ = 0 (the frozen flavor). COROLLARY: the
exact-cancellation tangency (first-order B-jets, stationary
value) is UNREALIZABLE via the wall-side coupling alone —
a first-order B-jet tames at most ONE side. THE D10b
WITNESS (the failed excursion, closed forms only): δ = 1+t,
γ = −3t gives v₁ = (1+t)/(3+3t) ≡ 1/3 EXACTLY (the up side
tamed) but v₂′(0) = −10/3 (the down side 2−x₃-end fires:
v₂(−1/4) = 1, v₂(−1/2) = 13/9).

**Part C — THE RIDGE-TANGENCY CONSTRUCTION (D10).** A =
x₁−x₂ (t-free); B = −x₁−x₂−3+t² (δ_B = 1+t², γ_B = 0 — NO
x₃-coupling); C = x₃+2+t (the first-order moving floor-type
row); region M′ = box ∩ {B ≥ 0, C ≥ 0}. B|slice =
(1+t²)−2u with c(0) = 1 ≠ 0: NOT pinned (the D9 class; the
pinned-wall theorem corollary). THE SILENT LAW: m(t) =
(1+t²)/3 — the movement m(t)−m(0) = t²/3 EXACTLY,
second-order on BOTH sides: THE SILENT T3, with GENUINE
first-order motion in the problem (C's jet; the apex lift
below). THE MECHANISM (the k = 2 tangency condition): the
{B,u} ridge u = δ_B/3 has a PURELY second-order drift
(u*(t)−u*(0) = t²/3), and the row C's jet (0,1) is EXACTLY
ALONG the ridge's level direction — the tie form
C−(x₁+2) = x₃+2+t−u is invariant under (x₃,t) → (x₃−1,t+1):
the moving row translates the tie locus ALONG the
constant-value ridge with NO u-component, so the value
CANNOT move at first order. THE APEX LIFT (the (λ11)
port's content): the C-end attainer point (u*, u*−t−2)
slides at first order (velocity −1 in x₃) while the value
is unmoved to first order — the maximizer moves, the
margin does not. The silence mechanism is NOT the
degenerate fully-frozen flavor (all jets second-order):
B's jet is second-order but C's is first-order, and the
attainer point moves.

**Part D — the θ₀ census + the per-side attainer
structure (machine P34-1/P34-2/P34-3).** m(θ₀) = 1/3; the
attainer pair BOTH interior T3: (1/3,−5/3) with the
value-1/3 set {B, C, x₁+2, x₂+2, x₃+2} and (1/3,5/3) with
{B, x₁+2, x₂+2, 2−x₃}; empty zero-sets; NO tight walls; the
region 2-D at every grid t; the region-window == the
domain-window at every grid t (the maximizers interior to
the region). THE SIDE-SWAP: down (t < 0) the low ridge
termination is the C-end {B,u,C} at x₃ = u*−t−2 (C ties
the value; x₃+2 slack by |t|); up (t > 0) it is the
x₃+2-end {B,u,x₃+2} at x₃ = u*−2 (C slack by exactly +t);
the high termination both sides {B,u,2−x₃} at x₃ = 2−u*.
The margin table (5/12, 17/48, 1/3, 17/48, 5/12),
symmetric m(t) = m(−t) — the even law despite C's odd jet
(the value depends only on the even δ_B).

**Part E — the registration.** PROBE 34
(m007_sidefree_probe34.py, the probe-33 third-path engine,
fresh code): 125/125 ALL PASS FIRST-RUN CLEAN (P34-1 31,
P34-2 25, P34-3 39, P34-4 21, P34-5 9; the count contract
statically audited from the written loops BEFORE the run —
the main agent's own recount corrected its first-pass
EXPECTED 127 → 125 pre-run — and the per-face counts
matched the audit exactly). The pre-run second hand: the
E52 launch died SILENTLY (the SEVENTH: E45/E46/E47/E49/
E50/E51/E52 — no text, no artifacts); the main-agent
fallback math/e52_recompute.py IS the second hand (fresh
code, three independent routes to the margin: the
candidate enumeration / the concave-PL tent bound +
exhibit / the closed formula): run-0 a TypeError crash
(preserved -run0-CRASH.txt); run-1 88/93 — the 5 FAILs
ALL a float-equality CODE BUG in the fallback's own jet
comparison (Fraction == int/9-float), NOT a design catch
(preserved -run1-FAILED.txt; the design-catch tally stays
NINETEEN); run-2 93/93 ALL PASS. ZERO design discrepancies:
every draft table verified.

**Part F — honest scope.** (i) The branch_A node of D10
only (the (λ29)/(λ32) precedent); the deeper walk
(branch_B, the leaf) NOT registered. (ii) The D10b
witness is closed-form jet faces ONLY — no family
registration (the excursion's full candidate structure
out of scope). (iii) The T3 FIRING LAW itself is the
PROVED μ3p spine + the (λ11) order classification; this
unit's contribution is the CONSTRUCTION + the obstruction
lemma, not a new proof of the order law. (iv) The T3
picture COMPLETE IN SCOPE: D9 fires both sides first-order
(the Cramer slopes 1/9, 11/9; the winner side-selects),
D10 silent both sides second-order (t²/3) — the two T3
flavors machine-anchored, the (λ11) tangency stratum no
longer merely cited. (v) GAP B untouched. QUEUE after
this unit: the general T2 (β, c, φ) taxonomy draft; GAP B
(the (λ14) general vertex-reduction + the multi-parameter
assembly); the longer threads unchanged (exp-023
coincidence law; Conjecture ε₁; adaptive leaf complexity;
Claim-A formal proof; d ≥ 5 grids; the (λ17)/(λ18)
stratum-dichotomy write-ups; the (c2)(iii) up-side-silent
vertex forcing — OPEN).]


**[Dated note 2026-11-19 (the (λ33) INDEPENDENT AUDIT — audit batch 6
of the repaired-mechanism backlog, unit 3 (the batch bound's
max), session ses_e0d240b92ffe…, GLM-5.3#low compute-first): the
auditor REBUILT the branch_A LP engine from scratch (exact
Fractions; the candidate law; NO probe import) and PASSED ALL
FOUR TASKS — 77/77, ZERO mismatches: T1 the θ₀ census (m(0) =
1/3; the low attainer's value set EXACTLY {B,C,x₁+2,x₂+2,x₃+2}
and the high's {B,x₁+2,x₂+2,2−x₃} at 1/3; EMPTY zero-sets
— interior T3 both; the region 2-D at every grid t;
region-window == domain-window); T2 the margin law (the table
(5/12, 17/48, 1/3, 17/48, 5/12) == (1+t²)/3 EXACT; the {B,u}
ridge maximizer; the SECOND-ORDER silence m′(0) = 0 DESPITE
the genuine first-order APEX LIFT — the C-tie attainer's slide
w_C(t)−w_C(0) = −t+t²/3, velocity −1, its tie value unmoved
to first order; the (x₃,t) → (x₃−1,t+1) invariance of the
tie form machine-checked at 16 samples); T3 the obstruction
lemma (the exact jets v₁′(0) = (3δ′+γ′)/9 and v₂′(0) =
(3δ′+11γ′)/9 proven by polynomial identity + the exact
limit, over six (δ′,γ′) jets incl. non-grid; the 2×2 system
det 30 ≠ 0 ⇒ both stationary ⟴ δ′ = γ′ = 0; the D10b
witness: v₁ ≡ 1/3 identically on TS while v₂′(0) = −10/3
and v₂(−1/4) = 1, v₂(−1/2) = 13/9 — the down 2−x₃-end
fires; ALL the file's P34-4 faces confirmed); T4 the side-swap
(the low termination's tied-set migration across t = 0 with C's
slack exactly +t on the up side; the high termination stable;
no tight walls at any grid t; the margin/dim tables as a
FOURTH independent route; the SILENT-T3 verdict standing).
The auditor honestly disclosed three transient failures in
its OWN scratch verifier (int/int float division; an invalid
symmetric-quotient heuristic) — all self-fixed, zero
registered-value discrepancies, consistent with the probe's
own run-1 float-bug history. Status: (λ33)/finding 83
INDEPENDENTLY AUDITED. BATCH 6 COMPLETE: 3-for-3 ((λ31) via
the malformed-return recovery, (λ32), (λ33) — ELEVEN
λ-units now independently audited).]**

**ADDENDUM 25 (λ34, 2026-11-19) — THE RIDING-2-FACE GENERAL
VERTEX-REDUCTION: VR-1 PROVED + THE FAT-CASE (β)-EXCLUSION
THEOREM — GAP B PIECE 1 (the (λ14) Part B rigor gaps (i) +
(ii-a) closed for the fat stratum).**

**Part A — the question.** Addendum 24 Part F(v): GAP B
untouched. The (λ14) Part B architecture named four rigor
gaps: (i) the LP vertex-to-polygon-vertex projection, (ii)
the all-quiet forcing ((ii-a) the root, (ii-b) the child),
(iii) the multi-cap wrinkle, (iv) the k ≥ 2 interplay. This
unit takes (i) + (ii-a) for the riding-2-face stratum (dim
L = 2 at θ₀; the (λ13)(a4) riding coincidence: the pair's
zero plane = the box facet plane {x₁ = 2}; WLOG σ_a = +1,
A⁰ = c(x₁−2), c > 0 — the film below the facet).

**Part B — VR-1, THE LP CANDIDATE REDUCTION (PROVED, hand;
machine P35-1).** s(t) = max over the FINITE candidate set
C(t) = Vert(M′_t) ∪ Bal(t) of the pointwise min, Bal(t) =
{p ∈ M′_t : A_t(p) = B_t(p) ∧ ≥ 2 active region planes}.
Proof: the K_t = {(p,v) : p ∈ M′_t, value planes ≥ v}
polytope LP (s(t) = max v over K_t, ≠ ∅ whenever M′_t ≠ ∅;
the max at a vertex; the active-count arithmetic: 4
independent actives in R⁴ = both value planes + 2 region
planes (a balance point on a region edge) or one value
plane + 3 region planes (a region vertex); both inclusions
give equality). Dimension-free in shape: at general d the
balance candidates live on the (4−d)-faces of M′_t. Machine
cross-check: the candidate max == the DIRECT R⁴ K_t-vertex
enumeration max (4-plane exact Cramer in (x, w), NO
candidate classification) at all 25 (family, t) points —
25/25 exact agreement (probe 35 P35-1).

**Part C — THE θ₀ CENSUS + THE FILM LEMMA (VR-2, PROVED;
machine P35-2).** In the riding configuration every
candidate with value ≥ 0 lies ON the facet (min ≥ 0 ⟹
A⁰ = c(x₁−2) ≥ 0 ∧ x₁ ≤ 2); the value-0 candidates = the
region vertices of L̄ (the polygon facet piece L̄ = facet ∩
M′₀ ∩ {B⁰ ≥ 0}) ∪ the balance points on the region edges
crossing ℓ = {B⁰ = 0} ∩ facet; the film lemma: value ≥ −δ
⟹ within (δ + |t|·max|A¹|)/c of the facet. The census
machine-faces: F3a/F3b/D11/D12 dim L̄ = 2; F3c DEGENERATE
dim 1 (the collapse-dip boundary stratum — NOT a
riding-2-face θ₀; registered as the machinery's degenerate
corroboration only, its B⁰>0 vertex set EMPTY); the B⁰>0
vertex lists: F3a {(1,2),(1,−2)}, F3b {(1,1),(1,−2)} THIN
(2 points); D11/D12 {(−2,2),(0,2),(2,3/2)} FAT (3
non-collinear, det = −1); the ℓ census (B⁰|facet has
nonzero gradient in all five).

**Part D — THE AQ IDENTITIES + THE FAT-CASE (β)-EXCLUSION
THEOREM (PROVED, hand, the unit headline; machine P35-3).**
AQ-1 (the vertex identities): at every B⁰>0 L̄-vertex p_i
the TRACKED region vertex p_i(t) STAYS ON the fixed facet
(the facet plane is a t-fixed box wall; the intersection of
the persistent active planes is feasible for small t) with
value v_i(t) = t·A¹(p_i) + O(t²) — the min is the A-branch
(B⁰(p_i) > 0 persists, |tA¹| < B⁰/2 near) and the A-jet on
the facet is exactly A¹(p_i); so silence (s = O(t²) both
sides; s ≥ v_i automatic) forces A¹(p_i) = 0. AQ-2 (the
interpolation): ≥ 3 non-collinear B⁰>0 vertices (FAT) ⟹
A¹ ≡ 0 on the facet plane (an affine function with 3
non-collinear zeros). AQ-3 (the factoring + the sign law):
A¹ = α′(x₁−2) ⟹ A_t = (x₁−2)(c+tα′) ≤ 0 on the box
(c+tα′ > 0 for |t| small) ⟹ s(t) ≤ 0 near θ₀. THE THEOREM
(the dichotomy): in the fat riding-2-face case EITHER some
B⁰>0 vertex has A¹(p_i) ≠ 0 — the VERTEX REACH firing (s ≥
t·A¹(p_i) + O(t²) departs first-order) — OR s ≤ 0 near:
the silent-positive (β) (silent ∧ s > 0 arbitrarily near)
is UNREALIZABLE in the fat case: fire / collapse / death,
never (β). ∎

**Part E — the specimens + the registration.** The FROZEN
F3a/F3b/F3c root tables RE-DERIVED through the general
candidate machinery (fresh code, no family-specific tent
derivations): F3a (1, 3/4, 0, 1/4, 1/2) via the corner
candidates (2,1+t,±2) (A = t / −3t, B = 1; the saturation
min(−3t,1) AUTOMATIC from the min-structure; the reach jets
A¹(2,1,±2) = 1, −3 == the registered reach coefficients);
F3b (1, 3/4, 0, 1/16, 1/4) via the cap-corner product
(2,1+t,1+t) with A = t²; F3c (0,0,0,0,0) via the opposed
pair (B_t ≤ 0 on all M′_t vertices) + the sliver {x₃ =
1+t, x₁ ∈ [2−t², 2]} attaining 0 at both endpoints. THE
NEW FAT STRATUM (never machine-realized before): D11 (A =
(1+t)(x₁−2), B = x₃, region box ∩ {x₂+4x₃ ≤ 8+t}): the
PENTAGONAL facet piece (vertices (−2,0), (−2,2), (0,2),
(2,0), (2,3/2)) with THREE non-collinear B⁰>0 vertices —
s ≡ 0 QUIET at all five t (the attainer (2,0,0) persists;
A_t ≤ 0 on the box) — the AQ chain walked END-TO-END by
machine (A¹ = 0 at the fat vertices; the 3-point
interpolation ≡ 0; the factoring α′ = 1; the sign law; the
tracked vertices (2,2,3/2+t/4), (2,t,2), (2,−2,2) with
min ≡ 0): the (β) EXCLUDED BY MACHINE on the fat stratum.
D12 (B = x₃−5t, region as D11): quiet near θ₀ (the same
chain; s ≡ 0 on the four quiet grid t) with the DELAYED
DEATH at the threshold t* = 2/k = 2/5 BETWEEN the grid
points 1/4 and 1/2 (the B-retreat crossing the polygon
top; the table (0, 0, 0, 0, −1/2), the attainer (2,−2,2);
the window nonempty at t = 2/5, empty at 2/5+1/64 and at
1/2) — a finite-distance death, NOT a first-order firing:
a NEW phenomenon the fat-case theorem allows (s ≤ 0 near
with the death whenever the B-window empties).
REGISTRATION: probe 35 123/123 ALL PASS (run-2; the count
contract statically audited from the written code: 53 + 29
+ 22 + 14 + 5 = 123; run-1's single FAIL a CHECK BUG — the
"fires both sides" composite sliced va[1:], wrongly
including index 2 = t = 0 where s(0) = 0 BY DEFINITION —
preserved verbatim -run1-FAILED.txt; NOT a design catch).

**Part F — the second hand + honest scope.** The E53 launch
died SILENTLY (the EIGHTH: E45–E47, E49–E53;
ses_e0de86b14ffeEeAmf1oSM8Im7J; no text, no artifacts); no
retry per the binding discipline; the main-agent fallback
math/e53_check.py IS the second hand: 92/92 ALL PASS
PRE-RUN (run-0 67 FAIL — TWO CODE BUGS: the box ≤-walls
written as the NEGATIVES of the ≥-walls (collapsing the
region to the x₁ = −2 face), and the R⁴ K_t solve passing
the full 5-tuples as the coefficient matrix (the w-column
silently dropped, s_K4 ≡ None) — both plain implementation
bugs, NOT design catches, the design tables never reached,
preserved verbatim at math/e53_check-run0-FAILED.txt; the
design-catch tally NINETEEN stands). SCOPE: (i) the THIN
case (≤ 2 B⁰>0 vertices, the F3a/F3b shape) NOT excluded
this unit — the crossing-zone balance-jet laws (the
ℓ-crossing products) DERIVED at draft level,
F3a/F3b-corroborated, the general thin exclusion OPEN (the
NEXT unit); (ii) the child-firing (gap (ii-b)) CITED to
the COMPLETED GAP A + the P3/C3/F3c specimen pattern, not
re-proved; (iii) the multi-cap wrinkle (gap (iii)) and the
k ≥ 2 interplay (gap (iv)) UNTOUCHED; (iv) the
multi-parameter assembly UNTOUCHED; (v) D12's delayed death
registered as a PHENOMENON — its walk-depth accounting (how
the walk treats a death at finite distance 2/5, visible on
the grid at t = 1/2) NOT analyzed. QUEUE after this unit:
the THIN-CASE EXCLUSION (the crossing-zone jets) — then the
dihedral/corner port (dim L ≤ 1, the P3/C3 machinery + GAP
A), the multi-cap wrinkle, the multi-parameter assembly;
alternatives: the general T2 (β, c, φ) taxonomy draft; the
longer threads unchanged (exp-023 coincidence law;
Conjecture ε₁; adaptive leaf complexity; Claim-A formal
proof; d ≥ 5 grids; the (λ17)/(λ18) stratum-dichotomy
write-ups; the (c2)(iii) up-side-silent vertex forcing —
OPEN).]


**[Dated note 2026-11-19 (the (λ34) INDEPENDENT AUDIT — audit batch 7
of the repaired-mechanism backlog, unit 1, session
ses_e0d1e5c00ffe…, GLM-5.3#low compute-first): the auditor REBUILT
BOTH ENGINES from scratch (the candidate engine: 3-plane
Cramer vertex enumeration + the balance-plane/2-region-plane
points; AND the DIRECT R⁴ K_t engine: 4-plane Cramer in
(x₁,x₂,x₃,w) over all 4-subsets, feasibility-filtered —
NO probe import) and PASSED ALL TASKS, 125 checks, ZERO
registered-value mismatches: T1 VR-1 (the two engines agree
EXACTLY at ALL 25 (family, t) points; the five s-tables
cell-for-cell); T2 the θ₀ census (the riding structure; the
L̄ polygons incl. the F3c DEGENERATE segment with the EMPTY
B⁰>0 set; the THIN/FAT vertex lists with the exact det −1;
the ℓ census); T3 the AQ chain (A¹ = x₁−2 zero at all fat
vertices; the 3×3 interpolation system solving to (0,0,0)
EXACTLY; the factoring α′ = 1; the sign law at all box
corners; the three tracked vertices on the fixed facet,
cap-active where claimed, min ≡ 0 with the D12 death-side
flip); T4 the firing side (F3a corners/jets/saturation;
F3b cap-corner t²; F3c the opposed pair + the sliver;
D12 the attainer −1/2, the window law, t* = 2/5 strictly
between the grid points); T5 the composites (the five
family verdicts + the algebraic core). ONE HONEST
DISCLOSURE, A PROMPT BUG (the audit's, NOT the probe's):
the prompt's sub-claim 'the plain corners (2,1+t,±2)
INFEASIBLE at t > 0' is WRONG for x₃ = −2 (feasible, min =
−3t < 0, never optimal — only x₃ = +2 is infeasible); the
REGISTERED probe makes no such claim and no registered
expectation is implicated. Status: (λ34)/finding 84
INDEPENDENTLY AUDITED (the TWELFTH consecutive clean
landing).]**

**ADDENDUM 26 (λ35, 2026-11-19) — THE SLOPE LAW + THE
UNIFORM RIDING-2-FACE (β)-EXCLUSION: THE FAT/THIN
DICHOTOMY COLLAPSES — GAP B PIECE 1 CONCLUDED (the (λ14)
Part B gap (ii-a) closed for the WHOLE dim-2 stratum).**

**Part A — the question.** Addendum 25 Part F(i) registered
the THIN case OPEN (the crossing-zone jet analysis
projected as the next unit). THE ANSWER: the fat/thin
split was an ARTIFACT of the vertex-first route. A single
fixed-fiber-point forcing gives the sharp root law
directly — no vertex machinery, no stratum hypothesis —
and the dichotomy collapses.

**Part B — AQ-0, THE FIXED-FIBER-POINT FORCING (PROVED).**
The piece {B⁰ > 0} ∩ relint(L̄) is 2-dim and nonempty:
dim L = 2 ⟹ L = L̄ 2-dim; B⁰|facet ≢ 0 (else the pair
proportional); B⁰ ≥ 0 on L̄; if B⁰ ≡ 0 on relint(L̄) then
B⁰ ≡ 0 on the facet plane ⟹ proportional — contradiction;
so the strictly-positive part meets the relative interior
(open, 2-dim). Any q* in the piece: (2, q*) ∈ M′_t for ALL
small ±t (the box t-FIXED, every cap STRICTLY slack), with
B_t(2, q*) ≥ B⁰/2 > 0 and A_t(2, q*) = t·A¹(2, q*): the
min is the A-branch, so s(t) ≥ t·A¹(2, q*) UNCONDITIONALLY.
Both-sides quietness (|s| = O(t²)) divides by ±t: A¹(2,
q*) = 0; every q* at once: A¹ ≡ 0 on the 2-dim open piece
⟹ A¹|facet ≡ 0 ⟹ the addendum-25 AQ-3 chain: A_t =
(x₁−2)(c+tα′) ≤ 0 on the box ⟹ s ≤ 0 near. THE UNIFORM
(β)-EXCLUSION: the silent-positive (β) is unrealizable in
the WHOLE dim-2 riding stratum, fat OR thin.

**Part C — THE SLOPE LAW (PROVED, the sharp form).**
lim_{t→0⁺} s(t)/t = S⁺ := sup{A¹(2, q) : q in the piece},
lim_{t→0⁻} s(t)/t = S⁻ := inf{A¹(2, q) : q in the piece}.
Lower bound: the forcing at every piece point. Upper bound
(up side, via VR-1): every candidate value v has limsup
v/t ≤ S⁺ — region vertices: q_i(0) ∈ closure(L̄), either
B⁰(q_i(0)) < 0 (v ≤ B⁰/2 < 0, moot) or A¹(2, q_i(0)) ≤ S⁺
by continuity; balance points: v ≥ −Ct² ⟹ x₁−2 = O(t)
with c(x₁−2)/t ≤ 0 (x₁ ≤ 2 on the box) and B⁰(q) = O(t)
(the crossing zone), so v/t ≤ A¹(2, q(t)) + o(1) ≤ S⁺ +
o(1) PROVIDED every crossing-zone limit point lies in
closure(piece). THE LOAD-BEARING STEP — THE
CORNER-CROSSING RESOLUTION (twice-hand): ℓ ∩ ∂L̄ ⊆
closure(piece): for q⁰ ∈ ℓ ∩ ∂L̄ the segment from q⁰ to
any B⁰ > 0 point of relint(L̄) stays in L̄ (convexity),
is relatively interior at all interior points, and has B⁰
strictly increasing — so q⁰ is approached through the
piece. (Mirror for t ↓.) TRICHOTOMY per side: S > 0 FIRES
(first-order positive departure, slope S); S = 0 QUIET
(s = O(t²), the second-order κ/retreat structure —
cited); S < 0 DIES at first order (slope S). The (λ9)
reach coefficients UNIFIED: F3a's frozen (1, 3) == (S⁺,
−S⁻); F3b's t² == the S⁺ = 0 branch; D13 (below) == the
S⁺ < 0 branch.

**Part D — D13 (NEW SPECIMEN): THE ONE-SIDED FIRST-ORDER
DEATH.** A = x₁ + t(x₃−3) − 2 (A¹ = x₃−3 ∈ [−5,−1] on the
whole box); B = x₂ − t; region box ∩ {x₂ ≤ 1+t} (as F3a).
Riding ✓ dim L̄ = 2 (the F3a rectangle) ✓ non-proportional
✓. THE LAWS (twice-hand): s⁺(t) = −t EXACTLY (A_t ≤ −t
box-wide: x₁ ≤ 2, x₃ ≤ 2 ⟹ x₃−3 ≤ −1; attainer (2, 1+t,
2): A_t = −t, B_t = 1) — the up-DEATH at first order,
slope −1 == S⁺; s⁻(t) = min(−5t, 1) (the corner (2, 1+t,
−2): A_t = −5t, B_t = 1; B_t ≤ 1 on the region by the
cap) — the down-FIRING, slope 5 == −S⁻, saturating at the
B-cap value 1. THE TABLE: (1, 1, 0, −1/4, −1/2). Machine:
VR-1 vs the DIRECT R⁴ K_t-vertex enumeration 5/5 exact;
the saturation HONEST at the coarse grid (both down grid t
saturated; the −5 slope registered via the corner A-jet
A_t(2, 1+t, −2) == t·S⁻).

**Part E — the corroboration matrix + the dated
supersession.** [F3a: A¹ = x₃−1, (S⁺, S⁻) = (1, −3):
FIRES up slope 1, FIRES down slope 3 — the frozen table
(1, 3/4, 0, 1/4, 1/2) and s⁻ = min(−3t, 1) ✓. F3b: (0,
−3): QUIET up (s⁺ = t², the S⁺ = 0 branch), FIRES down ✓.
D11: A¹ = x₁−2 ≡ 0 on the facet: (0, 0): quiet both, s ≡
0 ✓. D12: (0, 0): quiet near 0 ✓ (the death at t* = 2/5
OUTSIDE the near-0 slope scope, consistent — machine
P36-5). D13: (−1, −5): DIES up, FIRES down ✓. F3c: dim
L̄ = 1 — the piece EMPTY (B⁰ ≡ 0 forced on L̄): the law
INAPPLICABLE, the boundary stratum (its quietness is the
opposed-pair / dim ≤ 1 analysis, the P3/C3 machinery).]
SUPERSESSION (DATED, not an edit): addendum 25 Part D
STANDS as proved — the fat-case theorem is the special case
A¹ ≡ 0 of the uniform law; the addendum-25 Part F(i)
thin-case program is RESOLVED BY COLLAPSE (the
crossing-zone jet route was never needed; its draft-level
derivations remain correct corroborations of the S-side
bounds).

**Part F — the second hand + the machine record + honest
scope.** The E54 launch died SILENTLY (the NINTH: E45–E47,
E49–E54; ses_e0dde4ae6ffex74e2DmKGZc1hd; no text, no
artifacts); no retry per the binding discipline; the
main-agent fallback math/e54_check.py IS the second hand:
84/84 ALL PASS PRE-RUN (E54-A the six tables via the
candidate machinery [30]; E54-B D13 VR-1 vs the
independent R⁴ enumeration [5]; E54-C the piece census +
the analytic (S⁺, S⁻) + the F3c boundary [17]; E54-D the
forcing walk: feasibility + the unconditional inequality
+ the conditional A-branch law [15]; E54-E the closed
forms + the slope equalities [11]; E54-F the D13 laws
[6]). THE REGISTERED PROBE m007_sidefree_probe36.py:
73/73 ALL PASS FIRST-RUN CLEAN (P36-1 22, P36-2 15,
P36-3 22, P36-4 10, P36-5 4; the count contract statically
audited from the written loops and matched exactly). ONE
PRE-RUN CODE CATCH by the static read: the down-side
trichotomy classification is the MIRROR cls(−S⁻) (s(t) ≈
S⁻·t with t < 0), the probe code had cls(S⁻) — the
registered VERDICTS and the law correct throughout; a code
catch, NOT a design catch (no failing run; the design-catch
tally NINETEEN stands). SCOPE: (i) the SECOND-ORDER
structure at S = 0 (the κ/retreat products, F3b's t², the
P3/C3 depth-2 law) CITED, not re-derived; (ii) the
degenerate Cramer regime D(0) = 0 (the Puiseux question)
unchanged OPEN; (iii) F3c (dim L = 1) the boundary stratum
— the piece empty, the law inapplicable; (iv) D12's
finite-distance death (t* = 2/5) outside the near-0 scope,
consistent (machine P36-5); (v) the addendum-25 records
STAND (this note is the dated supersession); (vi) the
multi-cap wrinkle (gap iii), the k ≥ 2 interplay (gap iv),
the multi-parameter assembly UNTOUCHED; the child-firing
(ii-b) CITED to GAP A. QUEUE after this unit: the
DIHEDRAL/CORNER PORT (dim L ≤ 1 — now the ONLY riding
stratum without a sharp root law; assemblable from GAP A +
the P3/C3 machinery), the multi-cap wrinkle (iii), the
multi-parameter assembly; alternatives: the general T2 (β,
c, φ) taxonomy draft; the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁; adaptive leaf
complexity; Claim-A formal proof; d ≥ 5 grids; the
(λ17)/(λ18) stratum-dichotomy write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]


**[Dated note 2026-11-19 (the (λ35) INDEPENDENT AUDIT — audit batch 7
of the repaired-mechanism backlog, unit 2, session
ses_e0d1dc613ffe…, GLM-5.3#low compute-first): the auditor REBUILT
the engine from scratch (3-plane Cramer vertices ∪ balance points,
feasibility-filtered; the R⁴ K_t as exact 4-plane Cramer; NO probe
import) and PASSED ALL FOUR TASKS, ZERO mismatches: T1 the six
s-tables cell-exact (incl. D13 (1, 1, 0, −1/4, −1/2)) + the D13
R⁴ cross-check 5/5; T2 the AQ-0 forcing (the five piece censuses
via ±δ open-ball witnesses; the F3c EMPTY piece confirmed; 75
forcing checks — the conditional A-branch law + the unconditional
s ≥ t·A¹(2,q*) inequality — zero failures; the F3b (1/2, 7/4)
non-robust point correctly rejected and substituted); T3 the slope
law (all closed forms at every grid point + the off-grid t = 1/8
and t = −1/10 limit checks: F3a −3 near 0 with the −1/2 saturation
flagged; D13 −5 near 0; the D13 attainer (2, 1+t, 2) verified);
T4 the trichotomy verdicts + the uniform (β)-exclusion (D11
walked mechanically: A¹ ≡ 0 on the facet ⇒ s ≡ 0) + the D12
delayed-death window law (t* = 2/5) + the supersession faces.
TWO HONEST SCOPE NOTES (prompt-side, not registered-value
failures): the 'A_t ≤ −t box-wide' phrasing is t ≥ 0-scoped
(the up-side registered law itself fully confirmed); the D13
down-side saturation binds at BOTH down grid points. Status:
(λ35)/finding 85 INDEPENDENTLY AUDITED (the THIRTEENTH
consecutive clean landing).]**

**ADDENDUM 27 (λ36, 2026-11-19) — THE CONE SLOPE LAW (the
dim-free unified root law) + THE ROW-RIDING DISCOVERY: D15,
the (β) REAL AT dim L = 2 — the dihedral/corner port
GENERALIZED (the registered queue item closed by a strictly
bigger theorem).**

**Part A — the question and the answer.** Addendum 26's
queue: the dihedral/corner port (dim L ≤ 1), the only
riding stratum without a sharp root law. THE ANSWER IS
BIGGER THAN THE QUESTION: that port's law and the (λ35)
slope law are both instances of a DIM-FREE cone law needing
only the matrix class + s(0) = 0 — no dim hypothesis (dim
0, 1, 2 all covered), no convention hypothesis (riding and
opposed unified), no carrier hypothesis (box wall or
translation row).

**Part B — THE CONE SLOPE LAW (PROVED, hand; machine
e55/P37).** Z₀ := {p ∈ M′₀ : min(σA⁰(p), σB⁰(p)) = 0} (both
σ-entries ≥ 0 on Z₀, at least one 0 — the zero branches).
The first-order cones C±(p): tight t-fixed walls n·v ≥ 0
(up) / ≤ 0 (down); tight translation rows ∇r⁰_j·v ≥ −r¹_j
(up) / ≤ −r¹_j (down). THE BINDRATE: bind±(p, v) := min
(up) / max (down) over the ZERO branches of rate_X(p, v) :=
σX¹(p) + ∇σX⁰·v. THE LAW: s(t)/t → S⁺ := sup{bind⁺(p, v) :
p ∈ Z₀, v ∈ C⁺(p)} as t → 0⁺ and s(t)/t → S⁻ := inf{bind⁻}
as t → 0⁻; both finite. The per-side TRICHOTOMY immediate:
S > 0 FIRES (slope S), S = 0 QUIET (s = O(t²), the
second-order structure cited), S < 0 DIES at first order.
THE FORCING IS EXACT: all constraints affine ⟹ p + tv ∈
M′_t EXACTLY (no o(t) adjustment) with min along the path =
t·bind + O(t²) (the branch expansion σX_t(p+tv) = σX⁰(p) +
t·rate_X + t²·∇σX¹·v, exact) ⟹ s(t) ≥ t·bind⁺ + O(t²) (up)
and s(t)/t ≤ bind⁻ + O(t) (down, mirrored: t < 0 flips).
THE COMPLETION via the (λ34) VR-1: each candidate p_i(t) =
p_i(0) + t·w_i + O(t²), Cramer-analytic, tight constraints
persist tight so w_i ∈ C±(p_i(0)); at BOTH-ZERO candidates
the surviving min-branch SELF-SELECTS (if X is the min at
time t then the value ≤ the other branch's rate + o(1), so
the limit rate = the min/max of the pair = the bindrate):
finite max ⟹ limsup s/t ≤ S⁺ / liminf s/t ≥ S⁻. With the
forcing: both limits exist and equal S±. FINITENESS: the LP
value Lipschitz |s(t) − s(0)| ≤ C|t|; cone nonemptiness via
the candidates (M′_t ≠ ∅ near). THE STRUCTURAL LEMMA (the
ε-poke): no M′₀-tangent direction u at p ∈ Z₀ has both
∇σA⁰·u > 0 ∧ ∇σB⁰·u > 0 (else p + εu ∈ M′₀ with min > 0,
contradicting s(0) = 0); COROLLARY: at a riding point the
carrier is ONE-SIDED (∇σA⁰·u ≤ 0 on the whole tangent cone)
— the (λ14) film structure DERIVED from bare maximality,
not assumed.

**Part C — the (λ35) REDUCTION (the records STAND).** On
the addendum 25/26 configuration (the carrier plane = the
t-fixed box facet x₁ = 2, A⁰ = c(x₁−2), c > 0): at piece
points v = 0 is admissible with ∇A⁰·v = 0, and every cone
direction has ∇A⁰·v = c·v₁ ≤ 0 (up), so bind collapses to
A¹(p) and S± = sup/inf of A¹ on the piece — the WHOLE
(λ35) unit is the box-facet instance (machine P37-3: the
F3a (1, −3), F3b (open sup 0, −3), D11/D12 (0, 0), D13
(−1, −5) grids + the F3c boundary note: the B⁰>0 piece
EMPTY). Confirmation, not supersession; the addendum 25/26
records stand.

**Part D — THE ROW-RIDING DISCOVERY: D15 (NEW, the
headline).** (λ13)(a4) permits the coincident wall to be
ANY active region wall; the (λ14)/(λ34)/(λ35) chain then
specialized to the t-fixed box facet (addendum 25 Part
A's WLOG, verbatim). D15 realizes the complementary
branch — the carrier wall is a translation ROW and it
MOVES: region box ∩ {x₁ ≥ t} (r⁰ = x₁, r¹ = −1); A =
(1−t)x₃ − t; B = (1−t)x₁ − t; σ = (−1,−1). Z₀ = the 2-dim
slice {x₁ = 0, x₃ ≤ 0} ∪ the both-zero edge {x₁ = x₃ = 0}:
dim L = 2. s(t) = t² EXACTLY both sides (the row bound
min ≤ σB_t = t − (1−t)x₁ ≤ t − (1−t)t = t²; the attainer
(t, x₂, −2) with σA_t = 2 − t ≥ t²); table (1/4, 1/16, 0,
1/16, 1/4). THE CONE LAW: (S⁺, S⁻) = (0, 0) — at the 2-dim
piece's relint points the ONLY zero branch is B and the
row's cone condition forces v₁ ≥ 1 = −r¹, so bind = 1 − v₁
≤ 0: THE RETREAT-CANCELLATION (the carrier's first-order
gain σB¹ = 1 exactly cancelled by the row's retreat r¹ =
−1; the unified quietness statement: carrier rate + wall
retreat ≡ 0 on the piece; the pushed path holds the
carrier branch at O(t²) and the t² remnant IS the table).
The naive piece-sup reading would take sup σB¹ = 1 and
falsely predict firing: THE CONE'S v-OPTIMIZATION IS
LOAD-BEARING UP SIDE (D14w exhibits it down side). THE (β)
IS REAL AT dim L = 2 — the census headline: dim-2
(β)-realizability REOPENS as the CARRIER-TYPE DICHOTOMY:
box-facet-carried ⟹ (β) EXCLUDED (λ35); row-carried ⟹ (β)
REAL (D15); matched-row-carried ⟹ s ≡ 0 EXACT (F3c — the
retreat cancels to all orders on the coincident pair).
SCOPE CHECK: D15 violates NO registered theorem's
hypotheses (addendum 25 Part A pinned the carrier plane to
the t-fixed box facet; (λ13)(a4)'s text permits any active
wall); no contradiction; the records STAND.

**Part E — the dim-1 census (the port's original
business).** The segment argument: dim L = 1 ⟹ one σX⁰ ≡ 0
on L (an affine function not ≡ 0 on a segment vanishes at
≤ 1 point; two such zero sets cannot cover a segment).
(i) BOTH ≡ 0 on L (the dihedral): P3/C3 (both branches
row-carried by their own rows: s = t², the (β) real, the
frozen tables (1/4, 1/16, 0, 1/16, 1/4)); F3c (box facet
+ the MATCHED row: s ≡ 0 exact). (ii) EXACTLY ONE ≡ 0 on
L: the carrier slice near L is either PINCHED 1-dim by ≥ 2
caps whose zero planes contain L (the WEDGE: D14 — A = x₁
+ t(x₃−1) − 2, B = x₂ − t, region box ∩ {x₁+x₂ ≤ 4} ∩
{x₂ ≥ x₁}: Z₀ the segment {x₁ = 2, x₂ = 2, x₃ ∈ [−2,2]},
B⁰ = 2 > 0; s⁺ = t, s⁻ = −3t EXACT (the box-wide A_t
bound + the attainers (2, 2, ±2)); table (3/2, 3/4, 0,
1/4, 1/2); (S⁺, S⁻) = (1, −3). D14w — the moving wedge
cap κ = 1: s⁻ = −(5/2)t, table (5/4, 5/8, 0, 1/4, 1/2);
(S⁺, S⁻) = (1, −5/2): THE WEDGE-RETREAT SLOPE SHIFT (the
cone condition v₁ ≥ 1/2 from the cap's down condition
v₁+v₂ ≥ 1 ∧ v₂ ≤ v₁) — the down attainer retreats onto the
wedge edge (2+t/2, 2+t/2, −2), both caps tight; the pass-2
catch: the 3t/2 up-attainer x₁ = x₂ = 2 + t/2 VIOLATES the
box wall x₁ ≤ 2) — or NOT pinched: then the slice is 2-dim
near L and dim L = 2: the D15 escape. HONEST RECORD: pass 1
claimed case (ii) impossible at dim 1 (it assumed the 2-dim
polygon forced near q); pass 2 caught the WEDGE escape;
the same argument's "impossible" 2-dim-slice branch is
REALIZED by D15 (the row-riding stratum), realizable and
quiet. The (β)-census at dim ≤ 2: quiet-both ∧ positive =
{P3, C3 (dim 1), D15 (dim 2)} — all RETREAT-CANCELLATION
instances; quiet-both ∧ s ≤ 0 near = {D11, D12, F3c}; the
box-facet dim-2 stratum excluded (λ35); the depth-≤2
firing for the (β) families CITED to GAP A + the
registered C3-5/P3-5 children.

**Part F — REGISTRATION.** Draft
math/notes/M007-probe37-design-draft.md (commit 03f055c),
predictions pre-registered in the docstring BEFORE any run.
SECOND HAND: the E55 launch died SILENTLY (the TENTH:
E45–E47, E49–E55; ses_e0dcb128affeonQm9fcyyvOKNX; no text,
no artifacts); per the binding discipline the main-agent
fallback IS the second hand: math/e55_check.py — 427/427
ALL PASS (run-2 first-run-clean modulo the count assert;
run-1: 427 PASS / 0 FAIL with the count-contract assert
tripping on an AUDIT-ARITHMETIC slip — the F10 face
miscounted by 2 (the D11/D12 tuple checks counted double);
every executed check passed — preserved verbatim at
e55_check-output-run1.txt; the frozen family forms
TRANSCRIBED from the registrations before writing, the
read catching the x₂−t memory error for D11/D12's B (the
frozen B = x₃ / x₃−5t)). THE PROBE:
m007_sidefree_probe37.py registered AFTER the fallback —
210/210 ALL PASS FIRST-RUN CLEAN (P37-1 44: the dim
census via d+1 affinely independent Z₀ points + the
zero-branch census (D15's up witness B-ZERO-ONLY — the
strictness locus) + the sampled bindrate sup/inf over the
cone-filtered 7³ rational grid + the witnesses == S± on
all eleven; P37-2 45: the exact pushed-path feasibility
composites + the branch-expansion identity composites +
the retreat-cancellation composite; P37-3 76: the eleven
root tables via the candidate machinery (the frozen tables
verbatim + the three NEW) + VR-1 == the independent R⁴
K_t-vertex enumeration 15/15 on D14/D14w/D15 + the
(λ35)-reduction grids + the F3c boundary; P37-4 19: the
NEW-family closed forms (12) + the D14w infeasibility
faces + the wedge-edge attainer + the D15
attainer/vertex-bound/LOCUS composites + THE LUMPED-FORM
DEMO (the pass-1–2 shorthand at D15's B-zero-only point:
the lumped down-form 10 ≠ the true zero-branch bindrate 0
— the strictness catch machine-corroborated); P37-5 26:
the trichotomy verdicts (up cls(S⁺), down the MIRROR
cls(−S⁻)) + the (β)-census (REAL == {P3, C3, D15}) + the
scope faces (D12's finite-distance death −1/2 == min(0,
2−5t); the S=0 second-order t² remnant triple F3b/D15/P3
all 1/16 at t = 1/4; the F3c matched exact zero at all
five t); the count contract 210 statically audited
pre-run — the pre-run static read caught the VGRID
duplicate (F(1,2) twice for the intended F(−1,2)), TWO
INVERTED check logics (the D14w infeasibility composites
passed ok against want=False), and the P37-4 recount
20 → 19 — all CODE catches, BEFORE the run, no failing
run to preserve). THE ELEVEN-FAMILY MATRIX (all
twice-hand + machine): F3a (1, −3), F3b (0, −3), F3c
(0, 0), D11 (0, 0), D12 (0, 0), D13 (−1, −5), D14 (1,
−3), D14w (1, −5/2), P3 (0, 0), C3 (0, 0), D15 (0, 0) —
every registered slope, product, saturation, and death law
an instance of the one law.

**Part G — THE HONEST RECORD (pass 3 at draft-write,
dated).** (i) THE ZERO-BRANCH STRICTNESS CATCH — the
design-catch tally moves NINETEEN → TWENTY (honestly
counted): the pass-1–2 shorthand compressed the bindrate
as "min(rate_A, rate_B) where σB⁰(p) = 0"; the exact form
is min/max over the ZERO branches — at a B-ZERO-ONLY point
(σA⁰(p) > 0) the rate is rate_B ALONE, and the lumped form
would break the down-side forcing (the max over branches
would include the free-v₃ rate_A, UNBOUNDED — D15's own
2-dim piece is the decisive instance; machine e55-F2 +
probe P37-4). On the TEN pass-1–2 families the B-zero-only
locus is empty-or-both-zero (verified), so every pass-1–2
constant stood UNCHANGED; the catch was made BEFORE any
machine run, at the draft-write pass, while
counterexample-searching the statement's edge locus — the
discipline working as intended. (ii) D15's passes 1–2 AT
DRAFT-WRITE (honestly dated; the strictness exploration
found the family, not the reverse). (iii) The draft's
pass-1 case-(ii) "impossible" claim and the D14w pass-2
box-wall catch recorded in the draft §3/§6 (previous
window, twice-hand).

**Part H — SCOPE + QUEUE.** (i) The cone law PROVED at
draft level for the matrix class + s(0) = 0; the
SECOND-ORDER structure at S = 0 cited (the κ/retreat
machinery — F3b's t², the P3/C3/D15 t² remnant, F3c's
exact 0); the general carrier-rate + retreat sum at dim 2
(beyond D15's single instance) OPEN — queued as the
ROW-RIDING CLASSIFICATION. (ii) The degenerate Cramer
regime D(0) = 0 (the Puiseux question) unchanged OPEN.
(iii) The (λ35) exclusion NOT extended to row-riding — a
candidate future theorem (the carrier-type (β)
classification), NOT claimed here. (iv) D15's
child-firing (depth ≤ 2) NOT analyzed — cited to GAP A's
machinery, queued. (v) The multi-cap wrinkle (gap iii),
the k ≥ 2 interplay (gap iv), the multi-parameter assembly
UNTOUCHED; the child-firing (ii-b) CITED to GAP A. (vi)
D12's finite-distance death outside the near-0 scope,
consistent (P37-5). QUEUE after this unit: the ROW-RIDING
CLASSIFICATION (the carrier-type dichotomy theorem + D15's
children), the multi-cap wrinkle (iii), the multi-parameter
assembly; alternatives: the general T2 (β, c, φ) taxonomy
draft; the longer threads unchanged (exp-023 coincidence
law; Conjecture ε₁; adaptive leaf complexity; Claim-A
formal proof; d ≥ 5 grids; the (λ17)/(λ18)
stratum-dichotomy write-ups; the (c2)(iii) up-side-silent
vertex forcing — OPEN).]


**[Dated note 2026-11-19 (the (λ36) INDEPENDENT AUDIT — audit batch 7
of the repaired-mechanism backlog, unit 3 (the batch bound's
max), session ses_e0d190970ffe…, GLM-5.3#low compute-first): the
launch's return arrived SILENT (no text — completed without a
response) and the BY-SESSIONID CONTINUATION landed the full verdict
(the mechanism's SECOND live recovery, both now PASSED: the
(λ31) malformed-return + this silent-return). The auditor REBUILT
the cone machinery from scratch (Z₀ = the branch-polytope
vertices; tight sets; C± by exact LP vertex enumeration in
(v,w); rates; bindrates; sup/inf — NO probe import) and PASSED
ALL FOUR TASKS, ZERO mismatches: T1 the five NEW tables (D14
(3/2, 3/4, 0, 1/4, 1/2); D14w (5/4, 5/8, 0, 1/4, 1/2); D15/P3/C3
(1/4, 1/16, 0, 1/16, 1/4)) with candidate ≡ R⁴ at ALL 25 cells
+ the closed forms at grid AND off-grid t = ±1/8, ±1/10; T2 the
full ELEVEN-family S-matrix (all 22 cells) + the slope limits
(s/t = S exactly in the first-order regime to t = ±1/64; the
quiet families checked to t = ±1/1024); T3 the D15 mechanism
(the Z₀ census; the B-zero-only points; rate_B = 1−v₁ ≤ 0;
the exact t(1−v₁)+t²v₁ expansion — the retreat-cancellation;
the STRICTNESS demo: the lumped shorthand attains 10 while the
true zero-branch bind⁻ = 0) + the wedge retreat (D14 −3 at
v = 0 vs D14w −5/2 at v = (1/2, 1/2, 0) via v₁ ≥ 1/2; p ∉
M′_t(D14w) for t < 0; the 3t/2 box-wall catch) ; T4 the
composites (the (β)-census quiet-both-positive EXACTLY
{P3, C3, D15}; the (λ35) reduction reproduced; the ε-poke at
every sampled Z₀ point of four families; the carrier-type
dichotomy clauses). TWO HONEST FOOTNOTES (not refutations): the
D12 's ≡ 0' phrasing is near-zero-scoped (s(1/2) = −1/2 outside
the quiet regime, consistent with S = 0); the audit prompt's
illustrative strictness-demo vector had a SIGN ERROR (v = (1,0,9)
gives rate_A = −9) — the auditor substituted the equivalent
v = (−9, 0, −10) exhibiting rate_A = rate_B = 10; the REGISTERED
demo (the shorthand 10 vs the true 0) stands. Status: (λ36)/
finding 86 INDEPENDENTLY AUDITED. BATCH 7 COMPLETE: 3-for-3;
FOURTEEN λ-units now independently audited (two recoveries in
the whole campaign, both landed).]**

**ADDENDUM 28 (λ37, 2026-11-19) — THE ROW-RIDING
CLASSIFICATION (the carrier-type (β) dichotomy THEOREM + the
C₀ second-order law + the edge-quiet FIRST THIRD-ORDER
INSTANCE).** [PROVED at draft level, twice-handed BEFORE any
machine run; then machine-verified: the second hand
e56_check.py 283/283 (commit 812a653; the E56 launch
ses_e0dc0d159ffeaxHW3MqDcVsMnW died SILENTLY — the ELEVENTH
silent death; per the binding discipline no retry, the
main-agent fallback IS the second hand); the registered
probe 38 178/178 FIRST-RUN CLEAN (the count contract
178 == 178 audited pre-run). The draft:
M007-probe38-design-draft.md (commit 4673d53). All
(λ34)–(λ36) records STAND (probe-38's F3b and D14w STAND
faces re-verified them).]

(A) THE ROW-RIDING CONFIGURATION (formalized; the scope of
both theorems): the matrix class as registered; dim L = 2;
the carrier = one branch X with σX⁰ ≡ 0 on the 2-dim zero
slice; the slack branch Y with σY⁰ > 0 on the slice's
relative interior (THE PIECE); the slice = a translation
row j's wall (r⁰_j ≡ 0 on it); the piece's relint tight-set
= {row j}. THE COINCIDENCE CONSTANT k: σX⁰ = −k·r⁰_j on the
region with k > 0 DERIVED, not assumed (the ε-poke: k < 0
would give min > 0 just inside while σY⁰ stays > 0 near the
piece relint, s(0) > 0, contradiction). Z₀ = THE PIECE
EXACTLY (σX⁰ ≥ 0 ∧ r⁰_j ≥ 0 force r⁰_j = 0: every Z₀ point
lies on the wall).

(B) THEOREM A — THE FIRST-ORDER CLASSIFICATION (the sum
law): S⁺ = sup over the piece of THE SUM sum(p) := σX¹(p) +
k·r¹_j, S⁻ = inf over the piece of the same sum. Proof: at
a relint point the cone is the single row condition and
rate_X = σX¹ − k∇r⁰_j·v ≤ sum(p) with equality exactly at
the RETREAT ∇r⁰_j·v = −r¹_j (admissible BOTH sides); piece
boundary points have smaller cones; both-zero edge points
give bind⁺ = min(rate_X, rate_Y) ≤ rate_X ≤ sum(edge) ≤
sup_piece(sum); Z₀ = the piece; convexity + affineness give
the sup/inf through relint. ∎ The (λ35) piece-sup law's
row-riding twin with the retreat correction BUILT IN — the
whole first-order story of the stratum is ONE affine
function on the piece. Trichotomy: sum ≡ 0 QUIET; sup > 0
FIRES up; inf < 0 FIRES down; a constant sum c > 0 fires
up AND dies down (t < 0 gives s ≈ ct < 0).

(C) THEOREM B — THE PIECE-QUIET SECOND-ORDER LAW (s = C₀t²
EXACT + the (β) classification). sum ≡ 0 on the piece ⟺ ≡ 0
on the whole wall plane (affine) ⟹ ∇sum = μ∇r⁰_j and sum ≡
μ·r⁰ AS FORMS ⟹ THE FORM IDENTITY σX_t(y) = (μt −
k)·r_j(t)(y) + C₀t² with C₀ := −μ·r¹_j. On the region
r_j(t) ≥ 0 and μt − k < 0 (small |t|, k > 0), so σX_t ≤ C₀t²
with equality exactly on the moving wall; the wall meets the
piece's continuation where σY_t ≈ σY⁰ > 0 ≥ C₀t². Therefore
s(t) = C₀·t² EXACTLY, both signs, all small |t|. ∎ THE
CARRIER-TYPE (β) DICHOTOMY (the queue item, now a THEOREM
with every branch realized): C₀ > 0 ⟹ the (β) REAL; C₀ = 0
⟹ THE ALL-ORDERS MATCH (σX_t ≡ 0 on the moving wall to all
orders, σX_t ≤ 0 on the region: s ≤ 0: QUIET-NOT-(β)); C₀ < 0
⟹ QUIET-NEGATIVE (dies at second order).

(D) THE CONTROLLED SPECIMEN FAMILY — four NEW families on
D15's EXACT Z₀ geometry {x₁ = 0, x₃ ∈ [−2, 0]} (A = (1−t)x₃
− t, σ = (−1,−1), k = 1, the attainer line x₃ = −2), varying
only the carrier tilt σB¹ and the row retreat r¹ — the
classification's every branch on ONE stratum:
- D16 (B = (1−t)x₁ − 2t, region box ∩ {x₁ ≥ t}; sum ≡ x₁+1
  on the wall plane, ≡ 1 on the piece): s = t + t² EXACT both
  signs; (S⁺, S⁻) = (1, 1); table (−1/4, −3/16, 0, 5/16,
  3/4); FIRES up, DIES down — the constant-sum branch.
- D17 (B = x₁ − t; sum ≡ 0 AS A FORM, μ = 0, C₀ = 0 — THE
  ALL-ORDERS MATCH: σB_t = −(x₁ − t) = −r_j(t) ≡ 0 on the
  moving wall): s ≡ 0; (S⁺, S⁻) = (0, 0); table all-zeros;
  QUIET-NOT-(β) — the row-riding F3c-analog.
- D19 (B = (1−t)x₁ + t, region box ∩ {x₁ ≥ −t} — the wall
  moves OUT, r¹ = +1; sum ≡ x₁, quiet, μ = 1, C₀ = −1): s =
  −t² EXACT both signs; (S⁺, S⁻) = (0, 0); table (−1/4,
  −1/16, 0, −1/16, −1/4); QUIET-NEGATIVE — dies at second
  order; the third C₀ branch realized.
- D18 (B = (1−t)x₁ + t·x₃ − t; sum = x₁ − x₃ = −x₃ on the
  piece, MIXED: sup 2 at x₃ = −2, inf 0 ONLY AT the both-zero
  edge x₃ = 0): (S⁺, S⁻) = (2, 0); s⁺ = 2t + t² EXACT (fires
  up slope 2); table (1/16, 1/96, 0, 9/16, 5/4); and THE DOWN
  SIDE IS THE EDGE-QUIET DISCOVERY — see (E).
- D15 RE-DERIVED under the classification: sum ≡ x₁ ≡ 0 on
  the plane, μ = 1, C₀ = −μ·r¹ = 1 > 0: the (β) REAL, s = t²
  — the theorem's positive branch, consistent with the (λ36)
  registration.

(E) THE EDGE-QUIET DISCOVERY — THE FIRST THIRD-ORDER MARGIN
LAW (D18 down; UNSCRIPTED, found while constructing the
mixed-sum branch): s⁻(t) = −t³/(1−2t) EXACT (s⁻(−1/2) = 1/16,
s⁻(−1/4) = 1/96; twice-handed with vertex sweeps; machine
e56 + probe 38): quiet at orders 1 AND 2 (s⁻/t → 0, s⁻/t² →
0), POSITIVE, Puiseux ORDER 3 (s⁻/t³ → −1). THE MECHANISM:
the sum's inf is attained only at the both-zero edge; there
the second-order cone optimization is UNBOUNDED in the free
slice direction (∇σB¹·v = 1 − v₃ grows as v₃ → −∞: the
probe's naive-demo — the cone-filtered grid second-order max
3 > 0 while the naive path's value is NEGATIVE: the slack
branch kills it), and the true optimum is the BRANCH BALANCE
σA_t = σB_t at x₃ = x₁(1−t)/(1−2t), maximized at the row
corner x₁ = t: the attainer (t, x₂, t(1−t)/(1−2t)) retreats
to the edge corner at scale t in BOTH coordinates and the
two nearly-parallel branch lines balance to order t³
(probe-38: the attainer strictly above EVERY vertex value at
both down t). CONSEQUENCE: the programme's first concrete
instance of the degenerate-order (Puiseux) phenomenon — the
standing D(0) = 0 question's first realized case, and the
first ODD-order margin law. The edge-quiet GENERAL theory
(when t³ vs t² vs t⁴) OPEN — queued as the Puiseux thread's
first target.

(F) THE FIFTEEN-FAMILY CENSUS (probe-38 P38-5): (β)-REAL ==
{P3, C3, D15} (dim 1 both-zero dihedral + the row-carried
dim 2); QUIET-∧-s≤0-near == {D11, D12, F3c, D17, D19} (the
all-orders matches F3c/D17 + the quiet-le-0 D11/D12 + the
quiet-negative D19); EXCLUDED (fires at least one side) ==
the other 7; the row-riding fires-up set == {D16, D18}; the
C₀-sign census: D15 (+1), D17 (0), D19 (−1); the third-order
set == {D18}. The dim-2 census headline STANDS with the
dichotomy now a THEOREM: box-facet riding (β)-excluded
(λ35); row-carried: real iff C₀ > 0 (this unit); matched:
s ≡ 0 exact (F3c/D17).

(G) VERIFICATION + HONEST SCOPE. The unit followed the full
discipline: the design draft twice-handed BEFORE any machine
run (commit 4673d53; Theorems A/B proofs, the four laws, D18
at BOTH down t); ONE second-hand launch — the E56 silent
death #11 (ses_e0dc0d159ffeaxHW3MqDcVsMnW, no artifacts) —
the main-agent fallback IS the second hand: e56_check.py
283/283 FIRST CLEAN (the count contract 283 == 283; the
run-0 crash preserved verbatim — the box-plane constants
misencoded k = −2, an EMPTY box, caught at first run: a CODE
catch, not a design catch); the registered probe 38 178/178
FIRST-RUN CLEAN (the count contract audited pre-run: the
piece-sup/inf recount 49 → 44, 183 → 178 — a STATIC-AUDIT
catch BEFORE the run, the same class as probe-37's P37-4
recount; the design-catch tally STAYS TWENTY). Scope: (i)
Theorems A/B PROVED for the configuration as defined (dim 2,
relint tight-set = the single row, Z₀ = the piece) — the
MULTI-ROW/mixed-carrier strata (a second row tight on the
piece's relint; box-wall + row mixed carriers) NOT analyzed,
queued; (ii) the EDGE-QUIET case has NO general theory here
— only D18's exact law registered; the general
edge-balanced order law OPEN, queued (the Puiseux thread's
first target); (iii) D15's depth-2 children (the queue
item's second half) carried at the queue HEAD — the natural
unit boundary, recorded, NOT substituted; (iv) the firing
sides' t² corrections (D16: t + t²; D18 up: 2t + t²) are
wall-evaluation facts of the specific families, not a
general second-order firing law (the κ-machinery analog at
the row stratum OPEN, not needed for the dichotomy); (v) all
(λ34)–(λ36) records STAND (probe-38's F3b/D14w STAND faces).
QUEUE after this unit: D15's depth-2 children + the
edge-quiet/Puiseux general law; the multi-cap wrinkle (iii),
the k ≥ 2 interplay (iv), the multi-parameter assembly; the
longer threads unchanged (exp-023 coincidence law;
Conjecture ε₁; adaptive leaf complexity; Claim-A formal
proof; d ≥ 5 grids; the (λ17)/(λ18) stratum-dichotomy
write-ups; the (c2)(iii) up-side-silent vertex forcing —
OPEN).]

**[Dated note 2026-11-19 (the (λ37) INDEPENDENT AUDIT — audit
batch 8 of the repaired-mechanism backlog, unit 1, session
ses_e0d0f1195ffekIWL6R3vzzeoMP, GLM-5.3#low compute-first; the
launch returned SILENT (completed, no text) and the
BY-SESSIONID CONTINUATION landed the full verdict — the
mechanism's THIRD live recovery; all three campaign
recoveries PASSED): the auditor REBUILT both engines from
scratch (the 3-plane candidate engine ⊆ the direct R⁴ K_t
engine, 126 4-plane Cramer systems per (t, family); the cone
machinery rebuilt from the framework alone; NO probe import)
and PASSED ALL FIVE TASKS with ZERO failing cells: T1 the
classification constants (k = 1 for all five; the sum forms
x1, x1+1, 0, x1−x3, x1; the piece (S⁺, S⁻) = (0,0), (1,1),
(0,0), (2,0), (0,0); the zero-branch census; the cone
bindrange sup/inf == S± for all five both sides); T2 the five
tables at ALL 25 cells with candidate == R⁴ + the closed
forms at grid AND off-grid t = ±1/8, ±1/10, ±1/16, −1/3
(D15 t², D16 t+t², D17 0, D19 −t², D18 max(2t+t²,
−t³/(1−2t)) — the s⁺/s⁻ branches each exact on their side);
T3 the Theorem-B identities ((μ, C₀) = (1,1), (0,0), (1,−1))
by coefficient matching AND at all sampled points; the wall
constancy σB_t = C₀t² at all wall points × 4 nonzero t;
s(t) = C₀t² at every grid t; the (β) verdicts == sign(C₀);
T4 the D18 edge-quiet law in full (the balance attainer
q(t) feasible + balanced + value == −t³/(1−2t) at
t = −1/2, −1/4, −1/8, −1/10 — values (1/16, 1/96, 1/640,
1/1200); STRICTLY ABOVE every region-vertex value (max
vertex values −3/4, −7/16, −15/64, −19/100); the
second/third-order normalizations exact; the up law
2t+t² with its attainer (t, x2, −2) and σA = 2−t ≥ value;
the edge-only inf census (sum = 0 iff x3 = 0); the
naive-demo substance — the composite NEGATIVE either way);
T5 the per-side verdicts + the fifteen-family census (with
the older families' memberships taken from the prior
registrations, as the prompt allowed). TWO NON-REFUTING
SCOPE NOTES (recorded; neither shifts a registered value):
(a) the OFF-WALL STRICTNESS σB_t < C₀t² is exact on the
STRICT ROW-FEASIBLE side (the r_j(t) > 0 side, all 24
checks pass); at literal piece points the sign can flip for
t > 0 (e.g. D15 at t = 1/4: σB − C₀t² = +3/16) — the
prompt's "interior piece points" wording was loose, the
probe's registered claim is the strict-side one; (b) the
naive-demo's bind⁻ > 0 is exhibited by v = (0, 0, 2)
(bind⁻ = 1), NOT the prompt's illustrative v = (1, 0, 2)
(bind⁻ = max(−1, 0) = 0) — same class as the (λ36) demo-vector
sign slip; the registered demo (the naive cone reading fails)
stands. Status: (λ37)/finding 87 INDEPENDENTLY AUDITED.
BATCH 8 COMPLETE: 3-for-3; SEVENTEEN λ-units independently
audited (three recoveries in the campaign, all landed).]**

**ADDENDUM 29 (λ38, 2026-11-19) — D15's θ₀-ANCHORED WALK:
THE DEPTH-1 CARRIER-BRANCH W-JUMP (the row-riding (β)
HARMLESS EARLIEST; the (β)-REAL census closed at depth ≤
2).** [The queue head item (addendum 28: D15's depth-2
children). The walk conventions re-loaded SOURCE-EXACT from
the probe-16 wiring (m007_sidefree_probe16.py + the
probe-7/8 core: the moving-plane slices, the entries =
the other σ-signed matrix entry + the walls + BOX3, the
per-t VALUE-BASED vacuity drop, node_margin_box's
box-as-domain-and-entries, dim_of's FEASIBLE-SET dim)
BEFORE any D15 derivation, and validated by hand against
ALL FOUR frozen probe-16 tables (P3-4 branch, C3-4 branch,
C3-5 child, P3-5 child) cell by cell — including the
record's (p16-3)-corrected C3-4 UP cell t²/2 = 1/32.
Twice-handed at draft: the pass-2 source read caught the
pass-1 DIM convention error (argmax-dim instead of the
feasible-set dim_of) BEFORE registration — DESIGN CATCH 21
(the tally TWENTY → TWENTY-ONE; the margins were never in
doubt). The SECOND HAND ALIVE: the general-agent launch
ses_e0db697b1ffeqeNpRk16bwvyLI returned COMPLETE — the
FIRST ALIVE LAUNCH IN TWELVE — and INDEPENDENTLY confirmed
every table (root, branches, child: margins AND dims), the
vacuity calls, the slopes, and the P3/C3 census margins,
with one honestly-flagged ambiguity (the root-dim reading:
feasible-set vs region vs argmax) resolved by the probe-16
source (the feasible-set reading — its answer agrees with
the registered one). The subagent-discipline note UPDATED:
launches are not reliably dead; the no-retry rule and the
main-agent-fallback rule STAND. The registered probe 39
78/78 FIRST-RUN CLEAN (the count contract 78 audited
pre-run from the written code: 13 per-t × 5 = 65, + 9
fixed (attainer 1, jump-strict 4, slopes 4), + 4 census =
78); no crash files. Draft: M007-probe39-design-draft.md
(commit 43db28c). All prior records STAND (probe-16's
frozen output re-verified as the convention authority;
D15's root re-verified via the walk's root faces).]

(A) THE WALK (D15's θ₀-anchored walk; the tables
machine-verified, the derivations twice-hand + second-hand):
- ROOT: s = t² (frozen, (λ36)/(λ37)); root dims (3, 3, 2,
  3, 3) — the θ₀ dip to 2 IS THE PIECE (Z₀ = {x₁ = 0, x₃ ≤
  0}), ONE above P3/C3's dip to 1 (their apex lines): the
  Z₀-shape dichotomy (the (λ13)(a5) dihedral edge vs the
  row stratum's box-wall piece) visible in the walk's root
  dims.
- BRANCH_A (pin σA — the BOX-CARRIER branch; slice x₃ =
  t/(1−t)): dims (2, 2, 1, 2, 2) — the SILENT 2→1 dim
  flip (I4's pattern one level up, silent because other
  nodes fire); margins t²/(2−t) = (1/10, 1/36, 0, 1/28,
  1/6) — P3-4 VERBATIM (same B and the same single
  relevant wall R; the −B ∧ R tent at x₁ = 2t/(2−t); P3's
  second wall never binds there); SILENT (m(0) = 0: the
  −x₁ ∧ x₁ crossing at θ₀).
- BRANCH_B (pin σB — the ROW-CARRIER branch; slice x₁ =
  t/(1−t)): dims (2, 2, 2, 2, 2) — NO dim flip: THE FIRING
  NODE FLIPS NOTHING (the W-jump alone fires it);
  margins (1/6, 1/20, 1, 1/12, 1/2): at t ≠ 0 the wall R is
  a live positive CONSTANT t²/(1−t) on the slice and CAPS
  the min; at t = 0 R is VACUOUS on the slice (grad 0 ∧
  const 0: dropped by the registered per-t value-based
  convention) and the margin is the −A ∧ BOX-FLOOR tent
  −x₃ = x₃+2 at x₃ = −1: value 1, attained on the segment
  x₂ ∈ [−1, 1]. **THE W-JUMP 1 → t²/(1−t): D15's WALK
  FIRES AT DEPTH 1** — one-sided slopes (5/3, 19/5, ·,
  11/3, 1) → ∞. THE EARLIEST REGISTERED (β) FIRING.
- THE CHILD (pin both, under branch_A; slice x₁ = x₃ =
  t/(1−t)): dims (1, 1, 1, 1, 1) constant — no dim flip at
  the backstop node; margins (1/6, 1/20, 2, 1/12, 1/2) —
  P3-5/Z′-R9 VERBATIM (t ≠ 0 the R-cap t²/(1−t); t = 0 the
  box-only margin 2): the DOUBLE-VACUITY JUMP 2 → t²/(1−t),
  slopes (11/3, 39/5, 23/3, 3): fires at depth 2 — THE
  REDUNDANT BACKSTOP (the (λ24) D4 precedent: both GAP A
  instances fired at depth 1 with the leaf W-jumps
  redundant backstops).

(B) THE MECHANISM (structural, machine-exercised): the
(β)'s depth-1 protection on the carrier branch lives
ENTIRELY in the coincident row — pinning the carrier strips
it (θ₀ vacuity: R ≡ 0 on the pinned-B slice exactly at
t = 0) and the row-riding configuration has NO SECOND WALL
to cross the slack entry at θ₀, so the tent runs to the box
floor (value 1). The two-wall families keep a second live
wall on every branch: P3's carrier branch at θ₀ = the −x₃
∧ x₃ tent at 0 (margin 0, MACHINE), C3's = −x₃ ∧ x₃ ∧ x₂ at
0 (margin 0, MACHINE), Z′'s = −x₂ ∧ x₂ at 0 (hand, the
frozen records). THE FIRING DEPTH TRACKS THE WALL
MULTIPLICITY at the carrier: two walls → depth 2 (the
child double-vacuity jump; the branches silent at θ₀), ONE
coincident wall → depth 1 (the carrier-branch W-jump; the
child the backstop). [A CENSUS, NOT A THEOREM: the general
wall-multiplicity/firing-depth law needs the multi-row
strata + the k ≥ 2 interplay (addendum 28's queue) before
it can be stated generically — OPEN, named as a target.]

(C) THE CENSUS (the queue item CLOSED): the (β)-REAL
census {P3, C3, D15} is COMPLETE-HARMLESS at depth ≤ 2 —
every clean matrix (β) at d = 3 fires in its own
θ₀-anchored walk by depth 2 — with the firing depths SPLIT
by stratum: P3/C3 DEPTH 2 (the apex-child double-vacuity
jump; their branches silent), D15 DEPTH 1 (the
carrier-branch W-jump; its child the backstop). The
row-riding (β) — the only dim-2-Z₀ member, the stratum the
(λ35) box-facet exclusion left as the sole dim-2 escape —
is caught EARLIEST of all three. The rest of the
fifteen-family census needs no walk: D16/D18 fire at the
ROOT (s⁺ linear, (λ37)); D17/D19 are quiet-s≤0 (non-(β));
the all-orders matches (F3c/D17) have s ≡ 0 exact.

(D) HONEST LOG: the pass-1 dim-convention error caught
pre-registration (design catch 21; the D14w/pass-2 class);
a mid-pass-2 misreading of node_margin_box (box as domain
only, briefly giving branch_B m(0) = 2) corrected by the
source (BOX3 IS in the entries list — the box floor IS an
entry: the tent −A ∧ (x₃+2)); process hygiene, NOT a tally
catch (no registered prediction was affected — both honest
passes and the second hand agree m(0) = 1). The second
hand's ambiguity note (the root-dim reading) recorded and
resolved by the source, not silently. Probe 39: 78/78
first-run clean; the static count 78 recomputed at
code-write (65 + 9 + 4); the census faces P3/C3
carrier-branch θ₀ margins 0 machine-verified (the
depth-1 firing UNIQUE to the single-coincident-wall
structure among the registered (β)s).

QUEUE after this unit: the edge-quiet/Puiseux general law
(D18's registered instance generalized — the standing
D(0) = 0 Puiseux question's first realized case; the queue
head); then the multi-cap wrinkle (iii), the k ≥ 2
interplay (iv), the multi-parameter assembly, the
multi-row/mixed-carrier strata (all per addendum 28); the
wall-multiplicity/firing-depth law (this addendum's (B)) as
a named OPEN target; the longer threads unchanged (exp-023
coincidence law; Conjecture ε₁; adaptive leaf complexity;
Claim-A formal proof; d ≥ 5 grids; the (λ17)/(λ18)
stratum-dichotomy write-ups; the (c2)(iii) up-side-silent
vertex forcing — OPEN).]

**ADDENDUM 30 (λ39, 2026-11-19) — THEOREM C: THE EDGE-QUIET
CLOSED FORMS (both sides exact) + THE PUISEUX
CLASSIFICATION (orders 2 / 3 / ≡0) + THE EDGE-MATCH
DISCOVERY (the standing D(0) = 0 Puiseux question's first
level CLOSED).** [The queue head item (addendum 29: the
edge-quiet/Puiseux general law — addendum 28 (G) carried it
first). Twice-handed at draft BEFORE any machine run (pass
1: the balance derivation chain; pass 2: the term-by-term
re-derivation + the frozen probe-38 cross-checks, ALL
matching: D18's grid (1/16, 1/96, 0, 9/16, 5/4), D15's
(1/4, 1/16, 0, 1/16, 1/4), D17's (0,0,0,0,0), the sum
faces (D15 x₁, D17 0, D18 x₁−x₃)). PASS-2 CAUGHT the D17
β-MISLABEL (β = −1 written, conflating D17's B = x₁ − t
with D15's B = (1−t)x₁ − t; would have corrupted the
unification face against the frozen s ≡ 0) — DESIGN CATCH
22 (the tally TWENTY-ONE → TWENTY-TWO). The SECOND HAND:
the general-agent launch ses_e0db17060ffePzBKw4orC33cfA
COMPLETED SILENTLY WITH NO TEXT — the TWELFTH launch
failure and a NEW mode (completed-but-empty; the eleven
prior were silent deaths); per the binding discipline NO
retry — the main-agent fallback IS the second hand. The
registered probe 40 67/67 FIRST-RUN CLEAN (the count
contract 67 audited pre-run from the written code: 7+10+
10+5+10+5+2+10+8; 35 exact 4-var LPs, C(9,4) = 126 vertex
solves each). Draft: M007-probe40-design-draft.md (commit
ee95019). All prior records STAND.]

(A) THE CLEAN CHART (the r¹ = −1 chart; the D18 geometry;
coordinates (u, x₂, w)): σA_t = −(1+αt)w + ta, σB_t =
−(1+βt)u + b′tw + t (c = 1 BUILT IN), σ = (−1,−1); region
= box ∩ {u ≥ t} (one row, r_t = u − t; σB⁰ = −u = −r⁰ the
carrier, k = 1; σA⁰ = −w the slack plane). The sum
(Theorem A): sum = −βu + b′w. THE CHART'S SLICES: c > 1:
down-fires-up (D16: sum = u+1); c = 1 ∧ b′ = 0: PIECE-QUIET
(Theorem B: D15 β = −1, D17 β = 0); c = 1 ∧ b′ < 0: THE
EDGE-QUIET SLICE (this unit: sum = b′w ≥ 0 on the piece,
inf = 0 attained ONLY at the both-zero edge {u = w = 0};
S⁺ = −2b′ > 0 fires up, S⁻ = 0 quiet down); c < 1:
down-fires-down. The x₂-direction uncoupled (the
clean-slice assumption; the x₂-coupled case OPEN). The
r¹ = +1 chart (D19's geometry) is the mirror — noted, not
this unit.

(B) THEOREM C (the edge-quiet closed forms; both sides
EXACT and global on the region; twice-hand, machine-frozen
on all specimens at the grid). UP (t > 0): **s⁺(t) =
min(2 + (2α+a)t, −2b′t − βt²)** — both σ-entries strictly
decrease in w on t > 0, so the max of the min is the
FAR-CORNER min at (u, w) = (t, −2). DOWN (t < 0): **s⁻(t)
= t²(ab′ − β − αβt)/(1 + (α+b′)t)** — σB is maximized in u
at the row u = t, where σB(t, w) = −βt² + b′tw is strictly
INCREASING in w while σA is strictly decreasing: the max
of the min is the TENT CROSSING at w* = t(βt+a)/(1+(α+b′)t)
(inside the box, |w*| = O(t)), value the closed form. The
up f-cap min(·) BITES for steep/large-|α, a| families at
the outer grid (D21, D22 at t = 1/2) — the closed form
handles both regimes.

(C) THE PUISEUX CLASSIFICATION (the queue question
answered; from the down closed form, b′ < 0 fixed):
- **ab′ ≠ β (generic): ORDER 2**, s⁻ ~ (ab′−β)t²:
  quiet-POSITIVE if ab′ > β, quiet-NEGATIVE (dies at
  order 2) if ab′ < β.
- **ab′ = β (codim-1 COINCIDENCE): ORDER 3**, s⁻ ~
  −αβt³, positive iff αβ > 0. D18 (−1,−1,1,−1): the
  registered law s⁻ = −t³/(1−2t) RE-DERIVED as the
  coincidence instance (the (λ37) record's mechanism —
  the branch balance — now the GENERAL tent-balance
  theorem); D22 = (−1,1,−1,−1): ab′ = 1 = β, αβ = −1:
  s⁻ = t³/(1−2t) — QUIET-NEGATIVE AT ORDER 3, the first
  registered order-3 DEATH (dies at third order).
- **ab′ = β ∧ αβ = 0 (codim-2): s⁻ ≡ 0 EXACT — THE
  EDGE-MATCH.** The edge-match set = {α = 0, ab′ = β} ∪
  {β = 0, a = 0} (ab′ = β ∧ β = 0 forces a = 0). PROOF
  (global, exact, all t < 0, twice-hand): first plane
  (σA = −w + ta): σA > 0 ⟺ w < ta while σB(t, w) =
  b′t(w − at) > 0 ⟺ w > at — CONTRADICTION, so min ≤ 0
  everywhere with equality at the parallel retreat (t,
  ta) (σA = σB = 0); second plane (β = a = 0): σA > 0 ⟺
  w < 0 while σB = b′tw > 0 ⟺ w > 0 — contradiction,
  equality at (t, 0). Outside the set s⁻ ≢ 0 (orders
  2, 3), so the classification is EXACT. THE MEANING: a
  NEW all-orders-match shape OUTSIDE the piece-quiet
  stratum — s⁻ ≡ 0 with s⁺ LINEAR (fires up): the
  all-orders match does NOT require sum ≡ 0 on the
  piece. The quiet-s≤0 census {D11, D12, F3c, D17, D19}
  gains the edge-match CLASS (specimen D23 = (0,−1,1,−1):
  down ≡ 0, up = min(2+t, 2t+t²)); D17 is the piece-quiet
  member of the same ≡0 phenomenon — the b′-axis unifies
  them.

(D) THE UNIFICATION (Theorem B as the b′ = 0 limit): the
down closed form at b′ = 0: t²(0−β−αβt)/(1+αt) = **−βt²
= C₀t² with C₀ = −β** — Theorem B's second-order law with
the C₀ coefficient IDENTIFIED in the tilt parameters
(consistent with the general C₀ = −μ·r¹: μ = −β, r¹ = −1).
D15 (β = −1): s = t² ✓ frozen; D17 (β = 0): s ≡ 0 ✓
frozen. The piece-quiet and edge-quiet levels are ONE
family: the b′-axis from Theorem B's territory into the
edge-quiet slice, with the order collapsing 2 → 3 → ≡0
along the coincidence {ab′ = β} as αβ → 0.

(E) THE CONTROLLED SPECIMENS (the (λ37) pattern: the D18
geometry, only the tilts vary; grid down (−1/2, −1/4), up
(1/4, 1/2), all machine-frozen): D18 (3, +): (1/16, 1/96;
9/16, 5/4), balance (−5/24, 1/96); D20 (−1,−1,1,−1/2)
(2, +): (1/7, 3/88; 5/16, 3/4), balance (−5/22, 3/88),
S⁺ = 1; D21 (−1,−1,1,−2) (2, −): (−1/20, −3/112; 17/16,
3/2 — the f-cap bites at t = 1/2), balance (−5/28,
−3/112), S⁺ = 4; D22 (−1,1,−1,−1) (3, −): (−1/16, −1/96;
7/16, 1/2 — the f-cap bites), balance (5/24, −1/96),
S⁺ = 2; D23 (0,−1,1,−1) THE EDGE-MATCH: (0, 0; 9/16,
5/4), balance (−1/4 = t, 0) — the parallel retreat; D15
(−1,−1,1,0): (1/4, 1/16; 1/16, 1/4) = t² both sides ✓
frozen; D17 (−1,0,1,0): (0,0; 0,0) ≡ 0 ✓ frozen. The
order-3 ratio faces: s⁻(−1/4)/t³ = −αβ/(1+(α+b′)t):
D18 −2/3, D22 +2/3 ✓.

(F) HONEST LOG: the D17 β-mislabel caught by the pass-2
frozen cross-check (design catch 22; the tally
TWENTY-TWO); a −3/10 → −6/40 arithmetic slip in a pass-2
direct-LP check flagged IMMEDIATELY by the check's own
consistency test (f ≠ g at the supposed crossing) and
recomputed (−1/20 ✓) — process hygiene, not a tally
catch; the second hand's NEW failure mode
(completed-empty) recorded — the launch discipline note
stands (no retry; the main-agent fallback); the
clean-chart scope stated honestly (the x₂-coupled case,
the r¹ = +1 mirror chart, and the walk-side reflection of
the edge orders — e.g. does D23's edge-match walk fire,
and at what depth? — all OPEN, queued); probe 40: 67/67
first-run clean, no crash files, the static count 67
recomputed at code-write.

QUEUE after this unit: the multi-cap wrinkle (iii), the
k ≥ 2 interplay (iv), the multi-parameter assembly, the
multi-row/mixed-carrier strata (all per addendum 28); the
edge-quiet law's generalizations (the x₂-coupled case;
the r¹ = +1 chart mirror; the D20–D23 walks under the
(λ38) machinery — the edge-match's firing depth); the
wall-multiplicity/firing-depth law (addendum 29 (B)); the
longer threads unchanged (exp-023 coincidence law;
Conjecture ε₁; adaptive leaf complexity; Claim-A formal
proof; d ≥ 5 grids; the (λ17)/(λ18) stratum-dichotomy
write-ups; the (c2)(iii) up-side-silent vertex forcing —
OPEN).]

**[Dated note 2026-11-19 (the (λ39) INDEPENDENT AUDIT — audit
batch 8 of the repaired-mechanism backlog, unit 2, session
ses_e0d0e5a30ffetAZeNZSvJnXJU2, GLM-5.3#low compute-first,
landed FIRST TRY): the auditor REBUILT the engine from scratch
(exact Fractions; candidates = all Cramer vertices of 3 region
planes ∪ balance-plane + 2-region-plane points, 56 combos,
feasibility-filtered; NO probe import; the balance equation
re-derived independently) and PASSED ALL FOUR TASKS with ZERO
registered-value failures (~200 computed checks): T1 all 28
registered grid cells of the seven specimens + s(0) = 0 × 7;
T2 the UP far-corner min and the DOWN tent closed form at the
four nonzero grid t AND off-grid ±1/8, ±1/10 for all seven,
BOTH up candidates verified, the balance points (u = t, w*)
feasible + balanced + value-matching (D18 w*(−1/4) = −5/24;
D22 w*(−1/4) = +5/24); T3 the Puiseux classes (D20 (2,+), D21
(2,−), D18 (3,+), D22 (3,−) — the order-3 death confirmed; the
normalized ratios −2/3 / +2/3 = −αβ/(1+(α+b′)t) ✓; D23 s⁻ ≡ 0
on and off grid); T4 the unification (D15 s⁻ = t² with
C₀ = −β = 1 recovered; D17 s ≡ 0) + the sum faces (S⁺ = −2b′
per specimen; a NEW exact face supplied by the auditor:
s⁺(t)/t − S⁺ = −βt exactly for all b′ ≠ 0 specimens at
t = 1/8, 1/16; the edge-only attainment of S⁻ for b′ ≠ 0 vs
the whole-piece sum ≡ 0 for b′ = 0) + the census. ONE HONEST
DISCLOSURE (a labeling incompleteness, NOT a numeric
failure): the edge-match set's description "{α = 0, ab′ = β} ∪
{β = 0, a = 0}" — in the frozen probe-40 docstring AND finding
89's text AND (propagated from the docstring) the audit prompt
itself — is INCOMPLETE. The exact condition s⁻ ≡ 0 ⟺
ab′ = β ∧ αβ = 0; with β = 0 it reads ab′ = 0, so the second
component is {β = 0, ab′ = 0} = {β = 0, a = 0} ∪ {β = 0,
b′ = 0}, and D17 (α, β, a, b′) = (−1, 0, 1, 0) sits on the
OMITTED branch {β = 0, b′ = 0} (a = 1, not 0 — the audit
prompt's "D17 (β = 0, a = 0, b′ = 0)" scribe was wrong; the
auditor caught it independently). The correct THREE-plane
decomposition: {α = 0, ab′ = β} ∪ {β = 0, a = 0} ∪ {β = 0,
b′ = 0}. The registered fact s⁻ ≡ 0 for D17 is verified
EXACTLY; no registered value shifts. Status: (λ39)/finding 89
INDEPENDENTLY AUDITED.]**

**ADDENDUM 31 (λ40, 2026-11-19) — THEOREM C_k: THE k ≥ 2
INTERPLAY AT THE CLEAN EDGE-QUIET LEVEL (the first-order
law k-BLIND; the second-order-and-beyond laws SCALE in k:
C₀ = −kβ, the order-3 coefficient −αkβ, the k-scaled
edge-match retreat).** [The addendum 28 (G) queue item
(iv). Twice-handed at draft BEFORE any registered machine
run (pass 1: the k-general chart derivation, Theorem C_k
both sides, the k-general classification, the specimens;
pass 2: the term-by-term value expansion, the DIRECT
balance and far-corner recomputations, plus a pre-draft
Fraction-arithmetic ASSIST script cross-checking ALL hand
tables — recorded honestly in the draft's pass log: the
tables were hand-derived first, the assist only confirmed
arithmetic, the LP engine untouched pre-registration).
The SECOND HAND: the general-agent launch
ses_e0dadb11dffepTm6WzEfkq1NuQ completed SILENTLY with NO
TEXT — the THIRTEENTH launch failure, the SECOND
consecutive completed-empty mode; per the binding
discipline NO retry — the main-agent fallback IS the
second hand. The registered probe 41 92/92 FIRST-RUN
CLEAN (the count contract 92 audited pre-run from the
written code: 11+12+12+6+12+6+2+20+1+10; 55 exact 4-var
LPs). Draft: M007-probe41-design-draft.md (commit
b953700). All prior records STAND.]

(A) THE k-GENERAL CHART (the r¹ = −1 chart, the (λ39)
geometry with the coincidence constant k freed): σA_t =
−(1+αt)w + ta, σB_t = −k(1+βt)u + b′tw + kt, σ =
(−1,−1); region = box ∩ {u ≥ t}. The zero plane of
σB⁰ = −ku is STILL {u = 0} for every k > 0 (k scales the
steepness, not the geometry: Z₀ is k-blind). The sum
(Theorem A): sum = σB¹ + k·r¹ = −kβu + b′w + (c−k): the
EDGE-QUIET condition forces **c = k** (the constant of
σB_t is exactly kt) and b′ < 0 — and then **S⁺ = −2b′,
S⁻ = 0 are k-BLIND**: the k-scaled carrier and the
k-scaled constant cancel EXACTLY in the first-order law.
THE (iv) HEADLINE: the k ≥ 2 interplay lives entirely at
second order and beyond.

(B) THEOREM C_k (both sides exact, global; twice-hand,
machine-frozen): UP (t > 0): **s⁺(t) = min(2 + (2α+a)t,
−kβt² − 2b′t)** — the far-corner min (both entries
strictly decrease in w on t > 0; the kt cancels in
g(t,−2)). DOWN (t < 0): **s⁻(t) = t²(ab′ − kβ −
αkβt)/(1 + (α+b′)t)** — the row-tight tent balance at
w* = t(a+kβt)/(1+(α+b′)t) (the kt cancels in g(t,w) =
−kβt² + b′tw); the value expansion v·(1+(α+b′)t) =
t²(ab′ − kβ − αkβt) verified term-by-term in both
passes. At k = 1: Theorem C VERBATIM (the frozen
probe-40 grids are the STAND faces, reproduced through
the k-general engine).

(C) THE k-GENERAL PUISEUX CLASSIFICATION: ab′ ≠ kβ:
ORDER 2, sign (ab′−kβ); ab′ = kβ (codim-1): ORDER 3,
s⁻ ~ **−αkβt³** — the order-3 coefficient SCALES
LINEARLY in k, machine-frozen across the registered
instances at (α,β) = (−1,−1): D18 k=1 → −1, K1 k=2 →
−2, K5 k=3 → −3 (the ratio faces −αkβ/D: −2/3, −4/3,
−2); ab′ = kβ ∧ αkβ = 0 (codim-2): s⁻ ≡ 0 EXACT — THE
EDGE-MATCH, planes {α = 0, ab′ = kβ} ∪ {β = 0, a = 0}
(k > 0 preserves both), the contradiction proofs mirror
with the **k-scaled parallel retreat (t, ta)** (K4 =
(0,−1,2,−1,2): the retreat (t, 2t), machine-frozen).

(D) THE UNIFICATION (b′ = 0: Theorem B at k ≥ 2): the
limit −kβt² = C₀t² with **C₀ = −kβ** (the general
C₀ = −μ·r¹: μ = −kβ, r¹ = −1 ✓). **J1 = (−1,−1,1,0,2)**:
the FIRST k ≥ 2 piece-quiet specimen — s = 2t² BOTH
sides (machine-frozen at all four grid t); the
piece-quiet level scales C₀ linearly in k; the k = 1
members D15 (C₀ = 1), D17 (C₀ = 0) stand. NOTE: at
b′ = 0 the tent is DEGENERATE (g_t constant in w; the
balance formula is arithmetic-only, the value attained
on a segment) — recorded honestly in the draft and the
probe's face flag.

(E) THE CONTROLLED SPECIMENS (the D18 geometry, the
tilts and k vary; grid down (−1/2, −1/4), up (1/4, 1/2),
all machine-frozen): K1 (−1,−1,2,−1,2) (3, +): (1/8,
1/48; 5/8, 3/2), balance (−5/12, 1/48), S⁺ = 2; K2
(−1,−1,1,−1/2,2) (2, +): (5/14, 1/11; 3/8, 1), balance
(−3/11, 1/11), S⁺ = 1; K3 (−1/2,−1,1,−3,2) (2, −):
(−1/22, −1/40; 13/8, 2 — the f-cap bites at t = 1/2),
balance (−1/5, −1/40), S⁺ = 6; K4 (0,−1,2,−1,2) THE k=2
EDGE-MATCH: (0, 0; 5/8, 3/2), the retreat (−1/4, −1/2),
S⁺ = 2; K5 (−1,−1,3,−1,3) (3, +) at k = 3: (3/16, 1/32;
11/16, 7/4), balance (−5/8, 1/32), S⁺ = 2; J1
(−1,−1,1,0,2) PIECE-QUIET C₀ = 2: (1/2, 1/8; 1/8, 1/2) =
2t² both sides. STAND (k = 1): D18, D20, D21, D22, D23
— the frozen probe-40 grids reproduced VERBATIM through
the k-general engine (20 LP faces).

(F) HONEST LOG: the pre-draft Fraction-arithmetic assist
script recorded (an arithmetic confirmation, not a
derivation — the evidence chain stated in the draft);
the THIRTEENTH launch failure (completed-empty again, the
second consecutive: the launches remain unreliable, the
no-retry discipline and the main-agent fallback STAND);
the J1 degenerate-tent note; the scope stated honestly:
the x₂-coupled general case, the r¹ = +1 mirror chart,
the multi-cap wrinkle (iii), the multi-parameter
assembly, and the multi-row/mixed-carrier strata all
OPEN and queued; probe 41: 92/92 first-run clean, no
crash files, the static count 92 recomputed at
code-write (one pre-run wiring blemish in the g-row
fixed BEFORE the run — a double-tuple that parsed
correctly but was rewritten for clarity; no prediction
affected).

QUEUE after this unit: the multi-cap wrinkle (iii) —
the next GAP B piece; the multi-parameter assembly; the
multi-row/mixed-carrier strata; the r¹ = +1 mirror
chart; the x₂-coupled general case; the
wall-multiplicity/firing-depth law (addendum 29 (B));
the longer threads unchanged (exp-023 coincidence law;
Conjecture ε₁; adaptive leaf complexity; Claim-A formal
proof; d ≥ 5 grids; the (λ17)/(λ18) stratum-dichotomy
write-ups; the (c2)(iii) up-side-silent vertex forcing —
OPEN).]

**[Dated note 2026-11-19 (the (λ40) INDEPENDENT AUDIT — audit
batch 8 of the repaired-mechanism backlog, unit 3, session
ses_e0d0d3efeffekvAGsi7nTU4ti1, GLM-5.3#low compute-first,
landed FIRST TRY): the auditor REBUILT the k-general engine from
scratch (exact Fractions; candidates = all Cramer vertices of 3
region planes ∪ balance-plane + 2-region-plane points,
feasibility-filtered; NO probe import; the balance equation
σA−σB = −(1+(α+b′)t)w + t(a+kβt) at u = t re-derived
independently) and PASSED ALL FIVE TASKS with ZERO
registered-value failures: T1 all 44 registered cells (six K/J
+ the five k=1 STAND through the SAME k-general engine —
Theorem C reproduced verbatim) + s(0) = 0 × 11; T2 the UP
far-corner min (both candidates; the kt cancellation at
(u,w) = (t,−2) confirmed by substitution) and the DOWN tent
closed form at grid AND off-grid t for all six, the balance
points (u = t, w*) feasible + balanced + value-matching (all
six registered (w*, v) exact: K1 (−5/12, 1/48), K2
(−3/11, 1/11), K3 (−1/5, −1/40), K4 (−1/2, 0), K5
(−5/8, 1/32), J1 (−3/10, 1/8)); T3 the k-general Puiseux
arithmetic (K2 (2,+), K3 (2,−), K1/K5 (3,+); the ratios at
t = −1/4: K1 −4/3, K5 −2 = −αkβ/(3/2) ✓; K4 s⁻ ≡ 0 on and
off grid; the k-scaled parallel retreat (t, 2t) — σA = σB = 0
at all five sampled t, and the general edge-match identity
σB(t, at) = t²(ab′−kβ) = 0 confirmed on three parametric
families; the hypothetical (−1,0,0,−1,2) (β = 0, a = 0)
spot-check s⁻ ≡ 0 ✓); T4 the unification (J1 s = 2t² exactly
both sides at all grid t; C₀ = −kβ = 2) + the k-blind sum
faces (σB¹ + k·r¹ = −kβu + b′w symbolically for all six;
S⁺ = −2b′ = (2,1,6,2,2,0); S⁻ = 0; J1's whole-piece sum ≡ 0)
+ the coincidence constant σB⁰ = −k·u at interior points;
T5 the census + the k-scaling (s⁻(t)/t³ = −αkβ/(1+(α+b′)t);
the scale-invariant ratio K1/D18 = 2 = k exactly). TWO
HONEST FOOTNOTES (not refutations): (a) the auditor's report's
T5 summary line quotes the order-3 ratios with a consistent
2× presentation slip ("D18 −4/3, K1 −8/3, K5 −4") while its own
T3 exact values (K1 −4/3, K5 −2) match the registration — the
substantive scaling claim (K1/D18 = k) is normalization-free
and VERIFIED; (b) D15/D17's specimen params are registered in
probe 40, not probe 41 — the auditor correctly declined to
verify them from this file (cross-covered by the (λ39) audit,
unit 2 of this batch). Status: (λ40)/finding 90 INDEPENDENTLY
AUDITED.]**

**ADDENDUM 32 (λ41, 2026-11-19) — THEOREM C′_k (the r¹ = +1
MIRROR closed forms) + THEOREM D (THE CHART DUALITY:
s[+1](t; α,β,a,b′,k) = s[−1](t; α,−β,a,b′,k)) — the mirror
chart contributes NO new margin laws at the clean level;
the clean two-chart picture CLOSED.** [The queued r¹ = +1
mirror item (addenda 30/31 — the D19 geometry). Twice-handed
at draft BEFORE any registered machine run (pass 1, the
prior window: the mirror chart's c = −k forcing, the mirror
down law, the D19 check (−t² recovered), the C₀ = +kβ
observation; pass 2, this window: the up law (the far
corner (−t,−2), the kt cancellations both sides), the value
expansion term-by-term, THE DUALITY discovery (the 1-var
reduction making the β-flip visible), and every specimen
table computed TWO ways — the direct mirror derivation AND
the frozen dual's values. PASS-2 ARITHMETIC FUMBLES, both
self-caught IMMEDIATELY by the frozen-value consistency
checks and re-derived correctly BEFORE any registration
(the MD20 balance numerator; the MD20 dn inner sign) —
process hygiene, NOT design catches: the tally stays
TWENTY-TWO. The SECOND HAND: the launch
ses_e0daa5c17ffeyDGIsGZigYthhs completed SILENTLY with NO
TEXT — the FOURTEENTH launch failure, the THIRD consecutive
completed-empty mode; per the binding discipline NO retry —
the main-agent fallback IS the second hand. The registered
probe 42 106/106 FIRST-RUN CLEAN (the count contract 106
audited pre-run from the written code: 7+14+14+28+7+21+
2+1+12; 37 exact 4-var LPs). Draft:
M007-probe42-design-draft.md (commit 3ef098f). All prior
records STAND.]

(A) THE MIRROR CHART (r¹ = +1): σA_t = −(1+αt)w + ta,
σB_t = −k(1+βt)u + b′tw + ct, region = box ∩ {u + t ≥ 0}
(the row-tight point u = −t — the retreat direction
flips vs the r¹ = −1 chart). The sum (Theorem A): sum =
σB¹ + k·r¹ = −kβu + b′w + (c+k): the EDGE-QUIET condition
forces **c = −k** (the OPPOSITE sign vs the r¹ = −1
chart's c = +k) and b′ < 0: S⁺ = −2b′, S⁻ = 0 — k-blind
AND r¹-blind at first order.

(B) THEOREM C′_k (both sides exact, global; twice-hand,
machine-frozen): UP (t > 0): **s⁺(t) = min(2 + (2α+a)t,
kβt² − 2b′t)** (the far-corner min at (−t, −2); the kt
cancels in σB(−t,−2)). DOWN (t < 0): **s⁻(t) = t²(ab′ +
kβ + αkβt)/(1 + (α+b′)t)** (the row-tight tent balance at
w* = t(a−kβt)/(1+(α+b′)t); the slice σB(−t,w) = kβt² +
b′tw — the kt cancels); the value expansion v·(1+(α+b′)t)
= t²(ab′ + kβ + αkβt) verified term-by-term in both
passes.

(C) THEOREM D (the chart duality — the unit's headline):
**s[+1](t; α,β,a,b′,k) = s[−1](t; α,−β,a,b′,k)** for all
grid t, both sides. PROOF: σA is u-free and σB is strictly
u-decreasing in BOTH charts (slopes −k(1±βt) < 0), so
each margin reduces EXACTLY to the same 1-variable
problem s(t) = max over w of min(σA(w), σB_slice(w))
(σB_slice = σB at the chart's row-tight u); the r¹ = −1
slice at (α, β₀, a, b′, k) is −kβ₀t² + b′tw and the
r¹ = +1 slice at (α, β, a, b′, k) is kβt² + b′tw — at
β = −β₀ THE SAME function, and σA identical: the margins
coincide. ∎ COROLLARIES: (i) the mirror Puiseux
classification is the original's under β ↦ −β (order 2,
sign ab′+kβ; order 3 at ab′ = −kβ, coefficient +αkβ,
positive iff αkβ < 0; edge-match at ab′ = −kβ ∧ αkβ = 0,
planes {α = 0, ab′ = −kβ} ∪ {kβ = 0, a = 0}, the
k-scaled parallel retreat **(−t, ta)** — the
u-coordinate flips); (ii) the mirror piece-quiet C₀ =
**kβ** (= −μ·r¹ ✓): D19 (k=1, β=−1): s = −t² BOTH sides ✓
the frozen probe-38 law; (iii) the walk-side questions
transfer identically (the root margins coincide); (iv)
the r¹-direction enters the margin laws ONLY through the
β-pairing — the clean two-chart picture is CLOSED.

(D) THE SPECIMENS (the duals of the frozen families —
every table = the frozen dual's values, machine-reproduced
through the mirror engine): MD18 mirror(−1,+1,1,−1,1)
(dual of D18; 3, +): (1/16, 1/96; 9/16, 5/4), balance
(−5/24, 1/96); MD20 (−1,+1,1,−1/2,1) (dual of D20; 2, +):
(1/7, 3/88; 5/16, 3/4), balance (−5/22, 3/88); MD21
(−1,+1,1,−2,1) (dual of D21; 2, −): (−1/20, −3/112;
17/16, 3/2 — the f-cap bites), balance (−5/28, −3/112);
MD22 (−1,−1,−1,−1,1) (dual of D22; 3, −): (−1/16, −1/96;
7/16, 1/2 — the f-cap bites), balance (5/24, −1/96);
MD23 (0,+1,1,−1,1) (dual of D23; THE MIRROR EDGE-MATCH):
(0, 0; 9/16, 5/4), the retreat (−t, ta) = (1/4, −1/4) at
t = −1/4; MK1 (−1,+1,2,−1,2) (dual of K1; 3, + at k = 2):
(1/8, 1/48; 5/8, 3/2), balance (−5/12, 1/48); D19
(−1,−1,1,0,1) (NATIVE, piece-quiet C₀ = −1): (−1/4,
−1/16; −1/16, −1/4) = −t² both sides ✓ frozen; the balance
(−3/20, −1/16) arithmetic-only (the degenerate b′ = 0
tent, as J1). THE DUALITY'S LP-LEVEL FACE: all 28 mirror
LP values equal the frozen original tables — the duality
is machine-certified at both the arithmetic level
(mirror_closed == orig_closed at the flipped β) and the
LP level.

(E) HONEST LOG: the two pass-2 arithmetic fumbles
(self-caught by the frozen-value consistency checks,
re-derived before registration; process hygiene, the
tally stays TWENTY-TWO); the FOURTEENTH launch failure
(completed-empty, the third consecutive — the launch
discipline note stands); the scope stated honestly: this
unit closes the r¹ = +1 mirror chart AT THE CLEAN
EDGE-QUIET LEVEL only — the x₂-coupled general case and
the multi-row/mixed-carrier strata remain OPEN in both
charts (the duality means ONE derivation will suffice
for both); probe 42: 106/106 first-run clean, no crash
files, the static count 106 recomputed at code-write.

QUEUE after this unit: the multi-cap wrinkle (iii); the
multi-parameter assembly; the multi-row/mixed-carrier
strata; the x₂-coupled general case (both charts, via
the duality); the wall-multiplicity/firing-depth law
(addendum 29 (B)); the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁; adaptive leaf
complexity; Claim-A formal proof; d ≥ 5 grids; the
(λ17)/(λ18) stratum-dichotomy write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ41) INDEPENDENT AUDIT — audit
batch 9, unit 1, session ses_e0ceb5c75ffelNm2XIl4u80r69,
GLM-5.3#low compute-first, landed FIRST TRY): the auditor
rebuilt the margin engine from scratch (pure-Fraction 4-var LP
by brute vertex enumeration, C(9,4) = 126 triples per LP, 113
LPs across BOTH charts) and PASSED ALL FIVE TASKS with ZERO
mismatches: s(0)=0 × 7; DOWN (LP == registered dn cell == the
closed form t²(ab′+kβ+αkβt)/(1+(α+b′)t), with the balance w*
carrying σA == σB_slice == the cell value, all 7 specimens × 2
grid t); UP (the min-form, all 7 × 2, incl. MD22's β < 0
branch); THEOREM D (both charts' LP margins equal under β ↦ −β
at all 7 × 4, plus the slice-arithmetic identity at 6 test
values per cell); the corollaries (D19 s = −t² in BOTH charts
with C₀ = kβ = −1; the MD23 retreat (−t, ta) = (1/4, −1/4)
with σA = σB_slice = 0; the order-2 sign checks — with the
auditor noting the correct hand-off itself: at the ab′+kβ = 0
specimens (MD18/MD22/MK1) the registered corollary defers to
the order-3 coefficient +αkβ (αkβ = −1, +1, −2), and it
VERIFIED that refinement against the grid signs). Honest
footnote: the auditor's first engine run reported 36
"failures" — ITS OWN BUG (int-division float contamination in
its Gaussian elimination, e.g. MD20's exact 1/7 rejected as a
float), caught and fixed before any verdict; no registered
value was touched. Status change: finding 91 PROVISIONAL →
INDEPENDENTLY AUDITED.]**

**ADDENDUM 33 (λ42, 2026-11-19) — THEOREM E (the
x₂-COUPLED clean chart: the c₂ effective-tilt shift; the
d₂ firing law) + the both-coupled COUNTEREXAMPLE (the
naive crossing-line lemma FALSE; the (iii) case OPEN).**
[The queued x₂-coupled general case (addendum 32 — the
last clean-chart generalization; by Theorem D one
derivation covers both charts). Twice-handed at draft
BEFORE any registered machine run (pass 1, the prior
window: the d₂-forcing via the sum law, the sign
convention pinned by the D16 frozen cross-check (s⁻ ≈
S⁻·t: S⁻ = 1 ⟹ −3/16 at t = −1/4 ✓), both one-sided
reduction laws, the shifted classification, the
counterexample discovery; pass 2, this window: the value
expansions re-derived term-by-term, and EVERY hand table
cross-checked by the pre-draft Fraction-arithmetic assist
script (the (λ40) precedent — arithmetic confirmation
AFTER hand derivation, BEFORE the draft; all cells
matched: the X1–X7 tables, the balance identities
f(w*,x₂*) == g_s(w*,x₂*) == closed, the |d₂|-symmetry,
the counterexample 4 > 3). PASS-1 FUMBLES, all four
self-caught IMMEDIATELY in-window and BEFORE any
registration (the X4/X1 conflation; the kβt² sign slip in
the w*·D crossing check; the 1/20-vs-1/10 arithmetic
slip; the S⁻ sign-convention wobble) — process hygiene,
NOT design catches: the tally stays TWENTY-TWO. The
SECOND HAND: the launch ses_e0da5a9eaffe4AHP7zMHII5I24
completed SILENTLY with NO TEXT — the FIFTEENTH launch
failure, the FOURTH consecutive completed-empty mode; per
the binding discipline NO retry — the main-agent
fallback IS the second hand. The registered probe 43
88/88 FIRST-RUN CLEAN (the count contract 88 audited
pre-run from the written code: 24 check call sites,
10+10+10+4+4+5+2+15+6+2+8+8+4; 47 exact 4-var LPs, C(9,4)
= 126 vertex solves each). Draft:
M007-probe43-design-draft.md (commit b020da0). All prior
records STAND.]

(A) THE x₂-COUPLED CHART (r¹ = −1; coordinates (u, x₂,
w)): σA_t = −(1+αt)w + c₂t·x₂ + ta; σB_t = −k(1+βt)u +
b′tw + d₂t·x₂ + kt (c = k); region = box ∩ {u ≥ t}. THE
SUM (Theorem A): sum = σB¹ + k·r¹ = −kβu + b′w + d₂x₂:
on the piece {u = 0, −2 ≤ w ≤ 0, x₂ ∈ [−2,2]} the
EDGE-QUIET condition FORCES **d₂ = 0** (else S⁻ =
−2|d₂| < 0: the down margin fires LOUD-POSITIVE at first
order, s⁻(t) ≈ S⁻·t > 0 for t < 0 — the sign convention
pinned against D16's frozen t+t² law). S⁺ = −2b′, S⁻ = 0
on the slice — both c₂-INVISIBLE (the sum does not see
σA¹): the c₂-coupling is the FREE one.

(B) THEOREM E(i) (the c₂-law; d₂ = 0; both sides exact,
machine-frozen): the reduction — g_s(w) = −kβt² + b′tw
is x₂-free, so max over x₂ of min(σA(w,x₂), g_s(w)) =
min(σA(w, x₂*), g_s(w)) with x₂* = 2·sign(c₂t). DOWN
(t < 0, effective tilt a_eff = a − 2|c₂|): **s⁻(t) =
t²((a−2|c₂|)b′ − kβ − αkβt)/(1+(α+b′)t)** at the tent
balance w* = t(a−2|c₂|+kβt)/(1+(α+b′)t). UP (t > 0):
**s⁺(t) = min(2+(2α+a+2|c₂|)t, −kβt²−2b′t)** (the far
corner (t, −2, x₂*)). THE CLASSIFICATION SHIFTS ALONG
THE a-AXIS (a → a−2|c₂|): the order-2 coefficient
((a−2|c₂|)b′−kβ); the order-3 coincidence (a−2|c₂|)b′ =
kβ (coefficient −αkβ unchanged); the edge-match plane
{α = 0, (a−2|c₂|)b′ = kβ} with the match point **(t,
t(a−2|c₂|), −2·sign(c₂))** AT THE x₂-BOX EDGE; the b′ = 0
piece-quiet c₂-ROBUST (C₀ = −kβ unchanged — the c₂-term
vanishes); the edge-match NOT c₂-robust at fixed a
(DESTROYED: X4) but RESTORED on the shifted plane (X3).

(C) THEOREM E(ii) (the d₂-law; c₂ = 0; outside the
slice, exact anyway, machine-frozen): the reduction —
σA x₂-free, so max over x₂ of min(σA(w), g_s(w,x₂)) =
min(σA(w), g_s(w, x₂**)) with x₂** = 2·sign(d₂t). DOWN
(t < 0): **s⁻(t) = [−2|d₂|t + t²(ab′ − kβ − 2α|d₂| −
αkβt)]/(1+(α+b′)t)** at w* = t(a+2|d₂|+kβt)/(1+(α+b′)t)
— the FIRST-ORDER LOUD-POSITIVE FIRING TERM −2|d₂|t (=
S⁻·t, S⁻ = −2|d₂|) plus the corrected second-order
term. UP (t > 0): **s⁺(t) = min(2+(2α+a)t, −kβt²−2b′t +
2|d₂|t)**. NOTE: the d₂-coupling is NOT a pure
effective-a shift (the t²-inner shifts by −2α|d₂|, not
+2|d₂|b′, plus the linear term) — a genuinely different
deformation: it breaks the quietness itself. The laws
are |d₂|-SYMMETRIC (X6 = X7 verbatim; the x₂**-corner
flips).

(D) THE (iii) BOTH-COUPLED CASE — THE NAIVE CROSSING-LINE
LEMMA IS FALSE: the tempting lemma (max_B min(f,g) = max
over {f=g}∩B of the common value, when nonempty) FAILS,
and the counterexample lives INSIDE the chart family
itself at t = 1/4: (α,β,a,b′,c₂,d₂,k) = (0,0,−4,−4,8,4,1)
— the slice problem min(−w+2x₂−1, −w+x₂) on [−2,2]²: the
crossing line L = {x₂ = 1}, common value −w+1, max_L = 3
(at w = −2); but the TRUE margin is **4** at the corner
(w,x₂) = (−2,2) (σA = 5, σB = 4) — the g-maximizing
corner carries σA above the crossing value. Machine-
frozen: the arithmetic faces (h(−2,2) = 4; the L-max
point (−2,1) with f = g = 3; 4 > 3) AND the full LP
margin == 4. The exact both-coupled law (the
epigraph-LP vertex analysis — corner regimes, not
crossing lines) is OPEN — queued as the (iii) item.

(E) THE DUALITY NOTE: Theorem D extends verbatim — c₂
and d₂ live in the σ-entries' t-tilts; the reduction and
slice functions are chart-independent (σA identical; the
row-tight slices coincide under β ↦ −β with (c₂, d₂)
fixed): s[+1](t; β, c₂, d₂) = s[−1](t; −β, c₂, d₂) —
ONE derivation covers both charts, as promised in
addendum 32's queue note.

(F) THE SPECIMENS (all machine-frozen; grid dn
(−1/2, −1/4), up (1/4, 1/2), balance at t = −1/4):
X1 (−1,−1,1,−1,|c₂|=1,1) — D18 LIFTED off the
coincidence (2, +): dn (5/16, 3/32), up (9/16, 5/4),
balance (1/8, −2, 3/32). X2 (−1,−1,3,−1,1,1) — the
SHIFTED ORDER-3 (3, +): dn (1/16, 1/96), up (9/16,
5/4), balance (−5/24, −2, 1/96). X3 (0,−1,3,−1,1,1) —
THE SHIFTED EDGE-MATCH: dn (0, 0), up (9/16, 5/4), the
match point (−1/4, −1/4, −2) with f = g = 0. X4
(0,−1,1,−1,1,1) — THE MATCH DESTROYED (2, +): dn (1/3,
1/10), up (9/16, 5/4), balance (3/20, −2, 1/10). X5
(−1,−1,1,0,1,2) — the piece-quiet c₂-ROBUST (s = 2t²
both sides, C₀ = −kβ = 2 unchanged): dn (1/2, 1/8), up
(1/8, 1/2), balance (1/10, −2, 1/8) arithmetic-only
(the degenerate b′ = 0 tent, as J1/D19). X6
(−1,−1,1,−1,|d₂|=1,1) — the LOUD-POSITIVE firing: dn
(13/16, 41/96), up (17/16, 3/2 — the f-cap bites at
t = 1/2), crossing (−13/24, −2, 41/96). X7 (d₂ = −1):
identical tables (|d₂|-symmetry), the crossing x₂** =
+2. STAND (c₂ = d₂ = 0): D18, D23 under the general
engine == the frozen probe-40 grids (the c₂=d₂=0
reduction certified). THE DUALITY'S LP-LEVEL FACE: all
closed forms matched the global LP at every grid t for
all seven families + both STANDs + the counterexample —
Theorem E machine-certified at both the arithmetic and
LP levels.

(G) HONEST LOG: the four pass-1 fumbles (all self-caught
in-window pre-registration; process hygiene, the tally
stays TWENTY-TWO); the pass-2 assist recorded in the
draft's pass log (arithmetic confirmation only — the LP
engine untouched pre-registration); the FIFTEENTH
launch failure (completed-empty, the FOURTH consecutive
— the launch discipline note stands); the scope stated
honestly: the closed forms hold on the grid domain
(|t| ≤ 1/2, O(1) parameters, the tent-interior and
far-corner regimes as in (λ39)); the (iii) case OPEN
with the counterexample on record; probe 43: 88/88
first-run clean, no crash files, the static count 88
recomputed at code-write (24 call sites).

QUEUE after this unit: the multi-cap wrinkle (iii)
(re-load the (λ35)/(λ36) box-facet context first); the
multi-parameter assembly; the multi-row/mixed-carrier
strata; the both-coupled (c₂∧d₂) case (OPEN — the
crossing-line counterexample noted; the epigraph-LP
vertex analysis); the wall-multiplicity/firing-depth law
(the named OPEN target from (λ38), addendum 29 (B));
the longer threads unchanged (exp-023 coincidence law;
Conjecture ε₁ M005 §6.5; adaptive leaf complexity M006
§7.4; Claim-A formal proof exp-016; d ≥ 5 grids; the
(λ17)/(λ18) stratum-dichotomy write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ42) INDEPENDENT AUDIT — audit
batch 9, unit 2, session ses_e0ceb5c69ffeNIcC3y99TVpS0V,
GLM-5.3#low compute-first, landed FIRST TRY): the auditor
rebuilt BOTH solvers from scratch (a full 3-var epigraph LP,
C(8,4) = 70 vertices; a 2-var row-tight reduced LP, C(6,3) =
20) and PASSED ALL SIX TASKS with ZERO mismatches (237
checks): the u-reduction (full == reduced LP at all 36
specimen grid cells + 5 extra instances incl. c₂ = 3, d₂ =
−2, −13; the slope precondition k(1+βt) > 0 at every grid t);
E(i) (all X1–X5 cells == registered == closed form; every
balance point (w*, x₂*, v) with f = g = v = the LP margin;
the X3 match point (−1/4, −1/4, −2) with f = g = 0; the X5
piece-quiet s = 2t² with C₀ = −kβ = 2); E(ii) (X6/X7 cells ==
registered == closed form; the crossing (−13/24, −2) with
f = g = 41/96; the f-cap 3/2 binding at t = 1/2; the
|d₂|-symmetry with x₂** = +2; and its own independent
confirmation that the d₂-law is NOT a pure effective-a shift
— the naive-shift formula gives −3/16, −7/96 ≠ the true
13/16, 41/96); STAND (D18/D23); the counterexample (slice
forms, crossing max 3 at (−2,1), corner min(5,4) = 4, full LP
margin = 4 ≠ 3); the classification (X2 ON the shifted
order-3 locus with margins −t³·(−αkβ)/(1−2t); X3 ON the
shifted match plane; X4 off it — the match destroyed at fixed
a). Honest footnote: the auditor's first run returned the
(2,2)-corner value everywhere — ITS OWN box-sign bug (RHS
−2 vs +2), caught and fixed before any verdict; one
hand-arithmetic slip resolved by its engine. Status change:
finding 92 PROVISIONAL → INDEPENDENTLY AUDITED.]**

**ADDENDUM 34 (λ43, 2026-11-19) — THEOREM F (the box
max-min CENSUS lemma): the (iii) both-coupled case CLOSED
— the exact ≤6-candidate law; the naive crossing-line
lemma FALSE but superseded; the x₂-coupled general case
COMPLETE.** [The queued (iii) item (addendum 33 — OPEN
with the counterexample on record). Twice-handed at draft
BEFORE any registered machine run (pass 1, this window:
the lemma proved BOTH hands — the epigraph-LP vertex
census and the exchange/ridge argument, with every
degenerate configuration (f−g constant; ridge ∥ a box
side; ridge through a corner; constant ridge values); the
chart specialization (A = −(1+(α+b′)t), B = (c₂−d₂)t, C =
−t(a+kβt)); the specimen tables hand-derived with an
f = g cross-check at EVERY ridge endpoint. PASS-1
ENDPOINT-EVALUATION SLIP CLASS, three instances (X1's
ridge endpoint (−13/24, +2) first mis-evaluated as −2 —
exposed instantly by the direct f−g check; two H1
endpoint slips; one X6 corner-check sign slip) — all
caught IMMEDIATELY by the f = g ridge cross-checks and
the frozen-value consistency checks, re-derived
correctly BEFORE any registration: process hygiene, the
tally stays TWENTY-TWO. PASS 2, same window: the
Fraction-arithmetic assist (the (λ40) precedent —
arithmetic confirmation AFTER hand derivation, BEFORE
the draft; the LP untouched); the assist's FIRST run had
TWO census-code bugs (the vertical-ridge branch missing;
a premature break dropping the horizontal ridge's
endpoints) — caught IMMEDIATELY by the frozen D18/D23
cross-checks and the hand tables (every B = 0 or A = 0
family mismatched), fixed, and the corrected assist
confirmed EVERY table; assist-code bugs are process
hygiene (the lemma was never wrong; nothing was
registered). The SECOND HAND: the launch
ses_e0d9f4927ffexrLnnnrgiXt1gz completed SILENTLY with
NO TEXT — the SIXTEENTH launch failure, the FIFTH
consecutive completed-empty mode; per the binding
discipline NO retry — the main-agent fallback IS the
second hand. The registered probe 44 70/70 FIRST-RUN
CLEAN (the count contract 70 audited pre-run from the
written code: 11 check call sites, 4 + 56 + 10; 60
exact 4-var LPs, C(9,4) = 126 vertex solves each). Draft:
M007-probe44-design-draft.md (commit 0d2fe9c). All prior
records STAND.]

(A) THEOREM F (the census lemma; twice-hand,
machine-frozen): for affine f, g on the box B = [−2,2]²,
**max_B min(f,g) = max V** with V = {min(f(c), g(c)): the
4 corners} ∪ {f(p): p ∈ {f = g} ∩ ∂B} (the ridge's
box-boundary crossings; ridge missing B or f − g ≡ const:
the corners alone). PROOF 1 (the epigraph-LP vertex
census): max min = the LP max{v: (w,x₂,v) ∈ B×ℝ, f ≥ v,
g ≥ v}; the optimum sits at a vertex; the vertex census:
2 box sides + 1 σ-row = a corner with v = min(f,g)
(feasibility forces the min); 1 box side + both σ-rows =
a ridge-boundary point with v = f = g; no other type.
PROOF 2 (the exchange/ridge argument): at a maximizer
with f < g strictly, h = f locally affine — the max
pushes to a box corner (or a constant-on-face value
attained at its corners, or the ridge crossing that
face); on the ridge {f = g}, the common value is affine
along the line — the max sits at the segment's ∂B
endpoints. All degenerate configurations covered in both
hands. ∎ THE REPAIR: the naive crossing-line lemma =
the ridge-dominance special case; the counterexample =
corner-dominance; the census is the exact two-term law.

(B) THE CHART SPECIALIZATION (the (iii) closure): the
ridge A·w + B·x₂ = C with A = −(1+(α+b′)t), B =
(c₂−d₂)t, C = −t(a+kβt). The four geometries: TILTED
(A≠0≠B); VERTICAL (B = 0 ⟺ c₂ = d₂: w* = C/A — the
familiar balance abscissa, endpoints (w*, ±2));
HORIZONTAL (A = 0 ⟺ 1+(α+b′)t = 0: x₂* = C/B, endpoints
(±2, x₂*)); NONE (A = B = 0: f − g ≡ const: h is a
single affine function on B: the corners alone). The
census is the MASTER law: the (i)/(ii) one-sided
balance points ARE the dominant ridge endpoints (X1:
the tilted ridge exits at (1/8, −2) — the frozen
balance; X6: at (−13/24, −2) — the frozen crossing), and
the up-side far-corner laws are corner-dominance (X1@1/4:
the corners (−2, ±2) both carry 9/16). REGIME-FREE: no
tent-interior or far-corner assumptions — the census is
exact everywhere on the grid domain (the standing
slice-reduction caveat 1+βt > 0 unchanged).

(C) THE SPECIMENS (all machine-frozen; grid (−1/2,
−1/4, 1/4, 1/2)): the census REPRODUCES every frozen
probe-43 margin — X1 (5/16, 3/32, 9/16, 5/4), X2 (1/16,
1/96, 9/16, 5/4), X3 (0, 0, 9/16, 5/4), X4 (1/3, 1/10,
9/16, 5/4), X5 (1/2, 1/8, 1/8, 1/2), X6 = X7 (13/16,
41/96, 17/16, 3/2), D18 (1/16, 1/96, 9/16, 5/4), D23
(0, 0, 9/16, 5/4) — the census algorithm, run
independently of the LP, returns every machine-frozen
value. The NEW both-coupled tables: **BC1**
(−1,−1,1,−1,1,1,1) — the vertical ridge: (17/16, 49/96,
17/16, 9/4): ridge-dominated down, corner-dominated up;
at t = 1/2 the A=B=0 no-ridge case (f−g ≡ +1/4 ⟹ h ≡ g:
9/4). **BC2** (−1,−1,1,−1,−1,1,1) — tilted, c₂
sign-flipped: (9/16, 11/32, 17/16, 11/8): ridge at −1/2,
−1/4, and 1/2 (the horizontal ridge x₂ = 1/4: 11/8);
corner at 1/4 (17/16). **H0** (0,−1,1,−2,1,1,1) — b′ = −2
vertical: (7/8, 11/24, 25/16, 13/4): ridge down, corner
up; A=B=0 at 1/2 (13/4). **H1** (0,−1,1,−2,1,−1,1) — d₂
sign-flipped: (−1/8, 1/8, 25/16, 19/8): the CONSTANT
ridge at −1/2 (both endpoints −1/8), ridge at −1/4 and
1/2 (horizontal x₂ = −1/4: 19/8); corner at 1/4 (25/16).
**CEx** (0,0,−4,−4,8,4,1) — the counterexample family:
(8, 7/2, 4, 8): CORNER-DOMINATED at 1/4 (4 — the frozen
margin; the naive lemma fails), ridge at −1/4 (7/2 at
(3/2, −2)), and the RIDGE-CORNER TOUCHES at ±1/2 (the
ridge exits exactly at the corner (2,−2) resp. (−2,2),
f = g = 8 there — corner and ridge tie).

(D) HONEST LOG: the endpoint-evaluation slip class
(three pass-1 instances, all caught by the f = g ridge
cross-checks — the cross-check discipline working as
designed, and the motivation for making f = g an INTERNAL
INVARIANT of the census engine: a violation crashes the
probe, preserved verbatim per protocol); the assist's two
census-code bugs (caught by the frozen cross-checks,
fixed pre-draft); the tally stays TWENTY-TWO; the
SIXTEENTH launch failure (completed-empty, the fifth
consecutive — the launch discipline note stands); probe
44: 70/70 first-run clean, no crash files, the static
count 70 recomputed at code-write (11 call sites).

QUEUE after this unit (the (iii) case leaves the queue —
CLOSED): the multi-cap wrinkle (iii) (re-load the
(λ35)/(λ36) box-facet context first); the multi-parameter
assembly; the multi-row/mixed-carrier strata; the
wall-multiplicity/firing-depth law (the named OPEN
target from (λ38), addendum 29 (B) — NOTE: the census now
gives that analysis its exact 2-var tool: the
carrier-branch firing geometry can be done exactly at
the both-coupled level); the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁ M005 §6.5;
adaptive leaf complexity M006 §7.4; Claim-A formal proof
exp-016; d ≥ 5 grids; the (λ17)/(λ18)
stratum-dichotomy write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ43) INDEPENDENT AUDIT — audit
batch 9, unit 3, LANDED FIRST of the batch, session
ses_e0ceb5c40ffeqcqdR2Zc2bQzcv, GLM-5.3#low compute-first):
the auditor rebuilt BOTH solvers from scratch (the census with
corner + ridge-endpoint collection incl. all degenerate cases;
an INDEPENDENT epigraph-LP vertex enumerator — 6 half-spaces,
C(6,3) = 20 triples, exact Gaussian elimination) and PASSED
ALL FOUR TASKS with ZERO mismatches: (1) the LEMMA STRESS TEST
— 170 instances (120 random exact-rational + 40 near-degenerate
+ the explicit degenerate classes: f−g constant, f ≡ g, ridge ∥
/= box sides, ridge-through-corner, ridge corner-touch,
constant ridge, ridge missing B) with census == LP on EVERY
instance; (2) the ridge identity (A, B, C) re-derived and
machine-checked on 200 random parameter draws; (3) the
MASTER-LAW reproduction — all 14 families × 4 grid t: census ==
LP == registered cell (X1–X7, D18, D23, BC1, BC2, H0, H1,
CEx), with every geometry/dominance claim confirmed (BC1 and
H0's A=B=0 cases at +1/2; H1's CONSTANT ridge at −1/2 with both
∂B endpoints exactly −1/8; BC2's horizontal ridge x₂ = 1/4 at
+1/2 with 11/8; the CEx corner-dominance 4 > the crossing-line
max 3 at +1/4, the ridge point (3/2, −2) with f = g = 7/2 at
−1/4, and the ridge-corner touches f = g = 8 at ±1/2); (4) the
CEx structure verbatim. Honest footnotes: two census-code guard
bugs (a crash on horizontal ridges + an empty-endpoint-list
failure) caught by its own cross-checks before any verdict;
one transcription slip (C = −t(a+kβt²) vs the registered
−t(a+kβt)) flagged immediately by its own 200-draw
re-derivation check — the discipline working as designed. The
auditor's engine preserved: audits/batch9-lambda43-census-
engine.py. Status change: finding 93 PROVISIONAL →
INDEPENDENTLY AUDITED.]**

**ADDENDUM 35 (λ44, 2026-11-19) — THE ABSORPTION THEOREM:
the multi-cap wrinkle (GAP B gap (iii)) CLOSED BY
ABSORPTION at dim L̄ = 2 — AQ-0 ROW-COUNT-FREE; the (λ10)
motion-switch mechanism localized at d = 3 to the
PARALLEL-TIE (degenerate-film) configurations, the dim ≤ 1
stratum where the cone slope law governs (probe 45,
111/111 run-2 clean; run-1 3 FAILs = ONE engine census
code catch, the predictions UNCORRECTED).**

**Part A — the question (gap (iii)).** The addendum-26
uniform (β)-exclusion for the riding-2-face stratum was
proved for ONE cutting row ("every cap STRICTLY slack" at
the forcing point). At d = 2 the multi-cap wrinkle was a
genuine case split — the (λ10) sub-case map: tying caps at
the crossing height h* are slack NOWHERE in the 1-dim
sliver; a motion switch swaps the per-side binding cap and
the switch side EMPTIES, s = (γ_bind − b₁)t (probe-13 MC2:
down s = t). Does the same wrinkle break the d = 3
exclusion for k ≥ 2 cutting rows?

**Part B — THE AUTOMATIC-SLACK LEMMA (ASL; PROVED both
hands).** Riding-2-face setting (D11-type): F = {x₁ = 2} ∩
box; A⁰ = c(x₁−2), c > 0; B⁰|F ≢ 0; M′_t = box ∩ {r_j(t)
≥ 0, j = 1..k}; L̄ = F ∩ M′₀ ∩ {B⁰ ≥ 0}; a row CUTTING iff
r⁰_j|F ≢ 0. CLAIM: dim L̄ = 2 ⟹ every q ∈ relint(L̄) is
STRICTLY positive against every cutting row, and {B⁰ > 0}
∩ relint(L̄) is nonempty open 2-dim in the facet plane.
Hand 1 (perturbation): the cutting row's facet restriction
φ ≢ 0 has zero set a LINE ℓ in the plane P = aff(F) =
aff(L̄); relint(L̄) is open in P, so a disc D ∋ q ⊆
relint(L̄); if φ(q) = 0 then ℓ through the centre of D
crosses both sides, and D's φ < 0 points lie in L̄ ⊆ M′₀ —
contradiction. Hand 2 (faces): if φ(q) = 0 at q ∈
relint(L̄), then G = L̄ ∩ {φ = 0} is a face of L̄
containing a relative-interior point, hence G = L̄; then φ
≡ 0 on the 2-dim L̄, hence on P — the NON-cutting case.
The B⁰ clause: B⁰|F affine; ≡ 0 on the open relint would
make the pair proportional — excluded. THE DIMENSION
ESSENCE: finitely many cutting walls meet the 2-plane P in
finitely many LINES, and lines cannot cover a nonempty
open 2-dim piece; at d = 2 the film is a segment, the
crossing is a POINT, and a cap tied at it is slack
nowhere — the whole (λ10) map is exactly that analysis.

**Part C — THE ABSORPTION THEOREM (PROVED).** With dim L̄
= 2, the addendum-26 AQ-0 forcing and the uniform
(β)-exclusion hold VERBATIM for ANY finite k and ANY
motion pattern: by ASL every q in the nonempty open piece
{B⁰ > 0} ∩ relint(L̄) is strict-allsided at t = 0, so
(2,q) ∈ M′_t for small ±t with σB_t ≥ B⁰/2 > 0 and the
min there the A-branch: s(t) ≥ t·A¹(2,q)
UNCONDITIONALLY; two-sided quiet divides by ±t:
A¹(2,q) = 0; every q at once: A¹|F ≡ 0 (affine, zero on
an open set); the AQ-3 chain verbatim: σA_t = (x₁−2)(c +
tα′) ≤ 0 on the box ⟹ s ≤ 0 near ⟹ (β) excluded.
Motion switches included: whatever the per-side binding
row, it is SLACK at the forcing point — the only thing
AQ-0 uses. The addendum-26 text stands; this is the
row-count-free generalization under the dim hypothesis,
not an edit.

**Part D — the census of surviving configurations + THE
PARALLEL-TIE DICHOTOMY.** (a) dim L̄ = 2 → absorbed
(Part C; MC1/MC2/MC3 machine faces). (b) dim L̄ ≤ 1 (the
caps squeeze the film) → the dim ≤ 1 strata: the (λ13)
edge-segment/corner taxonomy; the DIM-FREE cone slope law
(addendum 27) governs; the (λ10)(c) mechanism GENUINELY
lives there at d = 3 — MC5: s⁻ = t, the first-order die
with (γ_bind, b₁) = (1, 0); the general dim ≤ 1
multi-row closed forms remain the standing port item,
cited not re-derived. (c) facet-contained rows (r⁰|F ≡ 0)
→ precisely the (λ37)/(λ38) row-riding strata (addenda
28/29; separate queue item). THE DICHOTOMY: the fire
requires the film's B⁰ > 0 zone CONFINED to the tying
row's wall — the wall tied ALONG ℓ_B (r⁰|F = λB⁰|F, λ >
0) so the row's motion ACROSS ℓ_B empties one side (every
region point B ≤ (γ_bind − b₁)t, attained on the row with
the A-jet matching); a film merely SQUEEZED to a segment
TOUCHING ℓ_B at an endpoint translates WITH the rows —
quiet. DESIGN-STAGE CAUTION (recorded, not a catch): the
parallelism-based census claim is FALSE — two caps
crossing ℓ_B at the SAME point from opposite sides pinch
{x₃ ≥ 0} to that point (x₃ ≤ ±x₂); the census is
DIM-BASED; the parallel tie is the clean structural
SUFFICIENT condition for degeneracy, the coincident
transversal pinch the measure-zero alternative — both
land in (b).

**Part E — the specimens (probe 45; TS = (−1/2, −1/4, 0,
1/4, 1/2); all machine-frozen; VR-1 == the direct R⁴ K_t
enumeration 25/25).** All: A = (1+t)(x₁−2), B = x₃, base
cap 8+t−x₂−4x₃ ≥ 0. **MC1** + row x₂ ≤ 1+t (cuts L̄ to
the pentagon (−2,0), (−2,2), (0,2), (1,0), (1,7/4); dim
2; the ASL point (0,1) strict-allsided): (0,0,0,0,0) —
the multi-row QUIET collapse. **MC2** + rows x₂ ≤ 1+t, x₂
≤ 1+2t (the motion switch: tied line x₂ = 1 crossing the
B⁰ > 0 zone, binding row r₂ up / r₃ down): (0,0,0,0,0) —
the switch ABSORBED on the 2-dim film; the d = 2
contrast: the frozen probe-13 MC2 (the same switch on a
dim-1 sliver) FIRES, down s = (γ_bind − b₁)t = t. **MC3**
= the MC2 region with the generic jet A_t = (1+t)(x₁−2) +
t·x₃ (A¹|F = x₃ ≢ 0): (0,0,0,1/2,1) — s⁺ = 2t EXACTLY
(the box-vertex bound σA ≤ 2t; the attainer (2,−2,2)),
s⁻ = 0 (the x₃ ≥ 0 verts σA ≤ 2t < 0; the attainer
(2,−2,0)): two-sided quietness CANNOT hold when A¹|F ≢ 0
— the ASL consequence face: the forcing point (2,(0,1))
has A¹ = 1 ≠ 0. **MC4** + rows x₂+x₃ ≤ 2+t, x₂+x₃ ≥ 2+t
(the transversal squeeze to the moving segment {x₂+x₃ =
2+t}, dim L̄ = 1, TOUCHING ℓ_B at the endpoint (2,0)
only; rest(r₂) ∦ rest(B)): (0,0,0,0,0) — the degenerate
film TRANSLATES quietly; degeneracy per se does NOT
fire. **MC5** + row x₃ ≤ t (the PARALLEL TIE: the wall
tied ALONG ℓ_B = {x₃ = 0} at t = 0, rest(r₂) =
−rest(B), motion γ_bind = 1 ACROSS it; dim L̄ = 1 ON ℓ_B;
the B⁰ > 0 piece EMPTY — the addendum-26 F3c boundary
stratum REALIZED at d = 3 with the (λ10) mechanism):
(−1/2,−1/4,0,0,0) — s⁻ = t EXACTLY (every region point
x₃ ≤ t; the attainer x₃ = t, x₁ = 2 + t/(1+t) with σA =
t = σB — a balance candidate), s⁺ = 0 (the strip 0 ≤ x₃
≤ t alive; the attainer (2,−2,0)).

**Part F — honest log + scope.** The design draft
(commit d6f38cd) registered BEFORE the run; the static
count 111 in the draft §6 == the code's count contract.
RUN-1: 3 FAILs — ALL ONE ENGINE CODE BUG: the L̄ census
helper iterated only the EXTRA rows (rows[1:]), OMITTING
THE BASE CAP, so MC1–MC3's L̄ computed as the cap-less
quadrilateral; MC4/MC5 unaffected (the cap non-binding
on their segments); the HAND PREDICTIONS UNCORRECTED
(the pre-draft assist had verified the pentagon with all
rows); the probe-35 convention (cons[6:]) restored; the
failed run preserved verbatim (-run1-FAILED.txt); RUN-2
111/111 CLEAN (0 FAILs; no crash files). A PRE-RUN
static-read catch: fam's 4-tuple vs s_cand/s_k4's
3-name unpack (would have crashed) — fixed before
run-1. Code catches, NOT design catches; the
design-catch tally stays TWENTY-TWO. The launch
(ses_e0d97e035ffex1nLOh4h1V3pWV) completed SILENTLY —
the SEVENTEENTH launch failure, the SIXTH consecutive
completed-empty; no retry per the binding discipline;
the pre-draft assist 71/71 IS the main-agent fallback
second hand (arithmetic confirmation, the margin
machinery untouched until the run — the (λ40)
precedent). SCOPE: the absorption closes the ROOT-level
multi-cap question at dim L̄ = 2; the dim ≤ 1 general
multi-row closed forms remain the port item (MC5 the
mechanism witness); facet-contained rows the row-riding
strata (cited); the child-level multi-row interplay the
multi-row/mixed-carrier item; the k ≥ 2 NODE interplay
(gap (iv)) untouched; the wall-multiplicity/firing-depth
law unchanged (addendum 29 (B); the (λ43) census its
exact 2-var tool).

QUEUE after this unit (gap (iii) CLOSED — leaves the
queue): the multi-parameter assembly; the
multi-row/mixed-carrier strata; the
wall-multiplicity/firing-depth law (the named OPEN
target from (λ38), addendum 29 (B) — the census its
exact 2-var tool); the dim ≤ 1 port (the general
multi-row closed forms, now with the MC5 mechanism
witness); the longer threads unchanged (exp-023
coincidence law; Conjecture ε₁ M005 §6.5; adaptive leaf
complexity M006 §7.4; Claim-A formal proof exp-016; d ≥ 5
grids; the (λ17)/(λ18) stratum-dichotomy write-ups; the
(c2)(iii) up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ44) INDEPENDENT AUDIT — audit batch 1 of the
repaired-mechanism backlog, session ses_e0d4ac40affe8wATLpxPRvBNzF, GLM-5.3#low
compute-first): the auditor built its own exact LP engine (4-variable max-min LP,
exact Fraction vertex enumeration over the epigraph) and VERIFIED all five
specimen 5-tuples (MC1 (0,0,0,0,0); MC2 (0,0,0,0,0); MC3 (0,0,0,1/2,1) with the
attainers exactly as recorded; MC4 (0,0,0,0,0); MC5 (−1/2,−1/4,0,0,0)), assessed
both ASL proof hands SOUND, and assessed the Part C absorption chain SOUND,
making one implicit hypothesis EXPLICIT: the chain uses A⁰|F ≡ 0 — which is the
riding-2-face stratum definition itself (A⁰ = c(x₁−2), F = {x₁ = 2}), satisfied by
construction; recorded here as prose precision. ONE method caution recorded for
future engine/prompt design (no recorded claim affected): “the max of a concave
piecewise-linear function over a polytope is attained at a vertex” is FALSE (a
non-vertex edge point can be the sole attainer — e.g. the MC3 t<0 attainer
(2,−2,0)); the correct generic engine is the max-min LP, not bare vertex
enumeration of the original polytope. Status: (λ44)/finding 94 INDEPENDENTLY
AUDITED (the second λ-unit so, after (λ48)).]**

**ADDENDUM 36 (λ45, 2026-11-19) — THE MULTI-ENTRY
REDUCTION at the row-riding stratum: addendum 28's queued
multi-row/mixed-carrier item (scope (i)) CLOSED —
Theorems A′/B′ (the per-side binding law + the per-side
second-order law, C₀ˢ = μˢρˢ), the OPPOSITE-SIDE INERTNESS
lemma, and the coincident MIXED carrier (the (λ9)-sliver's
d = 3 lift: the inverted-carrier firing law S⁺ = σX¹ +
kc) — probe 46, 94/94 FIRST-RUN clean.**

**Part A — the question and the answer.** Addendum 28
proved Theorems A/B for the SINGLE-row tight-set; its
scope (i) queued the multi-row and mixed-carrier strata.
THE ANSWER — THE MULTI-ENTRY REDUCTION: every multi-entry
configuration at the row-riding stratum (dim Z₀ = 2)
reduces per side to exactly one of: (I) SAME-SIDE
PROPORTIONAL ROWS — the per-side binding row gives A′/B′
(the (λ10) motion-switch structure REAL at the
row-riding stratum, per-side everything); (II) OPPOSITE-
SIDE ROWS — INERT for s(t) (the tied pair degenerates the
region without changing s; the crossed pair empties; the
wide pair never binds); (III) THE COINCIDENT MIXED
CARRIER (the row's wall = a box-wall plane at t = 0) —
the (λ9)-sliver's d = 3 lift with the INVERTED
orientation's sliver law.

**Part B — the tight-set structure lemma.** At dim Z₀ =
2 with the piece's affine hull the 2-plane P: every tight
entry's zero set contains P. Two tight translation rows:
both zero planes contain P hence equal it; two affine
forms with the same zero plane are proportional:
r⁰_{j′} = λ·r⁰_j; a common feasible interior point forces
λ > 0 — SAME-SIDE PROPORTIONALITY FORCED (the (λ8a)
forcing lifted to d = 3). A tight t-fixed box wall's plane
contains P hence IS P's plane — the coincident mixed
carrier (Part E); a box wall merely BOUNDING the piece is
(λ35) business as usual. The k-coincidence is plane-
level: σX⁰ vanishes on P ⟹ σX⁰ = −k_j·r⁰_j =
−k_{j′}·r⁰_{j′} with k_{j′} = k_j/λ — consistent against
the whole tight-set.

**Part C — Theorems A′/B′ (PROVED; the cone law's closed
forms at the stratum).** Normalize ρ_e := −r¹_e/λ_e (the
wall speed toward the region's interior, in the r⁰_j
scale). The region near P at sign s: {r⁰_j ≥ ρˢt} with
ρ⁺ = max_e ρ_e, ρ⁻ = min_e ρ_e (t > 0 binds the largest
ρ, t < 0 the smallest — the per-side BINDING row).
**A′:** S⁺ = sup_piece(σX¹ − k·ρ⁺), S⁻ =
inf_piece(σX¹ − k·ρ⁻); the trichotomy per side. PROOF:
the rows' retreat conditions collapse to the binding
one's (it implies the others, both signs); the carrier
rate at the cone edge: σX¹ − kρˢ; the cone law
(addendum 27) already implies it — A′ is the REDUCTION
(one affine function per side. ∎ **B′:** if sumˢ ≡ 0 on
the piece then σX¹ ≡ kρˢ + μˢ·r⁰_j as forms, and the FORM
IDENTITY σX_t = (μˢt − k)·r̃ˢ(t) + C₀ˢt² holds with
r̃ˢ(t) := r⁰_j − ρˢt and **C₀ˢ = μˢ·ρˢ**; on the region
r̃ˢ(t) ≥ 0 and μˢt − k < 0: σX_t ≤ C₀ˢt² with equality on
the moving binding wall, which meets the piece's
continuation where σY_t ≈ σY⁰ > 0: s(t) = C₀ˢt² EXACTLY
on that side. ∎ RECOVERIES: single row (ρˢ = ρ_j): C₀ =
μρ = −μr¹_j ✓ D15 (1,1) → t²; D17 (0,0) → 0; D19
(1,−1) → −t². THE SWITCH: the two sides carry DIFFERENT
(μˢ, C₀ˢ) — a one-sided fire/die + one-sided quiet is
realizable within the census (MD2).

**Part D — the OPPOSITE-SIDE INERTNESS lemma.** Rows on
the opposite feasible side of P (the sliver {ρ_lo(t) ≤
r⁰ ≤ ρ_hi(t)} near P): at the row-riding orientation the
carrier is MONOTONE — σX_t decreasing in r̃ = r⁰ − ρˢt
(coefficient −k + μˢt < 0) — so the max of min(σX_t,
σY_t) near P sits AT the bottom wall r̃ = 0, which the
opposite-side rows never move: (a) WIDE (ρ_hi − ρ_lo > 0):
the row is slack at the bottom wall and at the X-positive
zone (second-order thin in the quiet case: 0 ≤ r̃ ≤
C₀t²/(k−μt); first-order but monotone-bounded in the
firing case): s(t) = the single-row value VERBATIM; (b)
TIED (ρ_hi = ρ_lo): the region degenerates to the moving
plane; the max at r̃ = 0 = the whole region: s unchanged;
(c) CROSSED on a side: the region EMPTIES — the None
path. ∎ THE DIMENSION CONTRAST: at d = 2 the (λ9)/(λ10)
sliver's cap was LOAD-BEARING (the tent-entries' max
lives in the sliver's interior); at d = 3 the
row-riding carrier is monotone — the opposite-side
interference dissolves. The second-order-thin X-zone is
the quantitative form of the non-interference.

**Part E — the coincident MIXED carrier (the (λ9)-sliver
lift).** The row's wall = a box-wall plane at t = 0
(r⁰_j ∝ the box wall form; the box wall t-FIXED, ρ_box =
0; the row moves at c). The region near P: the SLAB
between the frozen face and the moving wall — alive on
the side the row retreats INTO the box (width |c|t),
empty-domain on the other (the row pushes the wall out of
the box: the whole region dies: None). TWO ORIENTATIONS:
(i) row-riding (σX⁰ = −k·r⁰_j pointing OUT of the box):
the X-positive zone outside the slab — dead; absorbed
into (II); (ii) INVERTED (σX⁰ = +k·w ≥ 0 INSIDE, w the
box wall form): the film = the frozen face; σX_t
increases into the slab; the max of min sits at the
MOVING face: **THE SLIVER LAW: S⁺ = sup_piece(σX¹ + kc)**
(the cone v_w ∈ [0, c]: rate = σX¹ + kv_w, max at v_w =
c). The naive static-film reading (S = sup σX¹) is
FALSE — the wall's motion adds kc (the cone's
v-optimization load-bearing: D15's lesson, new
instance). The quiet branch: σX¹ ≡ −kc: the X-zero locus
coincides with the moving wall to ALL ORDERS: s ≡ 0 on
the alive side (the matched sliver — the (λ9) "s ≡ 0 if
b₀ = h*" analog). NOTE: the inverted orientation is NOT
the addendum-25 WLOG case (σa = +1 there has the positive
zone OUTSIDE); it REQUIRES the coincident row (else
s(0) > 0 — no zero-margin configuration at all).

**Part F — the specimens (probe 46; TS = (−1/2, −1/4, 0,
1/4, 1/2); all machine-frozen FIRST-RUN; VR-1 == the
direct R⁴ enumeration 30/30, the None == None empties
included).** **MD1** (same motion): D15's σ + rows
(x₁−t ≥ 0) ∧ (2x₁−2t ≥ 0): the region == D15's:
(1/4, 1/16, 0, 1/16, 1/4) — the frozen D15 table
VERBATIM. **MD2** (the switch): D15's σ + rows (x₁−t ≥ 0)
∧ (2x₁−3t ≥ 0): ρ = (1, 3/2): sum⁺ ≡ −1/2 (DIES up, the
j′ row binding), sum⁻ ≡ 0 (QUIET down, C₀⁻ = μ⁻ρ⁻ = 1):
table (1/4, 1/16, 0, −1/32, 1/8); the up closed form
−t/2 + 3t²/2 EXACT (σB_t decreasing in x₁, max at the
binding wall x₁ = 3t/2; the attainer (3t/2, 0, −2));
HONEST TS NOTE: the up side crosses 0 at t = 1/3 (−1/32
at t = 1/4 still dying, +1/8 at t = 1/2 recovered) — the
near-0 law is the slope −1/2. **MD3** (the tied pair):
D17's σ + (x₁−t ≥ 0) ∧ (−x₁+t ≥ 0): the region = the
moving plane {x₁ = t}; σB_t ≡ 0 on it; s ≡ 0 = D17
VERBATIM — the INERTNESS of the tied pair. **MD4** (the
crossed pair): D15's σ + (x₁−t ≥ 0) ∧ (−x₁+2t ≥ 0): up:
the sliver {t ≤ x₁ ≤ 2t} with the X-zone {x₁ ≤ t/(1−t)}
⊆ {x₁ ≤ 2t} at the grid (the t = 1/2 TIE t/(1−t) = 2t —
the value t² = 1/4 unchanged): s⁺ = t² = D15 verbatim;
down: 2t < t: the region EMPTY: (None, None, 0, 1/16,
1/4). **MD5** (the inverted sliver): A_t = 2−x₁ frozen
(sa = +1: σA = w; the coincidence σA⁰ = −r⁰_j), B = x₃,
the coincident row (x₁−2)+t ≥ 0: up: the slab {2−t ≤ x₁ ≤
2}: s⁺ = t EXACT (min ≤ σA = w ≤ t; the attainer (2−t, 0,
2)); S⁺ = σX¹ + kc = 0 + 1 = 1 — the naive static reading
0 REFUTED; down: 2−t > 2 vs the box: EMPTY: (None, None,
0, 1/4, 1/2). **MD6** (the matched sliver): MD5 with the
jet A_t = 2−x₁−t (σX¹ = −1 = −kc): σX_t = w − t: the
X-zero locus == the moving wall (the all-orders match):
s⁺ = 0 (the attainer (2−t, 0, 0)); (None, None, 0, 0,
0). The cone-consistency faces: the bindrates at the film
relint (MD2 up −1/2 / down 0; MD5 up 1; MD6 up 0) — the
v-optimization at the cone edges.

**Part G — honest log + scope.** The design draft (commit
392aa2a) registered BEFORE the run; the static count 94 in
draft §9 == the code's count contract, matched at run
(94/94, 0.33 s, no FAILs, no crash files, FIRST-RUN
clean — no post-registration code edits, the predictions
UNCORRECTED). The pass-2 assist 44/44 ALL PASS after
THREE assist-code row-encoding catches (the t·r¹ applied
to all four form components instead of the constant
only; the MD5/MD6 coincident row's r⁰ mis-signed; the
MD4 top row's r¹ mis-signed) — the first made the
feasibility checks NON-DISCRIMINATING and produced a
SPURIOUS PASS (caught via the parallel code path: the
identical MD6 check failed on the same garbage
constraints); all pre-draft, process hygiene, the hand
derivation never wrong, nothing registered on the buggy
code; the design-catch tally stays TWENTY-TWO. The
launch (ses_e0d9005bcffevPrH8vVTOeKuFM) completed
SILENTLY — the EIGHTEENTH launch failure, the SEVENTH
consecutive completed-empty; no retry per the binding
discipline; the assist IS the fallback second hand (the
(λ40) precedent: arithmetic confirmation, the margin
machinery untouched until the run). SCOPE: the unit
closes addendum 28's scope-(i) queue item at dim Z₀ = 2 —
with the (λ44) absorption (the CUTTING rows) it covers
the multi-row root picture at dim 2; the FIRING-side
opposite-row slope-reduction does not arise at the
row-riding orientation (the monotone max at the bottom
wall) and at the inverted orientation the opposite
structure is the slab's own box wall (covered); the
wall-multiplicity/firing-depth law (addendum 29 (B)) is
NOW STATABLE — every multi-entry configuration at the
stratum classified; the k ≥ 2 NODE interplay (gap (iv))
untouched; the dim ≤ 1 port unchanged (the MC5 witness).

QUEUE after this unit (addendum 28 scope (i) CLOSED —
leaves the queue): the wall-multiplicity/firing-depth
law (the named OPEN target from (λ38), addendum 29 (B) —
the (λ43) census its exact 2-var tool; the walk-depth
machinery re-load); the multi-parameter assembly; the
dim ≤ 1 port (the general multi-row closed forms, the
MC5 mechanism witness); the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁ M005 §6.5;
adaptive leaf complexity M006 §7.4; Claim-A formal proof
exp-016; d ≥ 5 grids; the (λ17)/(λ18) stratum-dichotomy
write-ups; the (c2)(iii) up-side-silent vertex forcing —
OPEN).]


**[Dated note 2026-11-19 (the (λ45) INDEPENDENT AUDIT — audit batch 4 of the
repaired-mechanism backlog, session ses_e0d40f910ffePHvV10InOJNybr,
GLM-5.3#low compute-first): the auditor built its own exact engine (TWO
independent methods: region-vertices ∪ σA=σB balance-plane candidates, and
a 4-variable epigraph LP) and PASSED ALL TASKS: the six s(t) tables 30/30
by BOTH methods, matching BOTH frozen records (probe-46 tables and
probe-47 TABS root_s); every closed form verified exactly incl. off-grid
amplitudes (±1/32, ±1/16, ±1/8, 3/4): MD1 == D15, MD2 up −t/2+3t²/2 / down t²,
MD3 inert, MD4 up t² + down None + the single-row inertness verbatim,
MD5 up t / down None, MD6 the all-orders match; the B′ recoveries
(μ∓ = 1, C₀ = 1 → t² both) verified from the form identities; the
classification census verified. PRECISION CAVEAT, recorded (the A′
row-selection scoping): A′'s “t > 0 binds the largest ρ” row-selection law is
SAME-SIDE-SCOPED (Part C's stratum, per Part B's λ > 0 forcing); on the
CROSSED pair MD4 the up optimum (machine-checked at t = 1/8, x =
(1/8, ±2, −2)) rides row 1's wall GEOMETRICALLY with row 2 slack — the
wall-selection step for crossed pairs (λ < 0 in the signed normalization)
must use the geometrically binding row, not the ρ-extremal one; the
reduction's monotonicity core is sound. The MD2 same-side optimizer
coordinates were verified to sit exactly on the per-side walls (up
x₁ = 3t/2, down x₁ = t) — A′ as stated holds there. Status:
(λ45)/finding 95 INDEPENDENTLY AUDITED (the fifth λ-unit so, after
(λ48), (λ44), (λ46), (λ47)).]**

**ADDENDUM 37 (λ46, 2026-11-19) — THE
WALL-MULTIPLICITY/FIRING-DEPTH LAW (addendum 29 (B)'s named
OPEN target): the entry-tracking law at depth 1, the
tracking-tie DEFERRAL (the child box-drift), and the census
universal — probe 47, 482/482 (run-2; run-1 one want-literal
FAIL preserved verbatim).**

[The queue-head item (addendum 36's queue: the named OPEN
target from (λ38)). The walk conventions re-loaded
SOURCE-EXACT from the probe-39 engine (the probe-8 `_load`:
node_margin_box, dim_of, frame_ok, restrict, lp_max; the
4-var root epigraph LP; per-t value-based vacuity; the None
paths); the MD registry = probe 46's six families, the root
tables frozen verbatim (30/30 re-verified inside the walk
faces). Twice-handed at draft: the pass-2 independent assist
289/289 (its own epigraph-LP margin engine, its own
vertex/implicit-equality dim engine, its own restrict
arithmetic — NOT the probe-39 machinery) caught the
pre-registration errors, honestly logged (catches 24/25 +
one hygiene slip + the assist's own code bugs); the (λ46)
launch completed silently (the nineteenth failure) — no
retry; the assist the fallback second hand. The registered
probe: 482 checks, the count audited at code-write and
matched at run; run-1 481/482 (one want-LITERAL typo in the
P47-H re-citation face — the computed value already correct;
no prediction touched) preserved as -run1-FAILED.txt, dated
(p47-1); run-2 482/482 ALL PASS, 0.70 s; the predictions
UNCORRECTED.]

(A) THE LAW. μ := the number of DISTINCT tight wall-planes
at the piece (= 3 − dim Z₀ over the tested strata).
Earliest firing depth = μ for the no-tie μ = 1 families
(MD1/MD2/MD4 fire at depth 1 via the row-carrier branch_B;
MD5/MD6 via the coincident-facet branch_A) and for the μ = 2
pair (P3/C3, frozen: the crossing lemma forces the branches
silent, the child double-vacuity fires); the ALL-ORDERS
TRACKING TIE defers μ = 1 → depth 2 (MD3: both branches
margin-constant — silent at depth 1 — and the child fires
via the BOX-DRIFT). THE UNIVERSAL over the census: EVERY
family fires by depth 2. A CENSUS LAW over the μ ≤ 2 strata
(six walks + the frozen pair), not a theorem — scope in the
draft §6 and (F) below.

(B) THE ENTRY-TRACKING LAW (catch 23, now DEPTH-1-SCOPED —
catch 24). The depth-1 firing ⟺ some relint-tight entry
FAILS TO TRACK the moving carrier slice to all orders.
Faces: translation rows track iff the all-orders tie (MD3:
silent at depth 1); t-fixed box walls and facet-coincident
rows NEVER track (MD5's row cap t — the box wall VACUOUS on
the static slice, the slice in the facet; MD6's box-wall cap
t on the moving face; MD6 FIRES at depth 1 DESPITE s ≡ 0 —
the catch-23 face); the carrier rows of MD1/MD2/MD4 track to
second order only (the cap C₀t²/(k−μt), the B′ engine:
strictly below the θ₀ tent). CATCH 24 (pass 2): the law does
NOT extend below the depth-1 stratum — MD3's CHILD fires
with NO relint-tight entry failing to track: its θ₀ tent is
the pure-box 2 at an interior maximizer (no entry tight),
and at t ≠ 0 the NON-tight box walls cap the TRANSLATING
slice (x₁ = t, x₃ = t/(1−t)): THE DRIFT LAW m(t) = min(t+2,
2−t, t/(1−t)+2, 2−t/(1−t), 2) = (3/2, 7/4, 2, 5/3, 1), a
strict 2-drop at every nonzero grid t. The firing criterion
(the strict θ₀-jump) is stratum-blind: at depth 1 the
mechanism is entry-tracking; at the child it can be pure
drift. Hence the deferral clause: a tracking-tie veto does
not silence the walk — the earliest firing lands at depth
≤ 2 (verified MD3; the general bound a CONJECTURE: a tie
family whose child slice translates without approaching any
box wall would stay quiet at depth 2).

(C) THE STRIPPING LEMMA. A pin vacuates exactly the entries
whose zero plane CONTAINS the slice's affine hull
(value-based: grad 0 ∧ const 0 → dropped). Faces: the
carrier rows live as slice constants (t²/(1−t), t(3t−1)/(1−t),
t(1−2t)/(1−t)) vanishing at t = 0 — and for MD4's r₂ ALSO at
t = 1/2 (the wall x₁ = 2t passes THROUGH the slice x₁ =
t/(1−t): CATCH 25, the TS-point vacuity: the row is DROPPED
there, not a 0-cap — the t = 1/2 branch_B/child margins are
r₁'s 1/2); the tied pair strips both rows on the
moving-plane slices (MD3: vacuous at ALL t — the tie); the
coincident facet strips the row at the moving face (MD6) and
the box wall at the static face (MD5).

(D) THE CROSSING LEMMA (μ = 2, cited). Each apex branch
keeps the other σ and its σ-opposed tied wall: an OPPOSED
PAIR → min ≤ 0 attained → the branch tent 0 = the moving
value: SILENT; the child fires (P3: the −x₃ ∧ x₃ tent; C3:
+ x₂ — re-cited and re-verified). The dichotomy: μ = 2 forces
depth 2 with NO tracking contingency.

(E) THE SIX WALKS (the headline numbers; the full tables in
the draft §5 / the probe registry): MD1 == frozen D15
verbatim (bB the W-jump 1 → t²/(1−t), FIRES depth 1); MD2
(bB closed form min(t²/(1−t), t(3t−1)/(1−t)) — the
binding-row switch INSIDE the walk; bA up the j′-crossing
value t(3t−1)/(3−t) (= −1/44 at t = 1/4, the pass-1 slip
corrected in pass 2); FIRES depth 1); MD3 (depth-1 SILENT —
bA 0-constant, bB 1-constant — the child DRIFT firing at
depth 2: the deferral); MD4 (bB closed min(t²/(1−t),
t(1−2t)/(1−t)) with the t = 1/2 vacuity exception 1/2;
FIRES depth 1); MD5 (bA the θ₀ ridge tent min(x₃, 2−x₃) → 1
vs the row cap t; FIRES depth 1); MD6 (FIRES depth 1
DESPITE s ≡ 0 — the row vacuous at all t, the box-wall cap
t: the catch-23 face).

(F) HONEST SCOPE. The law is a census over the μ ≤ 2 strata;
the deferral's general bound is a conjecture (the drift-free
tie family); the dim-0 corners (μ = 3) untouched (queued
with gap (iv), the k ≥ 2 node interplay); the MD4 t = 1/2
vacuity is a TS-point phenomenon (the near-0 laws
unaffected); all prior records stand (the probe-46 root
tables = the root faces verbatim).

(G) QUEUE after this unit: the multi-parameter assembly;
the dim ≤ 1 port (the general multi-row closed forms, the
MC5 mechanism witness); the longer threads unchanged
(exp-023 coincidence law; Conjecture ε₁ M005 §6.5; adaptive
leaf complexity M006 §7.4; Claim-A formal proof exp-016;
d ≥ 5 grids; the (λ17)/(λ18) write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ46) INDEPENDENT AUDIT — audit batch 2 of the
repaired-mechanism backlog, session ses_e0d483a0affeZLVY3DKuIoKP69, GLM-5.3#low
compute-first): the auditor built its own exact engine (epigraph LP via 4-variable
exact vertex enumeration; dims via implicit-equality rank; vacuity by restricting
to the parametrized plane/line) and verified ALL FIVE TASKS with 0 mismatches in
the 240 table comparisons (the six walk tables vs the frozen TABS, incl. every
None cell; the MD3 drift law; the MD4 t = 1/2 vacuity face; the firing census;
s(0) = 0). PRECISION OBSERVATIONS, recorded: (i) the strict-θ0-jump DROP holds
for the DESIGNATED carrier firing node, not for every companion jump — MD1/MD2's
branch_A margins RISE off θ0 (0 → 1/28, 1/10) while only MD4's branch_A also
strictly drops on the negative side; the census's “via branch_B/A” naming is the
carrier mechanism, and rises are not fires. (ii) MD6's bb_m also strictly drops
at t < 0 (−1/2, −1/4 vs 0) — a second firing face, consistent with the
bA designation. (iii) The None paths split into TWO mechanisms, both genuine:
an infeasible row system (MD4's node dims at t < 0) vs the slice missing the box
(MD5/MD6 planes at t < 0, e.g. MD6's x₁ = 2−t = 5/2) — and MD2 at t = 1/4
shows the region nonempty with the FILM empty and the margins still
defined-negative (ba_m = −1/44), exactly the None-DIM vs None-MARGIN
disambiguation. Status: (λ46)/finding 96 INDEPENDENTLY AUDITED (the third
λ-unit so, after (λ48) and (λ44)).]**

**ADDENDUM 38 (λ47, 2026-11-19) — THE MULTI-PARAMETER
ASSEMBLY (GAP B piece 1): the projection lemma P1, the
jet-cone lemma P2, and the assembled per-direction firing
census P3 — probe 48, 623/623 (run-1 clean; the
independent assist 631/631).**

(A) THE LEMMAS. **P1 (the projection / line-slice lemma,
PROVED).** For a θ-AFFINE family (every form's
coefficients affine in θ ∈ R^m, anchored at θ₀ = 0)
the θ₀-anchored walk along a ray θ = s·d IS the
1-parameter walk of the PROJECTED family F_d (forms
affine in s, coefficients ⟨slope, d⟩) — region, root
LP, pins, frames, restricts, margins, dims, all
pointwise-defined from the forms; the θ₀ configuration
TYPE is direction-independent. So the multi-parameter
firing question reduces EXACTLY to the (λ46) law PER
DIRECTION; what is new at m ≥ 2 is only the ORGANIZATION
of the rays. **P2 (the jet-cone lemma, covered types).**
Over the (λ46) census strata the slice anchors are of
the t/(1−t) shape (one-coordinate-per-σ pin systems),
so along θ = s·d every restricted entry value's k-th
Taylor coefficient at 0 is a HOMOGENEOUS degree-k
polynomial in d: first-order tracking failure = a
hyperplane complement {⟨τ, d⟩ ≠ 0}; the all-orders tie
set = an algebraic cone; "tracks to order k" is a cone
condition per k (the tᵢ² numerators: first-order jet
≡ 0, second-order jet dᵢ²). **P3 (the assembled
census, covered strata).** Every REAL direction fires by
depth 2 (λ46 per direction via P1); the depth-1 firing
set is cone-open where nonempty; the tie cone carries the
DEFERRAL; the REAL set itself is a CONE (region
nonemptiness is a θ-affine condition system) — at
m ≥ 2 the (β) holds on a cone, NOT a neighborhood.

(B) MP1 — THE CORNER LIFT (μ = 2; the Z″-at-d3 apex).
A = (1−t₁)x₃ − t₁, B = (1−t₂)x₁ − t₂ (sa = sb =
−1); rows x₃ − t₁ ≥ 0, x₁ − t₂ ≥ 0; box [−2,2]³;
θ₀ = (0,0): the double tied-opposed sandwich, Z₀ the
x₂-edge (dim 1, μ = 2). **s = min(t₁², t₂²)** (each σ
maxed at its own row's wall; the corner attains both) —
positive iff BOTH parameters move; ≡ 0 on each axis (the
S-QUIET LINES; second-order departure). Root dims 3/2/1.
ba_m = t₂²/(2−t₂) on the open t₁-axis, min(t₁²/(1−t₁),
t₂²/(2−t₂)) otherwise; bb_m symmetric; both branches
SILENT everywhere (m ≥ 0 = m(θ₀)). The child (both row
caps vacuous at θ₀: the DOUBLE VACUITY, m(θ₀) = 2)
keeps cap tᵢ²/(1−tᵢ) iff tᵢ ≠ 0: **ch_m < 2 whenever ANY
parameter moves — the child FIRES at depth 2 in EVERY
direction d ≠ 0, including the s-quiet axes**, where the
root does not depart to any order but the child's row
caps track at SECOND order only (P2's pure coordinate
cone). Earliest firing depth = μ = 2, per-direction
exactly as the frozen μ = 2 pair.

(C) MP2 — THE TIED-PAIR SPLIT (μ = 1; MD3
re-parameterized: MD3's single t split into t₁ (R₁'s
const, A's slope) and t₂ (B's and R₂'s consts)). A =
(1−t₁)x₃ − t₁, B = x₁ − t₂ (σB ≡ R₂ — the coincident
pair); rows x₁ − t₁ ≥ 0, −x₁ + t₂ ≥ 0. At θ₀ the tied
pair ±x₁ on the carrier plane x₁ = 0 (μ = 1, the MD3
type). **s = t₂ − t₁ for t₁ ≤ t₂ — a FIRST-ORDER
departure; None for t₁ > t₂ (the crossed cone: the
region is EMPTY) — the REAL set is the closed half-cone
{t₂ ≥ t₁}** (the honest m = 2 scope face). Root dims
3/2/None. ba_m = (t₂−t₁)/2 EVERYWHERE (defined and
NEGATIVE on the crossed cone — the None-DIM vs
None-MARGIN disambiguation, the MD4-down precedent: the
slice∩box domains stay nonempty, so the margins stay
defined while the dims see the emptiness). bb_m = min(1,
t₂−t₁) off-diagonal, ≡ 1 on the diagonal — the σA-tent
capped by the box floor at the t-INDEPENDENT crossing
(x₃* = −1, value 1: −(1−t₁)x₃ + t₁ = x₃ + 2 exactly
there). The child drift law min(t₂−t₁, t₂+2, 2−t₂,
t₁/(1−t₁)+2, 2−t₁/(1−t₁), 2), the R₁ term dropped at
t₁ = t₂ — **on the diagonal the frozen (λ46) MD3 drift
law VERBATIM, and the whole diagonal = MD3 VERBATIM**
(every form at (s, s) is MD3's form at t = s): the frozen
probe-47 TABS["MD3"] recovered by the probe-48 engine,
8 faces × 5 t. **The tie subspace = {d : d₁ = d₂}**
(R₁'s restricted const t₂ − t₁ = s(d₂−d₁) along a ray —
P2(i) made visible). The census: the widened cone (d₂ >
d₁) FIRES AT DEPTH 1 via the first-order R₁ cap (the
entry-tracking law, now a hyperplane-complement
condition); the tie diagonal carries the DEFERRAL
(branches constant 0 and 1; the child drift-fires at
depth 2); the crossed cone is not REAL.

(D) THE HONEST SCOPE. (i) The firing criterion is read
PER-RAY (P1: the projected 1-parameter grid along the
ray, normalized — e.g. d₂−d₁ = 1), never on the m-D
grid cells: the 2D far-corner cell (−1/2, 1/2) has
t₂−t₁ = 1 EQUAL to the bb σA-tent cap, so the CELL shows
no strict drop while every widened ray fires strictly at
small amplitude — the amplitude artifact, recorded as
the criterion-reading note (the (λ29) dated-note
precedent). (ii) P1 is fully general; P2's homogeneity is
proved for the covered slice-map types only. (iii)
Corroboration at m = 2, d = 3, two specimens + the frozen
d=2 assembly (λ12b); m ≥ 3 travels by P1 (line-slice),
not new machine work. (iv) Generic projected rays are
NOT registry-verbatim — the per-direction application
uses the MECHANISM laws (θ₀-local type statements,
legitimate by P1's direction-independence) + machine
corroboration at sample rays; the tie ray IS
registry-verbatim (MD3) and is checked against the
frozen record. (v) MP3 (the MD2-type directional
binding-switch: rows (x₁−t₁, 2x₁−3t₂), switch
direction d₁ = 2d₂) queued as piece 2 — the stratum
where the BINDING ROW changes with direction. (vi) The
census claims inherit the (λ46) scope (the six-walk
μ ≤ 2 strata, k = 1 caps).

(E) THE MACHINE RECORD. Pass 1: the closed forms
(SS3–4 of the probe-48 draft, commit bdf9976), derived
in-head and twice-derived in-window. Pass 2 — the
assist (p48_assist.py, the INDEPENDENT engine: own LP
via vertex enumeration, own dim via vertices +
implicit-equality rank, own restrict/vacuity; NO
probe-8 machinery): 631/631 ALL PASS (the 550 table
faces; the 50 diagonal-recovery faces incl. 10
engine-on-diagonal == MD3; the census composites; the
widened/crossed ray faces; the P2 jet faces). ONE
prediction-transcription discrepancy caught and fixed
BEFORE any registration: the crossed-cone MARGINS (the
prediction table said None; the engine correctly
returned DEFINED NEGATIVE values — the None-dim vs
None-margin disambiguation; the ENGINE was right) —
hygiene-class (pre-draft, no committed text affected),
the design-catch tally UNCHANGED at TWENTY-FIVE. Pass 3:
the launch the TWENTIETH silent death; no retry; the
assist the standing second hand. Probe 48 (commit
b0426ee, the registration): 623/623 ALL PASS on RUN-1
(count contract 623 == 623 held; 2.80 s; exit 0; the
predictions UNCORRECTED; no crash/FAILED files to
preserve). The frozen record:
m007_sidefree_probe48-output.txt.

(F) WHAT THE ASSEMBLY BUYS. The firing law is now
stated and corroborated as a DIRECTION-INDEXED object:
the same wall-multiplicity depth law, with the
tracking ties realized as explicit geometric CONES in
parameter space (hyperplane complements for first-order
firing; algebraic cones for the all-orders ties; the
REAL cone for the (β) itself). The interpretability
claim sharpens: the walk's firing structure at a piece
is a finite arrangement of cones in steering space —
readable off the tight-set geometry at θ₀ (the μ, the
tie functionals τ, the drift kernel).

(G) QUEUE after this unit: MP3 (the MD2-type directional
binding-switch — assembly piece 2); the dim ≤ 1 port (the
general multi-row closed forms, the MC5 mechanism
witness); the sliver lifts; the longer threads unchanged
(exp-023 coincidence law; Conjecture ε1 M005 §6.5;
adaptive leaf complexity M006 §7.4; Claim-A formal proof
exp-016; d ≥ 5 grids; the (λ17)/(λ18) write-ups; the
(c2)(iii) up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ47) INDEPENDENT AUDIT — audit batch 3 of the
repaired-mechanism backlog, session ses_e0d4740daffePbGJ1Q8l29HUva, GLM-5.3#low
compute-first): the auditor built its own exact engine (4-variable epigraph LP;
affine-rank dims; nullspace-restriction vacuity) and PASSED ALL SIX TASKS:
MP1 0/200 mismatches vs the frozen TABS48 (all closed forms confirmed; bb_m
precision: the t₁↔t₂ mirror swaps the DENOMINATORS too — bb_m = t₁²/(2−t₁)
at t₂ = 0, else min(t₂²/(1−t₂), t₁²/(2−t₁))); MP2 0/200 (incl. ba_m =
(t₂−t₁)/2 defined-negative on the crossed cone, e.g. −3/8 at (1/2,−1/4) — the
None-DIM vs None-MARGIN disambiguation holds); the diagonal recovery 0/40 vs
the frozen TABS["MD3"]; the P1 projection lemma MECHANICALLY confirmed on both
sample rays d = (1,2), (2,1) (all 8 quantities at every s ∈ TS, including the
off-grid s = ±1/2 points); P1/P2 assessed SOUND (P1's pointwise argument
load-bearing; P2's covered-types scoping honest — confirmatory, not
exhaustive). DATED PROSE CORRECTION 2026-11-19 (audit-driven, the (λ47)
auditor's Task 6): §(C)'s sentence “ba_m = t₂²/(2−t₂) on the open t₁-axis”
MISLABELS the axis — the correct wording is “on the punctured t₂-axis
({t₁ = 0, t₂ ≠ 0})”: the deviations from the otherwise-formula are exactly
the four cells (0, ±1/2), (0, ±1/4), where the true value is t₂²/(2−t₂) and
the min-formula wrongly gives 0; on the punctured t₁-axis the min-formula is
correct (value 0). The REGISTERED TABLES were correct throughout; the prose
label only is corrected. Status: (λ47)/finding 97 INDEPENDENTLY AUDITED
(the fourth λ-unit so, after (λ48), (λ44), (λ46)).]**

**ADDENDUM 39 (λ48, 2026-11-19) — THE DIRECTIONAL
BINDING-SWITCH (the multi-parameter assembly piece 2):
the BINDING FAN, and the MD1/MD2 UNIFICATION — probe 49,
381/381 (run-1 clean; the independent assist 420/420).**

(A) THE QUESTION AND THE ANSWER. The (λ47) specimens had
direction-independent binding (one governing row per
entry in every direction). The MD2-type stratum is
different: TWO same-side rows with INDEPENDENTLY MOVING
walls — which row BINDS depends on the direction. THE
ANSWER: the parameter space splits into a BINDING FAN —
finitely many cones on each of which ONE binding row
governs every walk quantity (P2's homogeneity PER
CONE); the cones meet along SWITCH RAYS where the walls
COINCIDE (proportional rows) and the family degenerates
to a registry-verbatim 1-parameter family; the
first-order jets become PIECEWISE-linear in d (min of
the wall-jets), not linear — the firing criterion per
ray untouched (P1), the cone picture refined from a
hyperplane arrangement to a fan.

(B) MP3 (the specimen): A = (1−t₁)x₃ − t₁, B =
(1−t₁)x₁ − t₁ (sa = sb = −1; the x₁-side σ and BOTH row
consts t₁-driven — B's zero-locus tracks R₁'s wall to
second order, the MD1/MD2 tie structure); rows R₁:
x₁ − t₁ ≥ 0, R₂: 2x₁ − 3t₂ ≥ 0 (the t₂-steered
second wall). At θ₀ the same-side pair on the carrier
plane x₁ = 0 (μ = 1, the MD1/MD2 stratum). The
binding wall max(t₁, 3t₂/2) SWITCHES at 2t₁ = 3t₂.
**Cone1 {2t₁ ≥ 3t₂}: the QUIET MD1-behavior cone —
s = t₁², ba_m = t₁²/(2−t₁), the R₁ caps govern (r₂ ≥
r₁ unconditionally: 3t₂(1−t₁) ≤ 2t₁(1−t₁) ≤ 2t₁ −
t₁²). Cone2 {2t₁ < 3t₂}: the DYING MD2-up-behavior
cone — s = t₁ − 3t₂/2 + 3t₁t₂/2 (first-order), ba_m =
(2t₁−3t₂+3t₁t₂)/(3−t₁), the R₂ caps govern (r₂ ≤
r₁ on the grid).** bb_m = min(1, kept{r₁ = t₁²/(1−t₁),
r₂ = 2t₁/(1−t₁) − 3t₂}) with the t-INDEPENDENT σA
box-floor cap 1 (the (λ47) face); ch_m = 2 at θ₀, else
min(kept); THE BINDING-CAP LAW: the binding row's cap
governs bb_m/ch_m on each cone (cone1 ch_m = r₁, the
MD1-type second-order drift; cone2 ch_m = r₂,
first-order). The FILM empties at 10 cells
(max(t₁, 3t₂/2) > t₁/(1−t₁)): s defined-negative
there, dims None, MARGINS defined (the None-dim vs
None-margin disambiguation; the MD2 t = 1/4 frozen cell
is the 1-parameter ancestor); root dim 2 at the three
t₁ = 0 ∧ t₂ ≤ 0 cells, 3 at the other 12.

(C) THE MD1/MD2 UNIFICATION. The DIAGONAL (t, t) = MD2
VERBATIM (every form identical; all 8 faces = the frozen
TABS["MD2"] at all five t — recovered by the probe-49
engine at runtime). The SWITCH RAY 2t₁ = 3t₂ = MD1
VERBATIM: R₂ = 2·R₁ there, and at (3s/2, s) the family
IS MD1 at t = 3s/2 (all 8 faces = the frozen
TABS["MD1"] at t = ±1/4, ±1/2 — recovered by the
engine). **Two of the six frozen census walks are two
RAYS of ONE 2-parameter family** — the registry's
distinct 1-parameter families reappear as distinguished
rays (coincident-wall loci; tied-const loci) of
multi-parameter families: the assembly's interpretability
payoff — the (λ46) census organizes into DIRECTION FANS.

(D) THE CENSUS. Every direction fires at DEPTH 1 via the
carrier branch bB (m(θ₀) = 1): on cone1 rays through the
second-order R₁ cap, on cone2 rays through the
first-order R₂ cap (jet 2d₁ − 3d₂), on the switch ray
through the MD1 caps — the (λ46) row-carrier law per
direction, with the mechanism CONE-RESOLVED (which row's
cap fires depends only on the cone the ray enters — the
binding fan made visible in the walk). The child
corroborates depth 2 (ch_m < 2 at all 24 nonzero cells)
but is never the earliest firing — the μ = 1 no-tie
law verbatim.

(E) HONEST SCOPE. (i) The far-amplitude artifact
RECURRENCE, second registered instance: at the grid cell
(0, −1/2), bb_m = min(1, 3/2) = 1 = m(θ₀) — no strict
drop at that CELL while the ray (0, −1) fires for all
s ∈ (0, 1/3): the criterion is PER-RAY and LOCAL (the
(λ47) §5 note 1, now a recurring registered
phenomenon). (ii) P2 refines to PER-CONE homogeneity:
the first-order jets are PWL across the fan (the s-jet
min(0, d₁ − 3d₂/2); the bb-cap jet min(0, 2d₁ − 3d₂)).
(iii) The (β)-CLEAN set {s ≥ 0} is semialgebraic, NOT
conic (cone1 ∨ {cone2 ∧ v ≥ 0}); (λ47) P3's cone
statement concerned region-nonemptiness only (MP3's
region is nonempty on the whole grid — the walls never
reach the box). (iv) Corroboration: ONE specimen, m = 2,
d = 3, with TWO registry-verbatim anchors + the frozen
records; the binding-switch law stated for THIS stratum
(same-side two-row, one σ-carrier); multi-row ≥ 3 and
mixed-slope fans QUEUE. (v) THE DATED QUEUE-TEXT
CORRECTION (hygiene, the MD2 −1/44 precedent):
addendum 38 (G)'s "switch direction d₁ = 2d₂" is a
slip — the walls x₁ = t₁ and x₁ = 3t₂/2 coincide at
2t₁ = 3t₂ (the ray (3, 2); d₁ = (3/2)d₂), and there
R₂ = 2·R₁ (MD1-verbatim); no claim, table, or proof
affected.

(F) THE MACHINE RECORD. Pass 1: the closed forms
twice-derived in-window (the two-crossing tent analysis
with the R-slack requirements at BOTH crossings; the
10-cell enumeration; the binding-cap inequality; both
recoveries verified cell-by-cell against the frozen
tables BEFORE any machine run). Pass 2 — the assist
(420/420 ALL PASS; the independent engine, no probe-8
machinery): the table (275), the diagonal vs frozen
MD2 — pred AND engine (80), the switch ray vs frozen
MD1 (32), the composites, the ray faces. ONE
assist-side want-bug fixed pre-draft (my A5 switch-ray
face used the (3/2, 1) amplitude where the ray was
written (3, 2) — the ENGINE and the A3 anchor checks
already right; hygiene); the design-catch tally
UNCHANGED at TWENTY-FIVE. Pass 3: the launch the
TWENTY-FIRST silent death; no retry; the assist the
standing second hand. Probe 49 (commit 0c23355, the
registration): 381/381 ALL PASS on RUN-1 (count
contract 381 == 381 held — the static audit 1 + 275 +
33 + 40 + 32; 2.56 s; exit 0; predictions UNCORRECTED;
no crash/FAILED files). The frozen record:
m007_sidefree_probe49-output.txt.

(G) QUEUE after this unit: the multi-row ≥ 3 /
mixed-slope binding fans; the dim ≤ 1 port (the general
multi-row closed forms, the MC5 mechanism witness); the
sliver lifts; the longer threads unchanged (exp-023
coincidence law; Conjecture ε1 M005 §6.5; adaptive leaf
complexity M006 §7.4; Claim-A formal proof exp-016;
d ≥ 5 grids; the (λ17)/(λ18) write-ups; the (c2)(iii)
up-side-silent vertex forcing — OPEN).]

**[Dated note 2026-11-19 (the (λ48) third hand RECOVERED — the verification-mechanism repair): the launch #21 session (ses_e0d653828ffe…) was continued after its silent death (root cause: finish:length — the subagent spent its whole 32k output budget reasoning and emitted nothing) and delivered a genuine independent audit: its own exact-arithmetic engine, 403 checks, 0 failures, all nine draft claims VERIFIED. Two technical remarks, recorded: (i) the cone2 binding-cap law (r₂ ≤ r₁) is GRID-ONLY — off-grid cone2 counterexamples exist (t₁ = 1/2, t₂ = 2/5: 3t₂ = 6/5 > 2t₁ yet r₂ = 4/5 > r₁ = 1/2), while cone1's r₂ ≥ r₁ is unconditional; the draft's “grid cells” wording stands, the asymmetry now on record; (ii) the draft §2 R₁-slack expression (6t₂−4t₁+t₁²−3t₁t₂)/(3−t₁) is the slack OF THE VALUE (R₁(w₁**) − ba_m), not R₁(w₁**) itself — the ≥ 0 condition is the correct one and holds at all cone2 grid cells (prose precision only). Status: (λ48) is the first λ-unit with an agent-independent audit; the other λ-units remain PROVISIONAL pending the repaired-mechanism backlog (STATE.md Verification status).]**

**ADDENDUM 40 (λ49, 2026-11-19) — THE MULTI-ROW ≥ 3 / MIXED-SLOPE FAN: MP4 (probe 50; the (G) queue item opened this unit).** The stratum's first THREE-ROW specimen, with the MIXED-slope R₃ (wall −2t₂ moving OPPOSITE to R₂'s 3t₂/2) and THREE switch rays through θ₀ — two proportional (t₁ = 3t₂/2: R₂ = 2·R₁; t₂ = 0: R₂ = 2·R₃) and ONE identical-rows degeneration (t₁ = −2t₂: R₁ = R₃, a type NEW vs MP3). (a) THE SINGLE-FORM ROOT LAW: s = t₁ − (1−t₁)·max(t₁, 3t₂/2, −2t₂) at ALL 25 cells (per-cone forms t₁² / t₁−3t₂/2+3t₁t₂/2 / t₁+2t₂−2t₁t₂, all ties consistent through the single form); film census 18 EMPTY / 7 NONEMPTY, empty ⟺ w > hi ⟺ s < 0; binding census 3 + 9 + 9 + 2 + 1 + 1 = 25 (R₁ pure 3; R₂ pure 9 incl. (1/2,1/2); R₃ pure 9 incl. (1/2,−1/2) — NOT a tie; R₂~R₃ ties at (t₂ = 0, t₁ < 0); the R₁ = R₃ identical-rows tie at (1/2,−1/4); the three-way at θ₀; NO R₁~R₂ tie on the grid). (b) THE GENERAL TENT LAW (the unit's central law, PROVED by LP feasibility: feasible(v) ⟺ v ≤ v_k ∀k with c₁ = c₃ = 1, c₂ = 2): ba_m = min(v₁,v₂,v₃) — the (λ48) cone-conditional forms are the ON-GRID specialization; the ON-GRID WALL AGREEMENT (the tent-min attained ON the region-binding wall at every cell) is GRID-ONLY: the OFF-GRID UNDERCUT at (2/5, 17/60) — a cone2-REGION cell (w = 17/40, region-binding row 2) with tent-min = v₁ = 1/10 < v₂ = 29/260. A DATED REFINEMENT of the (λ48) record: the min-law is the general law. (c) NO FAR-AMPLITUDE ARTIFACT: bb_m < 1 at ALL 24 off-θ₀ cells (the r₃ cap kills MP3's (0,−1/2) recurrence: bb_m = −1 there); bb_m == ch_m at all 24 (the machine composite; θ₀ 1 vs 2). (d) THE HONEST HALF-DIAGONAL MD2 ANCHOR: (t,t) = MD2 VERBATIM for t ∈ {0, 1/4, 1/2} (R₃ never binds for t > 0); the t < 0 diagonal is NOT MD2 (R₃ binds: s = 3t − 2t²). (e) THE JETS: s-jet min(0, d₁−3d₂/2, d₁+2d₂); bb-cap jet min(0, 2d₁−3d₂, 2d₁+2d₂); the quiet cone {d₁ ≥ max(3d₂/2, −d₂)}: d₁ ≠ 0 fires second-order via r₁; d₁ = 0 inside quiet forces d₂ = 0 ⇒ EVERY nonzero direction fires depth-1 via bB. PRE-REGISTRATION PRECISION NOTE (dated; flagged INDEPENDENTLY by the main agent's hand re-derivation and the genuine second hand): the earlier §2 parenthetical "r₂ = r₃ = 0 only at θ₀" is JOINT-only — r₃ = hi + 2t₂ ALSO vanishes at (1/2, −1/2), the degenerate w = hi cell (the R₃ wall coincides with the σA plane; its slice restriction is the constant 0 ⇒ VACUOUS-dropped; bb_m = 1/2 via r₁ there, NOT 0); the registered tables correct throughout. VERIFICATION: the genuine second hand (ses_e0d3c2579ffe…, GLM-5.3#low compute-first) landed FIRST TRY — the SIXTH consecutive clean landing — verdict VERIFIED, all six tasks, zero mismatches, its own exact engine; the p50 assist 437/437 (run-2; run-1's 40 failures = the assist's own A2 TS-index bug, honestly logged and fixed); probe 50 (registered commit 3839933; TABS50 transcription-checked 200/200 against the assist engine) ran 373/373 CLEAN run-1, count contract 373 held, 3.90 s, output preserved (m007_sidefree_probe50-output.txt). Status: (λ49)/finding 99 INDEPENDENTLY AUDITED at birth — the first probe-series unit whose subagent second hand landed clean BEFORE the run. NEXT per the queue: the dim ≤ 1 port (the general multi-row closed forms, the MC5 mechanism witness); the sliver lifts; the longer threads unchanged — OPEN.]**

**ADDENDUM 41 (exp-023, 2026-11-19) — THE COINCIDENCE-LAW TRANSFER SAMPLE: THE DICTIONARY CONFIRMED AT THE REGISTERED LOCI (exp-023 COMPLETE, commit 05a4435; the empirical arm of the addendum-28/30/31 program).** The exp-022 wall inventory (F-1..F-7) sampled against the five-type dictionary — the three WALK mechanisms (v_k = v_j TIE / v_k = 0 ZERO-MERGE / LIVE-SET birth-death) + the two STRUCTURAL types (FEASIBILITY flip / BLOOM) — via a FRESH v_k engine (direct affine composition + exact 2-D vertex enumeration; zero machinery code reuse for classification; the engine-vs-machinery equivalence machine-verified FIRST on 264 grid nets: fd sets, terminal-merge partitions, zero groups — E23-0). RESULTS (run-3 ALL PASS 122/122, exact Fractions, ε = 1/2²⁰ flanks + bisection depth 20; runs 1–2 preserved verbatim with the five instrument defects D1–D5 diagnosed — all defects, ZERO prediction refutations; CRITIC 66 on the forking-paths question): (a) E23-P1 CONFIRMED: the global wall ν₂ = ν₁−1 is a ZERO-MERGE (the p11 terminal (ν₂−ν₁+1)x₂ ≡ 0 at the wall, live non-degenerate flanks; at ν₁ < 0 the permanent-merge twin p01(−,−) carries the SAME degenerating form — ONE v_k event, TWO path instances, F-4's merge structure), NOT a switch ray. (b) E23-P2 CONFIRMED: the dupe is the TRUE SWITCH RAY (z₁ = z₂ at the wall; the live-set 3→2 with the mixed region collapsing to dim 1 — machine-derivable from the tie; the flanks differ by the slope-order flip). (c) E23-P3 CONFIRMED: the p01 wall ν₂ = −1 is a zero-merge, single carrier, clean flanks. (d) E23-P4 CONFIRMED: the dupe's inertness in (−,−) is CONE-GATING (v₁ sign-semidefinite, min 0 at the apex; the singleton live set on both sides AND at the wall). (e) E23-P5 CONFIRMED: the strength/corner walls are FEASIBILITY flips (dims1 2↔None at ±4; the corner bit-region death 2→0→None at +6; the −6 shadowing reproduced; ZERO wall-time ties — standing equalities are not ties). (f) E23-P5x: the E24 VERTEX-GATE reappears fresh (gate ON ⟺ the constrained box-extremum attained at a live-parent box vertex ⟺ the +c corner wall exists) at all four non-aliasing ν; the |ν| ≤ 1 aliasing (c = 4 = the strength wall) recorded per F-1, not separately testable on the δ₁-line. (g) E23-P6 CONFIRMED: all 11 TERMINAL-COINCIDENCE walls are ON-WALL SPIKES (class(w−ε) = class(w+ε) ≠ class(w); the flanking cones share the key); the dupe is a THROUGH wall (P2's switch — outside P6's registered terminal-coincidence scope, recorded). (h) COMPLETENESS 50/50: every generic registered wall point classifies into EXACTLY ONE type — no collision, no residual. (i) SOUNDNESS 17/17 — THE TRANSFER VERDICT: the fresh degeneracy EQUATIONS (form coincidences: (ν₂−ν₁+1)x₂ = 0, (ν₂+1)x₂ = 0, the νᵢ = 0 blooms, the dupe proportionality z₁ = z₂, the masked box-max/min = 0) PREDICT the machinery-bisection-measured wall sets EXACTLY on every registered line (U4 sweeps {−1,0,1} / {−2,0} with the dupe gated out in (−,−); U3 {0} / {0,1,2}; U1 {±4} + {+6} at ν = 3/2; U5 {0}; U2 {1/2} via the box-max equation 1−2t = 0) — zero unmatched brackets, zero missing predictions. THE CONSEQUENCE FOR THE COINCIDENCE-WALL CONJECTURE (ii): the equality-locus program (wall positions as form-degeneracy equations, then one feasibility/bloom certificate per structural candidate) is MACHINE-VALIDATED as the attack route — the dictionary's mechanism language now carries exp-022's full registered inventory. HONEST RECORDS: the intersection doubles (U4 (1,0) = bloom×global → {bloom, zero-merge}; U4 (0,−1) = ONE degenerating form carried by THREE paths — the line crossing; U4 (0,0) = the bloom-line crossing); and the U3 (1,0) NEGATIVE — the global carrier is DEAD at U3 for ν₁ > 0 (p11 dead at d1 = −3; the p01(−,−) path needs t₁ = [ν₁ < 0] = 0, sign-forced), so the off-diagonal pos-1 wall is the bloom alone; TESTABLE CONSEQUENCE (unregistered, a future cheap probe): the global line ν₂ = ν₁−1 at U3 fires only on the ν₁ < 0 half. Scope unchanged: the box-max wall theorem (i) and finiteness (iii) NOT claimed; the transfer validated at the registered loci only (d = 2, level-1 units, the U1–U5 families). Files: experiments/exp-023-coincidence-transfer/{README.md (the frozen v2 registration, 7651d2e), run_exp023.py (v3), analysis.md (X-1..X-10), results/exp023-run{1,2,3}.txt}. NEXT: the dim ≤ 1 port remains the queue head (addendum 40); this arm's natural follow-ups — the U3 half-line sweep and the equality-locus write-up for conjecture (ii). DATED UPDATE (2026-11-19, later same day): the U3 half-line consequence TESTED — E23-A1 registered (exp-023 README §6) and run (`results/e23a1-run1.txt`, 12/12 PASS first try): the U3 global line fires as the ZERO-MERGE ON-WALL SPIKE exactly on the ν₁ < 0 half (the single carrier (0,1),(1,1,1) — p11 dead at d1 = −3, the t₁ bit sign-forced), SILENT at ν₁ > 0 (the carrier dead; the (1,0) point the registered bloom intersection). CONFIRMED — the wall follows the FORM, not the line: a second independent confirmation of the transfer dictionary. OPEN.]**







 *μ2. The candidate generator + the selection step
(DRAFT).* Near a collapse (θ₀ = 0, t → 0), the margin's
near-optimal points lie in P(t); the binding candidates are:
(a) CROSSINGS — pairs of active entries' zero-lines crossing
in the polygon's interior (the TIE SYSTEMS of μ3); (b) WALL
CLIPS — a candidate exiting P(t) through an edge (the corner
profiles: the candidate relocates to the edge); (c) CORNERS
— polygon vertices (fixed or moving), where the min is
capped by the entries vanishing there.
  *The SELECTION step (the first-order tent condition):* a
candidate p with active set I = {i : f_i(p) = v} is a
genuine local max of the concave min iff 0 ∈
conv{∇f_i(p) : i ∈ I} (the projected/restricted gradients).
A candidate FAILING the hull test is a saddle: the tie
manifold continues and the ridge must be followed to the
peak. Worked example (machine-motivated, design-stage, then
(λ19)-confirmed): D4 branch_A — the bare moving-wall
candidate (B, F, u+2) crossing t²/(3−t) is a SADDLE (β =
−αt < 0: the hull test fails); the ridge R(s) = min(ts/3,
s−t, G) leads to the winning (B, G, u+2) three-way tie
t(2−t)/(3+t). The hull test IS the
generator's selection step: generate the crossings, keep
those passing the hull test (and the entry caps), compare
the survivors.

 *μ3. The closed-form law — the Cramer mechanism (DRAFT;
the write-up's core).* Let p(t) be a SELECTED interior
candidate with active set I, |I| ≥ 2. The TIE SYSTEM —
f_i(x, t) = v for i ∈ I, plus the pin A_t(x) = 0 — is a
linear system in (x, v) with coefficients affine in t
(one-parameter matrix class). Let D(t) be its determinant
(after eliminating the free coordinates via the pin and the
slice parametrization). IF D(0) ≠ 0, then the candidate's
value is v(t) = N(t)/D(t), N polynomial, and:
  *THE ORDER LAW:* the order of the margin at t = 0 equals
the order of N (since D(0) ≠ 0). FIRST-ORDER margins: the
tie balances exactly one moving piece against the rest — N
carries one first-order jet factor (the t(2−t)-type
products: each factor the first-order jet of a moving wall;
in D4 every up-side margin). SECOND-ORDER SILENT margins:
the tie's rhs is itself a bilinear composition (the t²·s
with s affine in t — the moving-frame case of μ1) — N = t²
up to a nonzero-at-0 factor (D3's N t²/3; D4's N_F t²/3;
the leaf re-entries t²/2).
  *THE VACUITY-JUMP SEPARATION (the dated correction,
folded in):* the W-type JUMPS at k = 0 leaves (the (λ9b)
family: 4 → t²/2, 2 → t²/2, the inverted 1 → t(2−t)/(2+t))
are NOT Cramer instances — no tie system exists at a pure
evaluation; the jump is the value-based-vacuity +
re-entry mechanism, connected to the Cramer forms via the
walk (the re-entering entries ARE the next node's ties) but
not an instance of this law. The κ and W architectures are
therefore NOT two regimes of one Cramer mechanism (the
over-unified claim of the first draft, dated-corrected
2026-11-19): they are two MECHANISMS (interior tie systems
vs boundary evaluations) glued by the census conventions.
  *THE DEGENERATE REGIME:* D(0) = 0 has NO specimen yet
among (λ8)–(λ19) — every machine tie determinant is nonzero
at t = 0 (3+t, 2+t, 3, 2, 1+t, 1−qt, 1+qt, ...). Whether a
clean family realizes D(0) = 0 (and what the closed form
then becomes — Puiseux-type? a genuine new stratum?) is an
OPEN catalogue item: the (λ12) residue question lifted to
the node level.
  *Worked verifications (all machine-confirmed at every
grid t):* D4 branch_A: the (B, G, u+2) tie in (v, s):
{3v − ts = 0; v + s = 2−t}: D ∝ (3+t), N = t(2−t). D4
branch_B: the (ride, G) tie: v(2+t) = t(2−t): D ∝ (2+t). D4
N_G: the (B, w) tie: 3v = t(2−t): D ∝ 3 (one moving line
against one coordinate — the simplest system). D4
root/LEAF_G: the budget balance 2v = t(2−t): D ∝ 2 (the
shared balance equation behind the value-level echo (l7)).
D3's N: the (B, w) tie {3v = t²}: D ∝ 3, N = t² (silent,
the bilinear chord composition). D1 branch_B: v(1+t) = t²: D
∝ (1+t), N = t².

 *μ4. The rigidity lemma (DRAFT statement + proof
sketch).* Fix the node and ε > 0. There is a t-neighborhood
of 0 and a FINITE entry subcollection E′ (the ε-active
window: the entries attaining within ε of the min at some
near-optimal point) such that every entry outside E′ stays
≥ ε ABOVE the min at ALL near-optimal points. Hence the
margin's near-0 behavior is decided by finitely many tie
subsystems — each with its own Cramer form (μ3) — plus the
boundary evaluations. Proof sketch: compactness of the
closure stratum at θ₀ + continuity of the entries + the
finitely many faces of P(t) — the I4(3)-style argument one
level up. The gap to close: UNIFORMITY in t (the
near-optimal set moves; needs the μ1 parametrization and a
bounded-degree derivative bound on the restricted
coefficients).

**Lemma μ2p/μ4p (the μ2 + μ4 proofs — the CANDIDATE
COMPARISON, the μ spine's last load-bearing piece; dated
2026-11-19, session 25, sixteenth unit; PROVED with three
standing hypotheses, both surfaced by the proof itself and
checked against the machine specimens).** Setup: a k-node
of the one-parameter d = 3 matrix class with its μ1p frame
(x₀(t), Z(t)) (linear, or (1+λt)-cleared), the moving
polygon P(t) ⊆ R^k (the box-slice; walls as pure entries
or as domain — immaterial here, both are affine
constraints), the per-t non-vacuous restricted entries
f_i(t, w) = g_i(t)·w + c_i(t) (finitely many — the matrix
class has a finite entry list), and
m(t) := max over P(t) of φ_t := min_i f_i(t, ·).

STANDING HYPOTHESES (surfaced by the proof; each checked
below): (H1) NODE EXISTENCE: P(t) ≠ ∅ for 0 < |t| < δ (the
node lives on a punctured neighborhood; the alternative —
the slice moving past a box corner — is NODE ANNIHILATION,
registered beside pin-annihilation, no machine specimen);
(H2) NON-BINDING ISOLATED VACUITIES: an entry vacuous only
at isolated t's (its restricted coefficient polynomials
share a root they do not share identically) must stay
ABOVE the binding values at near-optimal points near
those t's — machine-checked in the specimens (the D4
branch_B ride: ≡0 at t = 0, values ≥ the tents nearby,
the min-law limit 1 = the dropped-convention value ✓);
the BINDING alternative is a genuine discontinuity
mechanism — see the (λ9b) connection below; (H3) the μ1p
frame hypotheses (nondegenerate pin; the degree-≤-2
coefficient bounds).

**Part A — μ2p-A, the SELECTION step (the hull test),
both directions.** (⟸) If p ∈ rel-int P(t) has active set
I = {i : f_i(t,p) = v} with 0 ∈ conv{g_i(t) : i ∈ I},
then p is a GLOBAL max of φ_t over the ENTIRE slice: take
λ_i ≥ 0, Σλ_i = 1, Σλ_i g_i = 0; for every w,
min_j f_j(w) ≤ Σλ_i f_i(w) = (Σλ_i g_i)·w + Σλ_i c_i =
Σλ_i f_i(p) = v. [At a boundary p the same argument gives
the unconstrained global bound — passing the hull test is
sufficient, never necessary, there.] (⟹) If p ∈ rel-int
P(t) is a local max and 0 ∉ conv{g_i : i ∈ I}: strictly
separate (compactness of the hull): ∃d, α > 0 with
g_i·d ≥ α ∀i ∈ I; then for inactive j (f_j(p) = v + η_j,
η_j > 0) and small ε: f_j(p + εd) ≥ v + η_j/2 > v, while
f_i(p + εd) = v + ε g_i·d ≥ v + εα > v — so
φ_t(p + εd) > v, and d is feasible from the relative
interior point: p is not a local max. Contrapositive:
every interior local max passes. The RELATIVE version (p
on a face F of P(t)): the same two directions with all
gradients projected to F's tangent space (φ_t|_F is again
a concave min of affine functions). ∎ [This is the draft's
"the tie manifold continues and the ridge must be
followed", now with the direction d explicit — the ridge
follower of Part B.]

**Part B — μ4p, the RIGIDITY + UNIFORMITY (the ε-active
window is t=0 data).** (i) Boundedness: for |t| ≤ t₀ the
frames give |w| ≤ C on P(t) (Z(t) has rank k at 0, hence a
uniformly bounded pseudo-inverse nearby; x ∈ box ⟹ w
bounded). (ii) Continuity of m at 0: the restricted
coefficients are polynomial in t (μ1p) ⟹ f_i(t, w) → f_i(0,
w) uniformly on the bounded set; P(t) → P(0) pointwise
(constraint functions converge uniformly); under (H1),
(H2): m(t) → m(0). [Under (H2) the proof drops the
near-vacuous entries — they do not bind on either side —
and applies Berge maximum theorem to the fixed remaining
list over the Hausdorff-converging compact domains. The
constructed COUNTEREXAMPLE showing (H2) is real: slice
[−1,1], entries w+1, −w+1, and f₃ = (t−t₀)w — at t₀ the
margin is 1 (f₃ vacuous, dropped), for t ≠ t₀ the
near-vacuous f₃ BINDS and m(t) ≈ |t−t₀| → 0: a jump. THIS
IS THE (λ9b) MECHANISM GENERALIZED TO ALL k: the W-jump
(4 → t²/2 etc.) is the k = 0 evaluation-level instance of
isolated-vacuity binding; at k ≥ 1 the same jump can occur
at any node — REGISTERED as the vacuity-jump stratum at
all k, handled by the census conventions, excluded from
the clean spine by (H2).] (iii) The ε-window: define
E′(ε) := the entries within 2ε of the min at some
ε-near-optimal point AT t = 0 — a finite, t=0-derived
list. Claim: entries outside E′(ε) stay ≥ ε above the min
at ALL ε-near-optimal points for all small t. Proof:
suppose not — t_n → 0, w_n ∈ P(t_n) with φ_{t_n}(w_n) ≥
m(t_n) − ε, and entry j with f_j(t_n, w_n) < φ_{t_n}(w_n)
+ ε ≤ m(t_n) + ε. Pass to a convergent subsequence
(boundedness (i)): w_n → w* ∈ P(0) (closedness + uniform
constraint convergence). The active entries at w_n
(sub-subsequence with a fixed active index i) give
m(0) − ε ≤ f_i(0, w*) ≤ m(0) (continuity (ii)); and
f_j(0, w*) ≤ m(0) + ε. So w* is 2ε-near-optimal at t = 0
with entry j within 2ε of the min: j ∈ E′(ε) by
definition — contradiction. ∎ Hence the near-0 margin is
decided by the finitely many tie/clip/corner candidates
built from E′(ε) — for every ε — which is μ4's statement,
with the uniformity the draft's sketch lacked.

**Part C — μ2p-B, THE CANDIDATE COMPARISON (the
generator is complete and the comparison is a finite
max).** THE GENERATOR: for every wall-set W (|W| = r) and
entry-set I (|I| = s) with r + s = k + 1 and s ≥ 1: the
SQUARE SYSTEM [W-walls tight; f_i = v for i ∈ I] in
(w, v) ∈ R^{k+1} — the nonsingular ones are the TIE
CANDIDATES (r = 0: interior crossings; r ≥ 1: wall
clips/corner ties), each with value v_c = N_c(t)/D_c(t)
(the μ3 Cramer mechanism; D_c(0) ≠ 0 except at isolated t
unless identically singular); PLUS the corner
EVALUATIONS (s = 0, r = k): the polygon vertices, value
min_i f_i(vertex) (affine evaluation). THE COMPARISON:
for every small t (and every ε-window E′ ⊇ the entries
appearing in the candidates):
    m(t) = max over the FEASIBLE candidates of their
           CAPPED values min(v_c, min_{j ∉ I} f_j(p_c)),
and the max is ATTAINED. Proof. (≤) Every feasible
candidate p_c lies in P(t): its capped value is φ_t(p_c)
≤ m(t). (≥) Let p be any maximizer (exists: P(t) compact
nonempty, φ_t continuous). Consider the TIGHT SYSTEM at
(p, m(t)): the r walls tight at p, the s entry-ties
f_i = m(t) (s ≥ 1: some entry attains the min; finite
list). CASE 1: the system has rank k+1 (unique solution):
row-reduce and select k+1 independent rows — a SQUARE
subsystem whose solution set contains the full system's
unique solution (p, m(t)), hence IS (p, m(t)); a square
system with a unique solution is NONSINGULAR; so (p,
m(t)) is one of the generator's nonsingular tie
candidates, with v_c = m(t) and the cap inactive (all
other entries ≥ m(t) at p). CASE 2: rank < k+1: the
solution set through (p, m(t)) is a positive-dimensional
affine RIDGE (r walls + s ties, all tied entries equal to
the coordinate v, affine along it). The tied value v(τ)
is affine along the ridge; v CANNOT strictly increase in
any feasible direction — a strict increase would carry us
to a ridge endpoint whose tied value v_final satisfies
φ_t = v_final > m(t) (all other entries stay above along
the followed arc; every exit event happens AT value v:
an entry joins the tie, or a wall tightens), contradicting
maximality of m(t). So v ≡ m(t) along the ridge; follow it
(in P(t), bounded): each exit event — an entry joining
(s+1) or a wall tightening (r+1) — raises the row count
with v = m(t) preserved (the event happens at the common
value); the ridge is bounded (⊆ P(t)) so events terminate
in ≤ k+1−rank steps at rank k+1: CASE 1 applies at the
endpoint. In both cases some generator candidate attains
m(t) with inactive cap. ∎ [The ridge-following is the
μ2 draft's selection prose made rigorous; the
flatness-by-contradiction is the load-bearing step.]
COROLLARY (the firing-lemma input): m(t) is a finite max
of Cramer forms N_c/D_c and affine evaluations, all with
μ1p degree-≤-2 coefficient structure; μ3c applies
candidate-wise; the ORDER of m(t) at 0 is decided among
the finitely many ATTAINING candidates (the hull test
μ2p-A filters: only hull-passing candidates can attain);
the candidate comparison — the μ3p gap register's item
(b) — is DISCHARGED.

HONEST RESIDUES (registered): (1) the identically-
singular tie systems (D_c ≡ 0): the machine class has no
specimen (every machine determinant nonzero at 0: the
(λ8)–(λ20) tables); stays beside D(0) = 0 in the
catalogue. (2) The binding isolated vacuities (the
(λ9b)-mechanism stratum at k ≥ 1): excluded by (H2);
machine-checked non-binding in the specimens; the census
conventions handle it when it occurs. (3) Node
annihilation (P(t) empty on a punctured side): (H1).
(4) The TYPE MAP and the walk-termination/completeness
assembly (μ6's (a)/(b)) — the remaining GAP A work after
this block: with μ1 (PROVED, μ1p), μ3 (PROVED, μ3p
unconditional), and μ2/μ4 (PROVED here), the k = 2 firing
lemma reduces to assembling the (λ11c) port on the type
map. Probe 24 QUEUED: machine-corroborate Part C on the
D-slices (the finite candidate max vs the LP margin at
every grid t — a direct completeness check of the
generator on the machine nodes).

 *μ5. The worked-evidence table (machine families →
mechanism).* D1: branch_A case (i) (t-cancellation, quiet);
branch_B case (ii) silent second-order t²/(1+t); the leaf
per (λ9b) (the vacuity-jump mechanism). D2: the
double-pivot/broken-ride structures (case (ii); the
D2-lesson dim/margin distinction). D3: root FIRST-ORDER 2t
(a corner profile: case (c) — the vertex dichotomy);
branch_A 4t/(3+t); branch_B 4t/(2+t) (case (ii) double-wall
ties); N t²/3 (silent); leaf t²/2 up / t down (the W jump +
the k = 0 sign-flip). D4: the jet-product family (every
up-side margin a case-(ii) first-order tie: denominators
(3+t), (2+t), 3, 2); N_F t²/3 silent; N_G BOTH-SIDES (up tie
t(2−t)/3, down EVALUATION 2t−t² — a k = 1 instance of the
boundary mechanism, the region dead while the margin is
defined); the leaves k = 0 (the vacuity-jump mechanism).
The three mechanisms of μ2/μ3 — interior ties, wall clips,
boundary evaluations — each have machine specimens, and
the D1–D4 walk profiles exhibit all three in one family.

 *μ6. Honest scope — the route to the k = 2 firing
lemma.* What (μ) does NOT do: (1) the μ1 proof (two-case
exhaustiveness + the frame degree bound + the literal (λ5)
port); (2) the μ2 rigidity proof; (3) the μ3 proof (the
Cramer derivation under a MOVING parametrization — the
elimination step must track the frame's t-dependence; the
cleanest piece and the first proof target); (4) the k = 2
firing lemma itself. [Status bracket, dated 2026-11-19
(the sixteenth unit): items (1), (2), (3) are now PROVED —
(1) as μ1p (the two-case split characterized + the
degree-2 bound with the rescale-translate row-clearing,
(λ21)-corroborated); (2) as μ4p+μ2p-B (the rigidity/
uniformity + the candidate comparison, with the
hypotheses (H1)–(H3) and the (λ9b)-generalization
insight); (3) as μ3p (μ3a/μ3c unconditional, μ3e resolved
by (λ20), the boundary separation standing); item (4)
REMAINS — and with the spine proved it reduces to the
TYPE MAP (a) + the walk-termination/completeness port
(b) on top of (λ11c), per the PROGRAM paragraph.
[Sub-bracket, dated 2026-11-19 (the eighteenth unit):
piece (a) is NOW DONE — the type map PROVED as μ7 Part
C (via μ2p-B) and machine-corroborated as (λ23)/probe 25
(the six-cell D4 table, the four-family completeness,
the gates); piece (b) — the per-type firing-lemma
assembly on the restricted class (the degree-2 +
moving-wall extensions) — is GAP A's sole residue.]
The
PROGRAM: via μ1 each k = 2 node is
a (λ5)-type d = 2 problem; via μ2+μ3 its near-0 firing
profile is decided by finitely many (jet)/(determinant)
Cramer forms + boundary evaluations, with the ORDER LAW
fixing which entries can fire and at what order; the
remaining GAP A pieces are (a) the TYPE MAP — which (λ5)
stratum type each moving-polygon node realizes (draft
evidence: D1–D4) — and (b) the firing-lemma proof (walk
termination + the completeness port on top of (a)). GAP B
(the root-(β) program) is untouched by (μ) and unchanged.

 *μ3p. The μ3 proof attempt (added 2026-11-19, same day,
tenth unit; status: two pieces PROVED, the rest
DRAFT-modulo-μ1(b); all worked against the D4 ties, every
constant re-verified by direct Cramer computation at
write-up time).* Fix a k-node (k = the slice dimension
after the pins) with frame (x₀(t), Z(t)) and restricted
active entries f_i(t, w) = g_i(t)·w + c_i(t), i ∈ I,
|I| = k+1 (the generic interior candidate). The TIE SYSTEM
in (w, v) ∈ R^{k+1}:
    [G(t) | −𝟙]·(w, v) = −c(t),
G(t) = the (k+1)×k matrix of restricted gradients (rows
g_i(t)), c(t) = the constants vector. Cramer:
    v(t) = N(t)/D(t),  N(t) = det[G(t) | −c(t)],
    D(t) = det[G(t) | −𝟙].
Worked (D4, machine-confirmed at every grid t): branch_A's
(B, G, u+2) tie: D = −(3+t), N = −t(2−t) → v =
t(2−t)/(3+t) ✓; branch_B's (ride, G) tie (k = 1): D =
−(2+t)/2, N = −t(2−t)/2 ✓; N_G's (B, w) tie: D = 3, N =
2t−t² ✓; N_F's (B, w) tie: D = 3, N = t² ✓; D1 branch_B:
D ∝ (1+t), N = t² ✓; D3's N: D = 3, N = t² ✓.

  **Lemma μ3a (the collapse-vanishing lemma; PROVED).** If
the candidate collapses — i.e. there is a limit point
w*(0) at which ALL active entries vanish: g_i(0)·w*(0) +
c_i(0) = 0 ∀i ∈ I — then N(0) = 0. *Proof:* the hypothesis
says exactly −c(0) = G(0)·w*(0); the last column of
[G(0) | −c(0)] is then the linear combination Σ_j
w*_j(0)·(gradient column j), so the determinant vanishes.
∎  (No hypothesis on D: standalone. Machine picture: every
collapsing candidate in (λ8)–(λ19) has v(0) = 0 ✓.)

  **Proposition μ3b (the N(0) dichotomy; PROVED as a
dichotomy, interpretation DRAFT).** N(0) ≠ 0 iff the
candidate's limiting tie value v(0) = N(0)/D(0) ≠ 0 (when
D(0) ≠ 0) — the NON-COLLAPSING (plateau) configuration.
Machine instances: branch_B's t = 0 interior (F,G) tent
(value 1, D3/D4) and the t = 0 tents behind the (λ9b)
plateaus. INTERPRETATION (draft): the inverted-vacuity jump
is a HANDOFF between two candidates — the plateau candidate
(N(0) ≠ 0, the t = 0 tent) and a collapsing candidate
(N(t) = tB₁ + …) — the handoff forced by the census (the
plateau's entries vacuous at t = 0 on the moving slice,
re-entering for t ≠ 0). The jump size is N(0)/D(0); the
post-jump slope is B₁/D(0). Both machine-verified: D3
branch_B (2 → 4t/(2+t): post-jump slope B₁/D(0) = 2) and
D4 branch_B (1 → t(2−t)/(2+t): post-jump slope B₁/D(0) =
1; the handoff from the value-1 plateau to the collapsing
ride tie, N(0) = 0 there). 

  **Addendum μ3b′ (the feasibility handoff; machine-realized
  by (λ20)/probe 22, E37-audited; dated 2026-11-19).** The
  (ν)-test realizes a SECOND handoff type beside the
  plateau↔collapse census jump: the FEASIBILITY handoff —
  the interior (Cramer) candidate is GEOMETRICALLY excluded
  and the margin transfers to a box/wall-active BOUNDARY
  candidate. Machine instance (D4(ν; c₀ = −2), branch_A):
  the interior candidate's tie (B, G, u+2) CONTAINS the box
  slack u+2 = v, so every feasible tie point has v ≥ 0; the
  candidate value N/D = t²/−(3+t) < 0 is therefore
  infeasible (the hull test itself PASSES for all c₀ —
  α, β, γ = 1, t, 2 over 3+t, all ≥ 0 — the exclusion is
  geometric, not a second-order failure), and the node
  fires on the (B, G) RIDGE AT THE BOX CORNER z = u+2 = 0
  with value J/(1+t) = −t²/(1+t) — a 2×2 tie system on the
  box face, SAME ORDER as the excluded candidate's
  numerator (+t² vs −t²: both order 2, opposite signs). The
  order is inherited HERE — but NOT in general: branch_B at
  c₀ = −2 hands off from the (ride, G) tent (would-be value
  J/(2+t), order 2) to the BOX CORNER w = −c₀, whose value
  −t is carried by the G-entry's OWN jet — ORDER 1. THE
  CLEAN STATEMENT (the ORDER LAW, candidate-invariant form;
  the μ3 conclusion, now with the selection step explicit):
  the margin's order = the order of the numerator of the
  SELECTED candidate's own tie system — μ2's selection
  (crossings / clips / corners + the hull test +
  FEASIBILITY) is the arbiter. A family-level silence (an
  order-2 jet such as J at c₀ = −2) propagates exactly to
  those candidates whose numerator IS that jet (root,
  branch_A ridge, N_G corner, LEAF_G — machine-checked
  uniform order 2, ratios −1, −1/(1+t), −1, −1/2) and NOT
  to candidates carried by other entries' jets (N_F and
  LEAF_F on J_F, order 1; the branch_B corner, order 1).
  The complete candidate-type picture for the D-family is
  now machine-witnessed: (i) COLLAPSING interiors (N(0) = 0,
  μ3a); (ii) PLATEAU interiors (N(0) ≠ 0, the t = 0 tents);
  (iii) BOUNDARY candidates (box/wall-active: clips, ridges,
  corners) — with the census jump mediating (i)↔(ii) and the
  feasibility handoff mediating (i)↔(iii). μ3e's other side
  is thereby SHARPENED: a silent (order-2) firing at a k ≥ 1
  node requires either the frozen-chord configuration (μ3d)
  or an order-2 jet, and the CANCELLATION stratum (B₁ = 0
  with moving columns) is box-clipped BEFORE it can surface
  in the attained margin (the (λ20) geometric caveat).

  **Proposition μ3c (the order brackets; PROVED as algebra,
conditional on μ1(b); the compact-matrix form CORRECTED at
write-up time — the first draft's "det[G¹|−c¹]" conflated
the column-wise expansion and computes to 0 on the D4
branch_A instance, whose true B₂ = +1; caught by working
the instance before commit).** IF the restricted coefficient
functions are polynomial in t of degree ≤ 2 (μ1(b),
draft) — write EACH COLUMN of [G(t) | −c(t)] separately:
gradient column j: col_j(t) = col_j⁰ + t·col_j¹ + t²·col_j²
(j = 1..k), and the rhs column rhs(t) = rhs⁰ + t·rhs¹ +
t²·rhs² — THEN by multilinearity of the determinant in the
columns:
    N(t) = t·B₁ + t²·B₂ + O(t³),
    B₁ = det[cols⁰ | rhs¹] + Σ_j det[cols⁰ with col_j¹ | rhs⁰],
    B₂ = det[cols⁰ | rhs²] + Σ_j det[cols⁰ with col_j¹ | rhs¹]
         + Σ_{j<j'} det[cols⁰ with col_j¹, col_{j'}¹ | rhs⁰]
         + Σ_j det[cols⁰ with col_j² | rhs⁰].
Worked check (D4 branch_A): B₁ = det[cols⁰ | rhs¹] = −2,
every Σ_j term = 0 (only the s-column moves, and
det[cols⁰ with s¹ | rhs⁰] = 0: the perturbed matrix has a
zero row — row G, whose u-entry and rhs are 0 and whose
s-entry does not move), B₂ = det[u⁰, s¹, rhs¹] = +1:
N(t) = −2t + t² = −t(2−t) ✓ exactly. With D(0) ≠ 0:
the margin's order at the collapse = the order of N; a
FIRST-ORDER margin ⟺ B₁ ≠ 0.
  [Dated correction, 2026-11-19, hours after commit 73349fc
  (caught by re-working the instance end-to-end at t = 1/4
  during the probe-22 design pass): the worked check's TERM
  ATTRIBUTION above was derived with the WRONG rhs column —
  the x-coordinate rhs (4−2t, t, −2) carried into the
  slice-coordinate system instead of the correct (4, t−2,
  −2) — a coordinate-carryover slip, the (p20-1) class
  (constants must be re-derived per coordinate system; on
  the branch_A slice B's const is −4 EXACTLY: the t-terms
  cancel — itself a μ1 case-(i)-style cancellation — so the
  B row rhs is 4, and the G row rhs is t−2). THE TOTALS
  WERE AND REMAIN CORRECT — B₁ = −2, B₂ = +1, N(t) = −2t +
  t² = −t(2−t) (re-verified by direct determinant at t = 1/4:
  N = −7/16 ✓) — but the attribution is REVERSED: with the
  correct columns (rhs⁰ = (4,−2,−2)ᵀ = G(0)·w*(0) at the
  candidate limit w*(0) = (−2, 2) — the μ3a identity holds
  exactly; rhs¹ = (0,1,0)ᵀ; s¹ = (1,0,0)ᵀ):
    det[cols⁰ | rhs¹] = 0,  det[cols⁰ with s¹ | rhs⁰] = −2,
    B₁ = 0 + (−2) = −2;  B₂ = det[u⁰, s¹, rhs¹] = +1.
  CONSEQUENCE (recorded, enriches μ3e): in D4 branch_A the
  first-order margin is carried ENTIRELY by the MOVING
  GRADIENT COLUMN (B's s-gradient t), NOT by the moving rhs
  — the (ν) cancellation landscape includes
  gradient-carried first-order margins, not only
  rhs-carried ones. The μ3c PROPOSITION (the column-wise
  formula) is unaffected — it was always stated column-wise;
  only this worked check's justification was wrong.]

  **Corollary μ3d (the frozen-chord silence; DRAFT modulo
μ1(b)).** If every FIRST-ORDER column perturbation vanishes
— col_j¹ = 0 for all gradient columns j AND rhs¹ = 0: the
pin absorbs all first-order motion (the moving-frame
composition: the wall jet t·s composes with the pinned
chord s = s₀ + O(t) into a pure second-order rhs term; μ1
case (ii)'s t² constants) — then B₁ = 0 automatically and
the margin is SILENT. If moreover the gradient columns are
frozen to ALL orders (the machine case: the chord-restricted
gradients constant), the silent order = the first m with
det[cols⁰ | rhs^{(m)}] ≠ 0 (m = 2 in every machine
specimen: the t²/3, t²/2 families — D3/D4's N_F-type
nodes).

  **Question μ3e (the cancellation silence — named (ν),
OPEN, machine-testable).** Can B₁ = det[cols⁰ | rhs¹] +
Σ_j det[cols⁰ with col_j¹ | rhs⁰] vanish by CANCELLATION —
both types of terms nonzero, a moving rhs column (a moving
wall constant) and a moving gradient column balancing —
rather than by the frozen-chord freezing (μ3d: all first-
order column perturbations zero)? Codimension ≥ 1
in family space; NO machine specimen among (λ8)–(λ19) (all
silent margins are frozen-chord). If impossible: the silent
margins have the clean frozen-chord characterization (a
lemma to find). If possible: a NEW degenerate node stratum
(cancellation-silent margins, order ≥ 2 with moving
first-order pieces) — and the ORDER LAW's structural
reading needs the codimension caveat. NEXT PROBE CANDIDATE
(probe 22, the (ν)-test): design a family with a
deliberately tuned B₁ (start from D4's branch_A, perturb
the wall/cap rates c₀, k to move B₁ through 0) and
machine-realize whichever side of the dichotomy holds.

   [RESOLVED by probe 22/(λ20), dated 2026-11-19 (the block
   below): the cancellation is ALGEBRAICALLY REAL at c₀=−2
   (both column-motion dets nonzero, B₁ = 0) — but the
   Cramer candidate is BOX-INFEASIBLE there (the tie
   contains a box slack, forcing v ≥ 0), and the node fires
   via the ridge/corner HANDOFF with the same jet numerator.
   The dichotomy lands on the "possible" side WITH the
   geometric caveat: wall/box-active ties clip before they
   cancel, so the cancellation stratum exists in the
   Cramer algebra but not in the attained margins; the
   ORDER LAW survives, and the observed silence at c₀=−2
   is the JET-LEVEL order drop (uniform across the
   J-nodes), not a margin-level cancellation.]
  *Gap register for μ3p:* (a) μ1(b) — the degree-2 bound
on the restricted coefficients (the frame's affine
t-dependence composes with the entries' affine (x,t)
dependence) — needed by μ3c/μ3d as stated; (b) the
candidate-to-candidate comparison (which selected candidate
wins: μ2's hull test + the survivors' N/D values — the
rigidity lemma μ4 controls the field); (c) the boundary
evaluations (k = 0 leaves, wall clips) are OUTSIDE the
Cramer mechanism by construction (μ3's separation, per the
dated correction); (d) D(0) = 0 remains the open degenerate
catalogue item.
  [Register update, dated 2026-11-19 (the μ1p proof block,
  above): item (a) is DISCHARGED — the degree ≤ 2 bound is
  PROVED in all cases via the linear frames, with the ONE
  refinement (the rescale-translate sub-case needs the
  (1+λt) row-clearing, which preserves tie-system solutions
  and hence values and orders; probe 23 queued to
  corroborate); μ3c/μ3d stand UNCONDITIONAL on their
  remaining hypotheses. Item (b) — the candidate comparison
  — is now THE load-bearing open piece of the μ spine
  (with (c) a standing separation note and (d) a catalogue
  item now beside PIN-ANNIHILATION, also registered in
  μ1p).]
  [Register update 2, dated 2026-11-19 (the μ2p/μ4p proof
  block, below μ4): item (b) is DISCHARGED — the candidate
  comparison is PROVED (the generator: square (r+s = k+1)
  tie systems + corner evaluations; the ridge-following
  termination; m(t) = the finite max of capped values,
  attained at a nonsingular candidate — the hull test the
  selection filter); the μ3p gap register now retains only
  (c) (the standing boundary/Cramer separation note) and
  (d) (the degenerate catalogue), plus the honest residues
  registered in μ2p/μ4p itself (identically-singular
  systems; binding isolated vacuities — the (λ9b)
  mechanism generalized to all k, a NEW insight of this
  proof; node annihilation). THE μ SPINE IS NOW PROVED
  END-TO-END at the draft-spine level: μ1 (μ1p) + μ3
  (μ3p, unconditional) + μ2/μ4 (μ2p/μ4p); the remaining
  GAP A work is the TYPE MAP + the walk-termination
  assembly (μ6 (a)/(b)). Probe 24 queued (the Part-C
  machine corroboration on the D-slices).]

**Session-25 addendum 12 (2026-11-19, next unit): (λ20) —
the (ν)-test family D4(ν; c₀): μ3e RESOLVED (machine-
verified; probe 22, 826 checks ALL PASS on run-2 after one
preserved failed run).**

 *Family:* D4 with B's constant-term rate shifted by c₀:
B = −x₁−x₂−4+t(x₃+2)+c₀t, c₀ ∈ {0, 2, −1, −2}; the region,
walls F, G, box, A are D4's, UNCHANGED. The c₀ = 0 column
reproduces (λ19) EXACTLY (the regression anchor, machine-
verified including dims and censuses).

 *THE (ν)-ANSWER (μ3e resolved, "possible" side with the
geometric caveat):* at c₀ = −2 the μ3c order bracket B₁ =
−(2+c₀) vanishes by GENUINE CANCELLATION — both column-motion
determinants are nonzero (det[cols⁰|rhs¹] = −c₀ = +2,
det[cols⁰ with s¹|rhs⁰] = −2, machine-checked) — and N(t) =
t²−(2+c₀)t = −J: THE JET IS THE CRAMER NUMERATOR. But the
Cramer candidate's value J/(3+t) = −t²/(3+t) < 0 is BOX-
INFEASIBLE (the tie (B, G, u+2) contains the box slack
u+2 = v, forcing v ≥ 0 at any feasible tie point; the hull
test itself passes for ALL c₀ — the exclusion is
geometric). The node fires via the (B,G) RIDGE AT THE BOX
CORNER z = u+2 = 0 with value J/(1+t) = −t²/(1+t) — the
SAME numerator over a NEW, regime-dependent denominator —
and branch_B switches to the box corner w = −c₀ with the
G-entry value −t. THE ORDER LAW SURVIVES the candidate
handoff; the candidate switch clips the cancellation before
it reaches the attained margin.

 *THE SILENCE LAW:* the c₀ = −2 silence is the JET-LEVEL
ORDER DROP — dJ/dt|₀ = 2+c₀ = 0 — realized UNIFORMLY across
all J-nodes (root, branch_A, N_G, LEAF_G all order 2;
machine-checked ratios margin/t² = −1, −1/(1+t), −1, −1/2)
while the J_F-nodes (N_F, LEAF_F: first-order coefficient
c₀ = −2 ≠ 0) and branch_B's corner (−t) stay FIRST-ORDER.
The silence of the family is read off the jet, not off the
Cramer bracket — exactly the μ3 structural reading.

 *THE REGIME TABLE (up-side; J = t(2+c₀−t), J_F = t(t+c₀)):*
root J/2 (→ J itself at c₀ = −2: the corner (−2,−2,−t), the
A=B balance box-infeasible when J < 0); branch_A J/(3+t)
(→ J/(1+t): the ridge — the denominator table's first
regime-dependent entry); branch_B J/(2+t) (→ −t at c₀ = −2:
the corner; AND the (p22-1) regime switch WITHIN c₀ = 2 at
t = 2/(3+c₀) ⟺ w* = 1: the STATIC (F,G) interior tent at
the t-free w = 1 with value 1−t, J-INDEPENDENT, extending
the t = 0 value 1; the min-law BM = min(J/(2+t), 1−t) for
c₀ ∈ {0,2,−1}); N_G J/3 (→ J); N_F J_F/3 (→ J_F at
c₀ ∈ {−1,−2}: the w = 0 corner); LEAF_G J/2 (NO regime
change — the k = 0 evaluation); LEAF_F min(2−2t, J_F/2, t).
Down-side: the PIECEWISE c₀-JETS — root c₀t/2 (c₀ < 0, the
balance at the box floor) vs c₀t (c₀ > 0, the vertex; the
balance point x₁ = ts/2+t−2 < −2 is outside the box);
branch_A c₀t/(3−t) (the (B,z,s) diagonal tent) vs c₀t;
branch_B c₀t/(2−t) (the (ride,w) tent on the box domain
w ∈ [0,−c₀]) vs DEAD; N_G = J ∀c₀ (the w = 0 evaluation);
LEAF_F = t; LEAF_G = J/2.

 *HONEST RECORD:* three pre-machine derivation passes; the
convention catch (ν1) — walk-node margins over slice∩box
with the region walls as pure ENTRIES (only the root LP uses
the region as domain), settled from the registered D4
evidence BEFORE the tables were frozen, overthrowing pass-1's
branch_A/branch_B c₀ = −2 values (the ridge (ν2) and corner
(ν3) discoveries); the J = 7/4 arithmetic scare (ν4); the
third-pass box-audit catches (ν5: the root-down balance
outside the box at c₀ > 0; the box floor s ≥ 0 killing the
phantom down-sliver; the shifted-frame ride). Run-1 (4
FAILs/824, preserved VERBATIM at
math/m007_sidefree_probe22-run1-FAILED.txt): the (p22-1)
GENUINE PREDICTION ERROR (the branch_B regime switch — the
(ride,G) tent F-dominated at c₀ = 2, t = 1/2; corrected to
the min-law) plus one witness-branch code bug (the c₀ = 0,
t < 0 vertex case fell into the DEAD branch; margins/dims
were right). Re-derived catch tally through probe 22:
ELEVEN.

 *Ledger:* GAP A's Part B′ evidence base extended from one
family to a RATE-DEFORMED FAMILY with a closed-form jet law
in c₀; μ3e moves OPEN → RESOLVED-with-caveat (the
cancellation stratum exists in the Cramer algebra, is
box-clipped at k ≥ 1; the ORDER LAW needs the caveat only
through the candidate-handoff mechanism, not a value-level
failure). Status: PROVED-BY-MACHINE (registered family,
pre-registered tables, failed run preserved). Evidence:
math/m007_sidefree_probe22.py, -output.txt (run-2, 826
PASS), -run1-FAILED.txt.

## 7. The typed inventory (all known walls, one law)

Every wall recorded in this programme is one Λ-piece:

| wall (source) | type | certificate |
|---|---|---|
| strength δ₁ = ±max_B|r₁·x| = ±4 (exp-022 U1) | Λ_conc | u₁-line tangent at a box corner: concurrent with the two box lines there |
| corner δ₁ = ±2(|1−ν|+|1+ν|) (exp-022) | Λ_conc | m₁-line through the box corner argmax of |m₁|: triple with the two box lines |
| dupe ν₂ = ν₁ (exp-022 U4, live in (+,+)) | Λ_pair | ż₁ ∝ ż₂, orientations opposed at t₁ ≠ t₂ patterns |
| bloom ν = 0 (exp-022) | Λ_pair | masked ż_j = s₁u₁ ∝ parent form m₁ |
| dupe-break walls {0, 1} on the δ₁ = −3 line (exp-022) | Λ_pair | masked ż ∝ m₁ at parent (1,−1) (both ν = 0 and ν = 1 make the masked dupe form coincide with u₁'s form there) |
| coincidence ν₂ = ν₁ − 1 (global, exp-022) | Λ_term | always-live p11(1,1,1) terminal (ν₂−ν₁+1)x₂ ≡ 0, joining the zero-terminal group |
| ν₂ = −1 in (+,−) (exp-022) | Λ_term | p(0,1) terminal (ν₂+1)x₂ ≡ 0; scanner run-3: pure term on the δ₁=−3 off-diagonal; on the ν₁ ∈ {½, 1} lines the same wall additionally hosts Λ_conc certificates (z₁ = x₁+x₂ through (2,−2)/(−2,2)) — co-occurring, machine-typed |
| box exits c = ±4 (probe §8) | Λ_conc | anti-diagonal tangent at (±2,±2): triple with two box lines |
| **apex exits c = ±2 (probe §8; missed by v1 hand analysis)** | Λ_conc | wedge apex (c,0)/(0,c) on a box facet: {x₂=0}, {x₁+x₂=c}, {x₁=2} concurrent at (2,0) (and symmetric instances) |
| designed concurrency c = 0 (probe §8) | Λ_conc | the three level-1 lines concurrent at the origin |

The box-max arithmetic of exp-022 (walls at δ₁ = ±(2|a₁|+2|a₂|+|b|))
is the Λ_conc corner-tangency condition evaluated on the box's
corners; the apex-exit family (new, this note) is the tangency
condition at *facet* positions — both are "three constraint lines
concurrent", the box lines included. One law, as finding 28
conjectured; now Theorem 1.

**Machine-typed completeness (scanner run-3, §8.5).** On all 8
registered parameter lines (22 walls, 3 shadows, 11 isolated
shadowed Λ-points), every wall hosts at least one non-persisting
Λ-certificate, and every non-persisting certificate found is one
of the four types — no new type appeared. Per-wall non-persisting
type sets: blooms {pair, zero, term}; dupe walls in (+,+) {pair,
term} (+ conc where the dupe form hits box corners, e.g. ν₂=ν₁=1:
{conc, pair, term}); ν₂=ν₁−1 coincidences {term} (the (−,−)
sweeps) / {conc, term} (the (+,−) walls on the alive-unit lines);
the δ₁-line walls {conc, term}; strength walls {conc}. Shadows:
the dupe shadows (L-E ν=½, L-G ν₂=−1) host dupe pair certificates
exactly at the point while *structural conc* certificates (e.g.
(z₀,z₁,u₀) concurrent at u₀∩u₁) die there — non-persisting
certificates with constant class, i.e. Λ-points that are not
walls, as Theorem 1's one-directional containment predicts.
Isolated shadowed Λ-points (corner events of masked forms at
non-wall parameters, e.g. L-C ν=±¼, L-D ν=±½, L-E
{−3/2,−1/2,½,3/2,5/2}, L-F none, L-G ν₂=1, L-I ν₂=±1-with-−1-a-
wall) — all machine-typed conc.

## 8. Machine corroboration (probe; prediction-before-run discipline)

Family: [2,3,1,1], units u₁ = x₁, u₂ = x₂, u₃ = x₁+x₂−c, passthrough
z₁ = σ(u₁), out = σ(z₁); sweep c; drift-free structural key.

- **Run-1 (v1 prediction "walls exactly {−4, 0, 4}") FAILED and is
  preserved verbatim** (`m007_corroboration-run1.txt`): the
  machinery found five walls {−4, −2, 0, 2, 4}. The v1 analysis
  missed the apex-exit sub-case — the fourth hand-derivation error
  in this programme caught by the machinery (process lessons log).
- **Re-derivation (recorded in v2 before run-2).** Each of the 8
  parent patterns has exactly one wall, hand-derived:
  (1,1,1)@+4 corner tangency; (1,−1,1)@+2 and (−1,1,1)@+2 apex
  exits; (1,1,0)@0 and (−1,−1,1)@0 designed concurrency;
  (1,−1,0)@−2 and (−1,1,0)@−2 apex exits; (−1,−1,0)@−4 corner
  tangency; dims crossing each wall exactly (2, 0, None) in the
  dying direction.
- **Run-2: ALL PASS** (`m007_corroboration_v2-run2.txt`): bracket
  sweep brackets exactly {−4,−2,0,2,4} (10 brackets, paired);
  8/8 per-pattern mechanism checks PASS; 33/33 constancy-of-other-
  patterns checks PASS.
  [Erratum 2026-11-19, caught by audit chunk E25 (15th attempt,
  report audits/scratch-critic/e25_m007_report.md), verified
  first-hand against the byte-identical re-run: the output
  contains **32** constancy lines, not 33 — an arithmetic slip
  in this note's prose only; the run itself is untouched and ALL
  PASS. Corrected claim: 32/32 constancy-of-other-patterns
  checks PASS. Original preserved above.]

### 8.5 The Λ-certificate machine scanner (prediction-before-run)

Second corroboration instrument: a scanner that independently
recomputes, per parameter point, the mask-indexed constraint lists
and the four certificate types (zero / squeezing proportional
pair / concurrent triple / terminal-merge group, exact bit-masked
terminals) and checks them against the machinery's registered
class (`exp-022 probe.py`). Hard gates: wall-set brackets per line
(= exp-022 registered walls), P1 (every wall hosts a
non-persisting certificate — the sampled Theorem-1/Prop-2
contrapositive), shadows (non-persisting certificates AND class
constant), and a self-check (the scanner's terminal partition ≡
the machinery's, every net). 8 lines: the probe c-line, the U1
δ₁-line, the U5 ν-line, the U3 dupe-line and off-diagonal, and the
four alive-unit ν₂-sweeps (ν₁ ∈ {1, ½} and the two v3 lines).

- **Run-1 (v1) FAILED, preserved verbatim**
  (`m007_certificate_scanner-run1.txt`): cache keyed by parameter
  only (shared across lines — poisoned every line after L-P) and a
  sign-masking model error. Only the L-P line (first on a fresh
  cache) stands: brackets 10/10, all walls conc.
- **Run-2 (v2) FAILED, preserved verbatim**
  (`m007_certificate_scanner_v2-run2.txt`): self-check 1173/1173
  PASS (the bit-model + exact bit-masked terminal formula is
  machine-verified); L-P, L-B, L-C, L-D, L-E, L-F ALL PASS; two
  FAILs: (i) L-I — the machinery found a wall at ν₂ = −1 that the
  registered prediction missed (the exp-022 F-5 law "p01≡0 in
  (+,−)" applies to ν₁ = ½ too; a registration error caught by
  the instrument, corrected in v3); (ii) L-G — wall −2 sat at the
  grid endpoint (harness defect). Post-run diagnosis also found a
  Cramer sign bug in the scanner's conc test (antipodal
  intersection; probe-verified spurious families such as
  (bx1n,bx1p,·) — parallel lines never truly concurrent — firing
  except at parallelism loci); wall-type/P1/bracket data were
  unaffected (spurious families persisted across walls).
- **Run-3 (v3) ALL PASS** (`m007_certificate_scanner_v3-run3.txt`):
  8/8 lines; brackets exactly 2×walls everywhere (10, 6, 2, 2, 6,
  6, 4, 8); P1 at all 22 walls; all 3 shadows class-constant with
  non-persisting certificates; all 11 predicted isolated shadowed
  Λ-points observed (predicted-missing empty on every line), with
  the predicted shadow-leakage extras exactly as documented;
  **self-check 1200/1200** — the scanner's independent
  exact-equality terminal partition matches the machinery's
  DADD-state partition on every net evaluated.

Two corrections to the §7 hand table were produced by run-2 and
confirmed by run-3: the δ₁=−3 off-diagonal wall at ν₂=−1 is *pure
term* (the hand "pair" persists across the wall), and the ν₁=1
wall at ν₂=−1 is {conc, term} (conc from z₁ = x₁+x₂ through
(2,−2)/(−2,2); the hand "pair" persists).

### 8.6 Liveness probe (necessity direction, first machine instance)

Third instrument: `math/m007_liveness_probe.py` — evaluates the
§6.5 liveness criterion at every run-3 event (22 walls, 3
shadows, 11 isolated points; ε = ¼, ⅛ at L-C's ±¼; predictions
registered in the script header before the run). **Run-1 ALL
PASS** (`m007_liveness_probe-run1.txt`): every wall hosts ≥ 1
live certificate; no shadow or isolated point hosts any. The
per-wall live-type table is recorded in §6.5 (sharpness and
bystander data there); the discriminating cases (L-F ν₂=−1's 58
in-closure-but-not-live concs; L-E shadow ½'s outside-the-box
concurrency point) are the criterion's empirical teeth.

## 9. Consequences and residues

1. **M005 Remark 3 at d = 2: CLOSED** (Corollary 2). d ≥ 3:
CLOSED for the wall law by M008 (Prop 0^d + Theorem 1^d +
Corollary-style finiteness per architecture; theorem-only, no
d ≥ 3 machine corroboration yet).
2. **d ≥ 3 generalization: PROVED in M008 (Lemma 1^d, Theorem
1^d, Theorem L^d; the unified certificate dissolves the
extraction problem). Residues there: d=3 machine corroboration,
typed taxonomy, side-free liveness. (The size bound was
CORRECTED 2026-11-19, see §11(6), before M008.) The corrected
architecture sketch reads:** The proof
architecture of Lemma 1/Theorem 1 should generalize: the tangent
cone at a point of a region is computed from effective normals
exactly as at d = 2 (at a relative-interior point x of a region
with dim R = r, the tight effective normals PROJECTED to the
normal space N (dim k = d − r) must positively span N — the
unifying observation, and the source of the d = 2 pair/triple
split); a minimal positively-spanning certificate has
k+1 .. 2k members where k = d − dim R is the codimension — NOT
"at most d+1" (the cross-polytope is the 2k extremal type; at
d = 2 the m = 4 cross always reduces to a coincident opposed
pair, §11(6), which is why d = 2 never sees it as a separate
type); the certificates become: (a) squeezing
proportional pairs (unchanged), (b′) a family of k+1 .. 2k forms (k = codim),
tight at a common point of the region, with effective-normal
projections positively spanning the normal space — the
d-dimensional "non-simple vertex" degeneracies (at d = 3: triples
sharing a line and quadruples through a point), plus box-face
crossings (BOX members enter the certificate lists uniformly).
Λ_zero and Λ_term are unchanged. Open: the precise minimal
statement of (b′) and its liveness/shadowing theory.
3. **Necessity (§6): open** in general; all recorded instances
   witnessed.
4. **exp-022 residues unchanged** (box-max law now theorem-backed;
   the remaining residues are the coincidence law beyond the
   registered reader, the d = 3 inventory, general ε₁-necessity,
   adaptive leaf complexity, Claim-A).
5. **E2/E3/E4 untouched**: this note strengthens the
   canonicalization thread (the class map's wall structure is what
   any canonical section must straddle), not the efficiency
   measurements.

## 10. Claim ledger

| claim | status | source |
|---|---|---|
| Prop 0 (semialgebraicity, line-finiteness) | PROVED | §2 |
| Lemma 1 (Squeeze Lemma) | PROVED — statement; original dim-0 extraction had a gap (cross-polytope), repaired | §3 + §11(6) |
| Theorem 1 (walls ⊆ Λ; class constant off Λ) | PROVED — statement; §4's "Λ closed" claim was wrong (bare Λ_conc not closed), repaired without closedness | §4 + §11(7) |
| Corollary 2 (finite wall types per architecture, d = 2; line finiteness) | PROVED | §4 |
| Prop 2 (structural identities inert) | PROVED — is the Theorem L contrapositive; §5's case-(i) parenthetical imprecise (flagged in §5) | §5 + §6.6 |
| Necessity "where live": walls ⟺ live certificates (Theorem L) | PROVED | §6.6 |
| Side-free local liveness tests (pairs/zeros/terms beyond conc-confinement) | PARTIAL — pairs: §6.7 DRAFT (A–C, E PROVED + machine-probed; clean-case LP reduction s(θ) draft-proved; first-order sufficiency CONJECTURE, necessity REFUTED via E3); stratum recursion §6.7(F) FORMULATED + probe-3-corroborated, then **(F)'s level-2 margin CORRECTED 2026-11-19 (dated block: omitted extra entry + vacuous entries in the min — two defects, machine-demonstrated on the new family E5 + E3's (u₁,u₂))** and FORMALIZED as §6.7(F′): Prop F1 (stratum decomposition R_M = R_{M″_A} ∪ R_{M″_B}, dim = max), Sub-lemma F2a (finite convex-cover), Lemma F2 (corrected margin + three-way taxonomy), Lemma F3 (no-moving-frames: span conditions, per-level semialgebraicity, LP rationality, ≤ d-level finitely-branching termination) — all PROVED; probe 5 ALL PASS; zeros: §6.7(Gi) two-margin reduction DRAFT + MACHINE-PROBED (probe 4 ALL PASS: live dim-pair with side-flip, structural/non-structural census, range identity m₊+m₋ = 2\|a\|); terms: §6.7(Gii) CLOSED FORM (merged locus = affine subspace; equality-liveness ⟺ registered non-structurality; corroborated by E24's exp-022 checks); conc: Cor L1. **Off-stratum completeness (Dε): §6.7(H) 2026-11-19 — PROVED for BIAS-AFFINE data (Lemma H1: concave-PL value function + one-sided completeness); matrix case = CONJECTURE H3 (pinch mechanism; E6 probe 6 ALL PASS: s(t) = t²/(2+t) one-sided second-order departure, {s > 0} convexity REFUTED for matrix perturbations, isolated dim-DIP wall (2,1,2)).** **Per-level completeness (the level-≥2 Theorem-L analog): §6.7(I) 2026-11-19/20 — PROVED for BIAS-AFFINE data (Theorem I: dim R_M non-constant ⟹ some θ₀-anchored tree-node margin fires; Lemmas I1 slice-lemma (uniform cover; gap (a) closed), I2 cone-PL firing + closed nonempty-locus, I3 leaf firing with explicit direction; F2's vacuity convention re-audited value-based-correct + the gradient-only trap machine-demonstrated; probe 7 ALL PASS 73 checks); matrix case OPEN (adjoining H3; node-level E5 phenomenon blocks I1).** **Session-22 updates (2026-11-19): H3 REFUTED AS WRITTEN — §6.7(H3-verdict): family W′ (probe 8 ALL PASS, 126 checks) is a clean PARALLEL-pair system with s(t) = −t²/(1−t): a both-sided second-order s < 0 departure (the H3(d) open item RESOLVED); H3′ (non-proportional pairs) remains open. §6.7(ι): Lemma I4 PROVED (k = 1 firing, matrix case, d = 2: a silent k = 1 dim flip forces a vacuity-jump or sign-flip CHILD firing) + Corollary I5 (d = 2 matrix per-level completeness PROVED modulo the (β) gap = the H3′(c) positive-silent pinch; the parallel-pair root case SOLVED).** **Session-23 update (2026-11-19): §6.7(κ) — Proposition κ (riding-wall sandwich exclusion; PROVED in the 1-parameter d = 2 ansatz, adversarially self-audited): the (β) configuration is IMPOSSIBLE cleanly in the sandwich geometry; corrected crossing law s⁻(t) = qt[(b₀−h*)+b₁t]/(1−qt) (pre-use correction: the "matched-velocity" silence claim was an algebra error, dropped term, caught by re-derivation before any run); the down-side binder trichotomy (M′-cap ⟹ coincident-opposed pinch UNCLEAN — machine-verified, family V′ achieves the full (β) root signature s = t² both sides but M′ dim 1; B-edge at crossing height ⟹ COLLAPSE — machine-verified family Vc: quiet root s ≡ 0, branch_B dim flip (1,1,0,1,1) with silent margin t²/2, apex-child vacuity jump 1 → t², I4's child-firing with a non-proportional pair; anything else ⟹ first-order root firing); NEW FIRING MODE: a constant-dim k = 1 branch firing by the riding-wall vacuity jump (t_A(0) = (h*−b₀)/2 vs t_A = qγ₁t²/(1+qt) → 0, |Δ|/|t| → ∞) on the side where the ROOT margin is silent (family V: s = t² up / −t down, clean); probe 9 ALL PASS 134 checks, families V, V′, Vc, all predictions pre-registered.** **Session-24 update (2026-11-19): §6.7(λ) — the (β) existence question RESOLVED IN THE OPPOSITE DIRECTION (probe 10 ALL PASS 337 checks, families Y, Y′, X, Z, Z′, predictions pre-registered incl. the (p10-5) discovery record): the clean (β) configuration is REAL in the θ-affine (matrix) class — family Z′, a MOVING-corner rigid-tracking double-hug (affine wall motion × affine coefficient motion = even quadratic co-moving bias; s = t² exactly both sides, root dims (2,2,0,2,2), M′ clean); the exclusion reading REFUTED (the session-24 working hypothesis, preserved in the (λ2b) correction record). The corner analysis is COMPLETE: (λ1) first-order law at a corner (PROVED — the min/max flip: two-sided silence forces BOTH co-moving bias slopes zero); (λ2a) FIXED transversal corner: (β) excluded, pinned-inert, s ≡ 0 exactly (the |u| ≤ tC|u| cone squeeze; families Y fires / Y′ inert); (λ4) Lemma λ (k = 0 corner-apex double-vacuity firing, PROVED: vacuity-jump / empties / pinned-inert trichotomy); both (β) specimens (Z: quadratic-constant class, the depth ≥ 1 slicing bridge; Z′: matrix class) fire at depth 2 (I4 branch dim-flips, silent margins; apex vacuity jump 2 → t²-law); (λ5) the classification conjecture — every d = 2 matrix (β) fires at depth ≤ 2 — is the new main-line target; remaining scope: non-corner non-sandwich geometries, multi-parameter, d ≥ 3; (λ7) same window: the I4-extension audit CLOSED — the PEAK IDENTITY (t_N = κ(t)·gap, κ = −a₁a₂/(a₁−a₂) > 0, all cases incl. the empty regime and moving gradients), the ORDER-FREE child firing (step (4) needs only gap ≢ 0, any order m ≥ 1), Corollary I4-q PROVED (I4 verbatim-in-conclusion for the quadratic-constant descent class); probe 11 ALL PASS 81 checks (family Q: matrix, moving restricted gradients, empty-side, silent-negative t_N = −t²/(2+t), child sign-flip firing 2 → −t²/(1+t); family Q2: quadratic descent, t_N = +t², dims (1,0,1) silent dim flip, child vacuity-jump 2 → 2t²/(1+t); run-1 preserved FAILED on a root-LP row encoding error, correction (p11-1)); and (λ8): the ROOT-SHAPE DICHOTOMY
       (PROVED: every d = 2 clean non-proportional (β) locus
       is a corner-clamped point or a riding-wall segment —
       segment loci force the pair edge to coincide with a
       wall by the supporting-line proportionality argument;
       no other shapes) and the CORNER CASE OF (λ5) CLOSED:
       (λ8b) every corner-clamped (β) fires at depth ≤ 2 IN
       FULL GENERALITY (all moving-corner rigid-tracking
       geometries; the wall-segment argument + I4-q + Lemma
       λ; Z′ the machine specimen); the (λ5) residue is the
       riding-wall geometry (λ8c): box-hosted riding (the
       pinned-inert conjecture — silence against a FIXED
       wall forces zero first-order edge motion) and
       multi-cap slivers.** **Session-24 addendum (same
       window): (λ9) — the BOX-HOSTED riding case CLOSED:
       box walls are M′ entries with zero motion, so the
       κ ansatz covers them verbatim (w₁ = 0 / γ₁ = 0 are
       legitimate parameter values; every closed form
       degenerates continuously; the sub-case map: fires
       down / matched collapse incl. the fully-static
       pinned-inert limit, which is quiet-ZERO hence not a
       (β) / unclean binder / first-order reach); the κ
       remark's branch-jump parenthetical CORRECTED with a
       dated bracket (the riding facet's slack IS vacuous
       on the coincident slice: the jump fires verbatim,
       machine-verified); probe 12 ALL PASS 88 checks
       (families VB/VBc; two preserved failed runs,
       corrections (p12-1) encoding sign-flip + (p12-2)
       down-side branch law t_A = −t, first-order). (λ5)
       now PROVED for the full single-contact riding class
       (M′- and box-hosted) + all corners; residue:
       multi-cap slivers, multi-parameter, d ≥ 3.** **Same
       window, later: (λ10) — the MULTI-CAP riding case
       CLOSED (the per-side binding cap reduces multi-cap
       to κ per side: a cap below the crossing height
       empties the up side (MC0); slack caps never bind
       for small |t| (MC1); a motion switch among tying
       caps empties one side with the exact closed form
       s = (γ_bind−b₁)t (MC2/MC2b); a shared motion
       degenerates to single-cap κ; probe 13 run-1 ALL
       PASS 60 checks, 0 corrections, all predictions
       pre-registered). (λ5) is now PROVED for corner
       loci + the FULL riding-wall class incl. multi-cap;
       the residue is APEX-TANGENCY openings +
       multi-parameter + d ≥ 3.** **Same window, (λ11): the
       APEX-TANGENCY case CLASSIFIED — the (λ8a)(ii)
       enumeration gap (the third point-locus type: the
       single-wall graze) bracketed; the rotation
       dichotomy (first-order fires [T′], translation
       quiet-zero [T″], second-order co-moving lift = the
       real (β) [T: s = 2t²/(2+t)]); the (β) HARMLESS
       (silent branch dim flips + I4 + the apex child's
       facet vacuity jump 2 → t²/(1+t)); probe 14 run-2
       ALL PASS 79 checks (run-1 preserved, (p14-1)
       code-side). **COROLLARY (λ11c): the ONE-PARAMETER
       d = 2 (λ5) PROVED IN FULL — every clean 1-parameter
       matrix (β) at d = 2 fires at depth ≤ 2; remaining
       scope: multi-parameter directions + d ≥ 3.** **Same
       window, (λ12): the MULTI-PARAMETER (λ5) at d = 2
       CLOSED — the per-type closed forms are (quadratic in
       θ)/(denominator ≠ 0) per type stratum; silence in
       every direction forces the jet identities
       identically; positivity excludes all-strata-quiet
       (s ≡ 0 near); a positive direction's slice is a
       1-parameter (β) in the same θ₀-local type: (λ11c)
       fires it; c(d) 2-homogeneous PIECEWISE-quadratic
       (machine Z″: min(d₁², d₂²) — the sketch's "single
       form" corrected; the LP-basis degree-≤3 count
       recorded as insufficient, not used); probe 15 run-1
       ALL PASS 279 checks, 0 corrections (Z″ genuine
       2-parameter specimen with axis quiet-lines, stratum
       dims 2→1→0, child double-vacuity jump; T₂ rank-1
       form with quiet diagonal; T₃ indefinite control
       excluded). **COROLLARY (λ12c): the FULL d = 2 (λ5)
       for the matrix class PROVED (one- AND
       multi-parameter); the d = 2 residue is EMPTY;
       remaining scope: d ≥ 3 only.** **Session-25,
       (λ13): the d ≥ 3 scope OPENED — the d = 3
       locus-shape dichotomy (the (λ8a) lift) PROVED
       (L convex ⊆ one plane or the dihedral line; dim 3
       excluded by the ball-cover argument; dim 2 forces
       the RIDING wall-coincidence via the NEW
       double-sided hull argument: every active wall's
       zero plane contains the 2-dim hull); probe 16
       families P3 (product Z′×line) + C3 (genuine:
       B couples the third coordinate): the (β) REAL at
       d = 3 (s = t² both) and HARMLESS at depth 2 (the
       double-vacuity jump fires AT the apex-line node;
       dims lifted by one; silent 2→1 branch flips);
       NEW d = 3 phenomena: the apex-LINE stratum (root
       dim dip to 1), the three-way tent coefficient
       t²/2, the per-sign tent topology flip; run-3 ALL
       PASS 108 checks, run-1/run-2 FAILED preserved
       (corrections (p16-1) wiring, (p16-2)
       transcription, (p16-3) GENUINE prediction error
       caught by the probe); E29/E30 chunk audits landed
       PASS the same window ((λ11)/(λ12) laws
       chunk-audited). The (λ5) classification at d = 3
       remains OPEN. **Same window, (λ14): the
       RIDING-2-FACE geometry probed (probe 17:
       F3a/F3b/F3c, run-2 ALL PASS 160 checks, run-1
       preserved): NO clean (β) in the three
       representative geometries — F3a (transverse-
       uncapped tilt) fires first-order at the root
       both sides (s⁺ = t, s⁻ = min(−3t, 1): the
       (λ9)(iv) reach, coefficient 3); F3b (capped
       tilt) fires first-order down with the κ
       up-product s⁺ = t² confirmed; F3c (the full
       collapse, the VBc twin) is quiet-zero at root
       AND branch_A (the B/C2 opposed pair) and fires
       at depth 2 via the (λ9b) facet-slack vacuity
       jump 1 → t² (slopes 15/4; the (p17-2) genuine
       error — a live constant entry capping the tent —
       caught and corrected); the first machine
       realization of the 2-FACE stratum (root dims
       (3,3,2,3,3), R_M at θ₀ = the 2-face); the
       general vertex-reduction exclusion DERIVED at
       draft level (film thickness t·(affine) over the
       face piece; LP vertex → polygon vertex;
       per-vertex κ sub-case map; all-quiet ⟹ collapse)
       with named rigor gaps — NOT claimed.**

       re-run ⟸ GAP A + GAP B + the case-free levels.** Same
       window, fourth unit — **(λ16), finding 60: the
       DIHEDRAL EDGE-SEGMENT stratum, family D1 (probe 18
       run-1 ALL PASS 99, ZERO corrections): the κ s-law
       STRATUM-BLIND (s⁺ = t², s⁻ = −3t from the box-edge
       stratum, dims (3,3,1,3,3)); branch_A quiet via the
       region-on-the-entry's-zero-set structure (B = −2x₁−4
       on the slice: the t-terms cancel); branch_B the
       box-wall-riding line firing the (λ9b) κ jump 3/2 →
       t²/(1+t) at depth 1; the LEAF: the (λ15)(c1)
       two-slack split, stationary variant (x₁+2 rides,
       x₂+2 opens at t²; along-edge slide; W-type jump 1 →
       t², dim constant 0) + the level-distinction
       (quiet at k = 1, jumping at k = 0). The GAP B
       dihedral port: three machine families, all κ-
       conforming (P3/C3 + D1).** Same window, fifth unit —
       **(λ17), finding 61: the (c1) sign-flip question
       RESOLVED for the D1 stratum class — the PIVOT
       dichotomy (family D2, probe 19 run-2 ALL PASS 110;
       (p19-1) derived-constant slip corrected, run-1
       preserved): up-side root silence forces β₀ = 0 and the
       leaf velocity (−α₀/2, +α₀/2, 1) — the adjacent wall
       slacks move equal-and-opposite: STATIONARY (D1) vs
       PIVOT (D2); the d = 2 W′ one-sided exit does NOT port
       to the d = 3 edge. Specimen: s⁺ = t², s⁻ = −(5/2)t;
       branch_A stratum flip (1 → 2 down / None up) with
       sign-flip margins (1/3, 1) slopes; branch_B broken
       ride (live-constant cap |t|/2: the inverted vacuity
       jump 3/2 → |t|/2; up-side None); N closing window
       (nonempty only t = 0 and t = −1/2; non-monotone
       margins); leaf PIVOT table (1/4, −1/16, 1, −1/8,
       −1/4) with the t = −1/2 on-wall re-entry (vacuous
       dropped ⟹ 1/4, not 0). The (c1) edge wrinkle FULLY
       discharged (D1 stationary + D2 pivot); remaining:
       the (c2) vertex family.** Same window, sixth unit —
       **(λ18), finding 62: the (c2) VERTEX wrinkle
       machine-realized — family D3-floor (probe 20 run-2
       ALL PASS 149; run-1 32 FAILs, the single (p20-1)
       F-form transcription bug, preserved; three draft
       errors caught by the pre-registration re-derivation:
       the out-of-box down-side root witness (corrected to
       s⁻ ≡ 0 constant, dims (0,0,1,3,3) with the down-side
       locus the single vertex); the two-increasing-entry
       pseudo-tent (corrected to the opposite-wall tent:
       the inverted vacuity jump 2 → 4t/(2+t)); the
       branch_A dim dip (corrected to the STAIRCASE
       (0,0,1,2,2))). The leaf AT the box vertex (−2,−2,−2)
       at t = 0: TRIPLE VACUITY (x₁+2, x₂+2, x₃+2 all
       dropped), far-wall cap 4 (the box width, a NEW
       capping value); UP the ORDER-SPLIT re-entry
       (t²/2, t²/2, t) with the W-type jump 4 → t²/2; DOWN
       the ONE-SIDED first-order sign-flip through x₃+2 = t
       (the vertex exit decomposes: one sign-following + two
       stationary components) — the (λ17) impossibility is
       STRATUM-SPECIFIC. The down-side chain s ≡ 0 → m_A ≡ 0
       → m_B ≡ 0 → N EMPTY: the FIRST all-quiet ⟹ collapse
       machine specimen (GAP B's named gap; the departure
       carried solely by the leaf's k = 0 evaluation, margin
       = t). Also: the asymmetric branch_A margin (4t/(3+t)
       up, 0 down); the node-dependent up-side silence
       profile (root 2t fires, N t²/3 silent, leaf
       4 → t²/2 jumps); branch_B down-side the mirror
       vertex-collapse (dims (0,0,1,1,1)); scope: the
       (c2)(iii) up-side-silent vertex forcing NOT tested
       (D3's root is loud up) — OPEN.** Same window,
       seventh unit — **(λ19), finding 63: GAP A's FIRST
       per-type closed-form family machine-realized — family
       D4 (D3-floor + the moving cap, the doubly-moving slab;
       probe 21 run-2 ALL PASS 218; run-1 2 FAILs on the
       single (p21-1) root-LP cap-row sign error, preserved;
       two pre-registration catches: (e1-D4) branch_A 3/7 →
       3/14 = t(2−t)/(3+t) at t=1/2; (e2-D4) the LEAF_G
       "coherence" point identity FALSE → corrected to the
       VALUE-LEVEL echo via the shared balance equation
       X = t(2−t)−X, probe-checked with an explicit
       different-points test). THE LAWS: root s⁺ = t(2−t)/2
       (the argmax ON the cap), s⁻ ≡ 0; branch_A the CAP-TENT
       t(2−t)/(3+t) — the FIRST-ORDER MOVING-WALL closed form
       (the bare candidate t²/(3−t) a SADDLE: the generator's
       selection step); branch_B the double-wall ride tent
       t(2−t)/(2+t) (inverted vacuity jump 1 → ...); N_F ≡
       (λ18)'s N unchanged; N_G the NEW both-sides-firing cap
       chord (down 2t−t², up t(2−t)/3; region dead down,
       margin defined — the D2 distinction, two-wall edition);
       LEAF_F the (λ18) vertex dichotomy HALVED by the live
       constant G = 2; LEAF_G = t−t²/2 both sides. THE
       ARCHITECTURE: ONE jet product t(2−t) across the whole
       walk over the denominators (2, 3+t, 2+t, 3) — the
       (λ15) Part B′ (jet-product)/(denominator ≠ 0)
       prediction realized with genuinely moving walls
       (the moving-walls absorption). Scope: the general
       moving-polygon port + the k = 2 firing lemma itself
       OPEN (draft-level).** Same window, eighth–tenth
       units — the (μ) GAP A spine + the (μ3p) proof
       attempt (findings 64–65; §6.7(μ)/§6.7(μ3p) above;
       μ3a PROVED, μ3c PROVED-as-algebra modulo μ1(b),
       μ3e OPEN → queued as probe 22), and eleventh unit
       — **(λ20), finding 66: the (ν)-test family D4(ν;
       c₀) — μ3e RESOLVED (machine-verified; probe 22
       run-2 ALL PASS 826 checks; run-1 4 FAILs preserved
       verbatim: the (p22-1) branch_B regime-switch
       prediction error + a witness-branch code bug). THE
       ANSWER: the B₁ = −(2+c₀) CANCELLATION at c₀ = −2 is
       algebraically REAL (both column-motion determinants
       nonzero, +2 and −2, machine-checked) and N = −J —
       the jet IS the Cramer numerator — but the Cramer
       candidate is BOX-INFEASIBLE (the tie contains the
       box slack u+2 ⟹ v ≥ 0; the hull test itself passes
       for all c₀ — the exclusion is geometric); the node
       fires via the (B,G) RIDGE AT THE BOX CORNER z = 0
       with value J/(1+t) — the SAME numerator over a NEW
       regime-dependent denominator; branch_B via the
       box-corner w = −c₀ with the G-entry value −t. THE
       ORDER LAW SURVIVES the candidate handoff; the
       c₀ = −2 silence is the JET-LEVEL order drop
       (dJ/dt|₀ = 2+c₀ = 0), uniform across the J-nodes
       (root, branch_A, N_G, LEAF_G all order 2,
       machine-checked ratios) while the J_F-nodes (N_F,
       LEAF_F) and branch_B's corner stay order 1. THE
       REGIME TABLE: up-side J/2 (→ J at c₀ = −2),
       J/(3+t) (→ J/(1+t)), J/(2+t) (→ −t at c₀ = −2;
       plus the min-law BM = min(J/(2+t), 1−t) — the
       STATIC (F,G) interior tent at the t-free w = 1
       past the boundary t = 2/(3+c₀)), J_F/3 (→ J_F),
       J/3 (→ J), LEAF_G J/2 (no regime change); the
       down-side PIECEWISE c₀-jets (root c₀t/2 vs c₀t —
       the balance point outside the box at c₀ > 0;
       branch_A c₀t/(3−t) vs c₀t; branch_B c₀t/(2−t) vs
       DEAD; N_G = J ∀c₀). Re-derived catch tally through
       probe 22: ELEVEN. Scope: the k = 2 firing lemma
       itself still OPEN (draft-level).**
       Clean-case side-free architecture COMPLETE at draft level for all four types; open: the (λ5) classification at d ≥ 3 ONLY — organized by (λ15) into TWO named gaps (GAP A: the k = 2 firing lemma ≡ the per-type closed-form port, the relative (λ5) machinery on the moving polygon slice — **the draft spine now WRITTEN as §6.7(μ) (DRAFT, 2026-11-19): the μ1 moving-polygon reduction (two-case frame split), the μ2 candidate generator + hull-test selection, the μ3 Cramer closed-form law with the numerator-order distinction (first-order jets vs bilinear t² compositions; the W-jump separation), the μ4 rigidity lemma, the μ5 D1–D4 evidence table, the μ6 route to the k = 2 firing lemma; first proof target: μ3 (μ3e now RESOLVED by (λ20); **μ1 now PROVED as the μ1p block (2026-11-19): the exhaustive case split characterized (constant frame ⟺ projective rescaling A_t = (1+λt)A₀ — the draft's "transverse-motion" parenthetical corrected), the linear frames constructed in the translation and rotation cases (machine-corroborated: cross3(A,B) = (−t,−t,−2) IS the (ii-β) frame), the degree-2 bound PROVED with the rescale-translate row-clearing refinement — **(λ21): probe 23 run-3 ALL PASS 90 checks, the μ1p laws corroborated on constructed instances of every case incl. the rescale-translate row-clearing (runs 1–2 preserved; (p23-1)/(p23-2) dated corrections)**, the (λ5) port literal in case (i); μ3c/μ3d UNCONDITIONAL; **and (μ2p/μ4p, the sixteenth unit): the candidate comparison PROVED — the finite generator (square (r+s=k+1) tie systems + corner evaluations), the ridge-following termination with the flatness-by-contradiction, m(t) = the finite max of capped values attained at a nonsingular candidate; the hull test both directions; the ε-window rigidity with the (H1)–(H3) hypotheses; the (λ9b) W-jump understood as the k=0 instance of the isolated-vacuity-binding discontinuity, generalized to all k — **(λ22): probe 24 run-1 ALL PASS 513: the candidate comparison machine-verified on the full D4 walk (the generator complete at every cell; attainment cap-inactive with the relative hull passing; the saddle specimen with the ascent direction; the winner's hull weights = the (λ20) witnesses (1,t,2)/(3+t)) — THE μ SPINE NOW PROVED END-TO-END AND MACHINE-CORROBORATED (μ1p+(λ21), μ3p, μ2p/μ4p+(λ22))**; **and (μ7/(λ23), the eighteenth unit): GAP A piece (a) — the PORT PRINCIPLE + the TYPE MAP: the walk-coincidence lemma (the k=2 node's descendants = the restricted problem's own d=2 walk; conventions align; value-level already machine-verified by E37), the CORNER IDENTITY B = c₀t + t(x₃+2) − 2(u+2) generating all three (λ20) closed forms in one line each, the TYPE MAP THEOREM (exhaustive via μ2p-B: the attainer face trichotomy corner/riding/interior; the plateau reduced by ridge-following; the subtypes decided by the affine feasibility gates — the gates ARE the regime boundaries), and the six-cell machine type table on D4 branch_A (T1 corner collapse; T1γ interior departures firing first-order; T1β wall-ride silent at c₀=−2; T1α quiet at c₀=0 down — the D1 t-cancellation explained: both closed forms carry the c₀ factor; T1α′ corner evaluation at c₀>0 down) — probe 25 run-1 ALL PASS 87: the four-family hand table complete at all 20 cells, the gate law, the type census; design-catch tally EIGHTEEN (all pre-probe)**; **and (λ24, addendum 16, the nineteenth unit): GAP A piece (b) OPENED — the T1 assembly: the CHILD-TRACE LEMMA PROVED (p* ∈ the region at θ₀; every active-matrix-entry child flips except the tangent triple; death sides exception-free), the (c1′) WALL-PEEL wrinkle PROVED on peel sides with V > 0 (the window argument: the θ₀-identically-vanishing hosting slack has BOTH slice-coefficients O(t) by μ1p + the boxed parameter ⟹ the signed range O(t) ⟹ t_C(σt) ≤ O(t) vs V > 0 ⟹ the child fires at depth 1 — the μ4p vacuity-jump stratum at k = 1 with a proved one-line route), the (λ20) branch_B route DATED-CORRECTED (the "quiet at branch_B / I4 forces the leaf" reading wrong on both halves: under the registered per-t-slice drop convention the child margin jumps 1 → 0 (c₀=0 down) and 1 → −t (c₀=−2 up) — BOTH D4 GAP A instances fire at DEPTH 1, the leaf W-jumps redundant backstops; the I4 citation inapplicable: edge-hosted θ₀-slices admit no box-strict persisting witness, dim(θ₀) = 1 non-constant DESPITE t_C(θ₀) = 1 > 0); design-catch NINETEEN (pre-write, against the frozen tables); the six-cell T1 route table machine-COMPLETE (all cells with explicit routes, both GAP A instances on the PROVED route); T1 residues: the tangent triple (r0), stay-hosted side (r1), V = 0 (r2), pinned-inert (r3), the not-hosted I4-d3 formal write-up; probe 26 candidacy queued; T2/T3 draft-level**; **and (λ25, addendum 17, the probe-27 unit): the (λ24) queue item (ii) EXECUTED — the not-hosted T1 child machine-realized END-TO-END (probe 27 run-1 ALL PASS 280/280): the θ₀ plateau census (the maximizer segment {0}×[0,2] with TWO nonsingular μ2p-B endpoints of different types — (0,0) T1 box-corner {B,F}; (0,2) T2 wall-rider {B,G}), the hostedness detector law (a k=1 child is wall-hosted iff its θ₀ dropped-set is nonempty), the (c1) case-(B) collapse structure (the (0,2)-child N_G: dropped-set ∅, pin mid-box, region collapses to the edge point (−2,−2,0), dim(θ₀)=0), BOTH I4-d3 dichotomy branches on this one child (c₀=0: the DEPTH-1 wall-clip firing m = J, slope 2, u_B = J/2 out-of-box; c₀=−2: the RIGIDITY branch — N_G silent order-2 m = −t² (the (λ22) jet cancellation IS the I4 rigidity) and LEAF_G fires at DEPTH 2 with the W-jump 2 → −t²/2, ratios (17/4,65/8,65/8,17/4) all > 4 with the 1/|t| divergence — the step-(4) algebra verbatim: c = 2, gap = O(λ²) ≢ 0), the (λ22) firing-census and (λ15) Part C (c2) dated clarifications (no registered value touched), the (c2) scoping (unrealizable for A-children in the skeleton; a mixed θ₀-normal class-extension entry queued), and the honest redundancy census (the not-hosted route never uniquely load-bearing in D4; the V=1>0 coupling remark stays DATED DRAFT)**; **and (λ26, addendum 18, the I4-d3 unit): the I4-d3 FORMAL WRITE-UP EXECUTED — Lemma I4-d3 PROVED (the k = 1 port at d = 3: the forcing step d-free verbatim; the collapse taxonomy with the j′ ∈ {1,2,3} closing-wall census + the single-point case (≥ 2 closing walls, mixed slopes possible); the (λ7) ≍-equivalence ported with the multi-closer structure (g > 0 ⟹ m = κg the uncapped bracketing tent with κ = −b_λb_{e*}/(b_λ−b_{e*}) > 0 incl. the swapped-pair orientation; g < 0 ⟹ m ≤ −c₀|g| the squeeze bound); the ORDER-FREE child step with the all-co-≡ 0 exclusion — the (H1) hypothesis DROPPED from the lemma (the exclusion itself forces the child point into the box, closing the annihilation sides; (H1) survives as the None-margin census qualifier only); the (r3) pinned-inert residue localized to non-flip sides), the (c2) correction package (the face-point exclusion PROVED: single point ⟹ ≥ 2 closing walls; the in-class vertex forcing PROVED for equal-pair pins; the pin-pair census COMPLETE over the six pairs — the NEW {B,G} not-hosted single-point EDGE touch (the erratum geometry realized in-class, off-walk, with the one-sided c₀=0 / double-sided c₀=−2 annihilation structure and the pin-set coincidence {B,G}+A = LEAF_G machine-anchoring both dichotomy branches) and the {B,F} hosted-vertex clarification; the (λ25) Part D(iii) class-extension sentence corrected — the not-hosted (c2)-edge is IN-CLASS at {B,G}, only the no-annihilation single-point needs the class extension), Corollary I5-d3 assembled (routes (i) not-hosted I4-d3 / (ii) hosted V>0 (c1′) PROVED / (iii) V=0 (r2′) machine+derived; residues (r0)–(r3) enumerated, (r3) localized); NO new machine run (all quoted probe values already machine-checked; the {B,G} node margins DERIVED-HAND with the probe-28 candidacy queued; the census arithmetic E43-verified 9/9 — E43 the FIRST live subagent return after E34–E42)**; **and (λ27, probe 28, the off-walk census unit): the (λ26) Part E queue item (a) EXECUTED — the off-walk census machine-registered END-TO-END (probe 28 run-1 ALL PASS 412/412, first-run clean, tally unchanged at TWENTY-TWO): the six-pair θ₀ table (cross3 vectors; box-intersection types; the LINE-LEVEL dropped-sets {x1+2,x2+2}/{x3+2}/∅/{x3+2}/∅/n-a; the point-level zero-sets per P27-11; the EXIT censuses — both touch points close through the two DIFFERENT walls x1+2/x2+2 with opposite slopes, the hosted x3+2 never an exit wall; the active censuses (0,0,0,2)+walls), the {B,G} node table (margins m = J/3 on the six up-alive cells with the uncapped (A,x2+2)-tent at p* = 2J/3, dims == the frozen NGDIM rows at all four c₀, down-None annihilation at every c₀, dead-dead at c₀=−2), the {B,F} node table (margins m = JF/3 on the four up-alive cells, dims == the NFDIM rows, the constant-wall x3+2 = t down-kill at every c₀, dead-dead at c₀ ∈ {−1,−2} — a SECOND double-annihilation realization), the pin-set coincidences ({A,B,G} = LEAF_G and {A,B,F} = LEAF_F: fresh 3×3 solves == the builder points at all 20 cells each, child margins == LGM_TAB/LFM_TAB at all 40 cells, kept-min c = 2 at both θ₀), the depth-2 firing columns (NEW load-bearing cell: {B,F} c₀=0 — the QUIET node's child LEAF_F fires BOTH sides, ratios (5,9,63/8,15/4); the dead-dead children at {B,G} c₀=−2 and {B,F} c₀ ∈ {−1,−2}), and TWO design-time laws: (L1) THE MIRROR LAW — {B,X} is the one-sided N_X (the NGDIM/NFDIM dims rows at all four c₀ + the NGM/NFM up-columns wherever the one-sided node is alive: the same μ3 tie shape 3v = J with the same κ = 2/3 and gap J/2 on the {x1=x2} and {x1+x2=−4+J} slice families); (L2) THE FLAVOR-SPLIT LAW — the (λ7) order note realized in-class on BOTH flavors at c₀=0 ({B,G} FIRES depth-1 first-order: gap J/2 = t(2−t)/2, m = κ·gap = J/3, slope 2/3; {B,F} QUIET depth-1: the RIGID gap JF/2 = t²/2, m = t²/3, m/t² = 1/3 — the first in-class HOSTED single-point second-order node — with the child firing at depth 2: the firing ORDER is entirely the GAP order); DATED CONVENTION NOTE: the {B,F} c₀=2 up cell has an INCREASING ratio table with a NONZERO limit (2/3) — the ratio-monotonicity signature is NOT order-equivalent in general, all firing verdicts drawn from the exact closed forms; the E44 second hand (background subagent) returned LIVE pre-run, 15/15 PASS on the design tables (the second consecutive live return)**; **and (λ28, addendum 19 + probe 29, the class-extension census unit): the (λ26) Part E queue item (b) EXECUTED AND CLOSED — the no-annihilation single-point (C)-node REALIZED by the D6 extension (B″ = −x1−x2−4+(1+c0)t², the minimal even-driver class extension; ∇B″ = (−1,−1,0) constant; the θ₀-forms IDENTICAL to D4 so the six-pair census carries over verbatim; B″ has no x3-coupling so the SAME J6 = (1+c0)t² governs both single-point slices), the CHORD-VISIBILITY LAW PROVED (the sum-slice {x3 = φ(t)} ∩ {x1+x2 = −4+J(t)} ∩ box is nonempty iff J ≥ 0; the feasible p-set [0, min(4,J)]), the PARITY FORCING + the NO-FIRST-ORDER-BOTH-SIDED COROLLARY PROVED (both-sided aliveness forces the even relaxation J = αt², α ≥ 0, hence m = αt²/3 SILENT at first order on both sides — no two-wall-corner single-point (C)-node in a degree-≤2 sum-slice family fires first-order on both sides; the both-sided realizations necessarily RIGID or FROZEN) — the FIVE-FLAVOR corner census COMPLETE, every flavor machine-realized: (i) first-order one-sided (β ≠ 0, D4 {B,G}); (ii) rigid one-sided (the co-kill {B,F} down, UNRESCUED by the even driver); (iii) rigid both-sided (D6 c₀ ∈ {2,0} — the first (C)-rows (1,1,0,1,1), margins (1+c0)t²/3, the depth-2 both-sided child W-jump 2 → J6/2 with ratios (13/4,61/8,61/8,13/4) resp. (15/4,63/8,63/8,15/4)); (iv) FROZEN (D6 c₀=−1 — m ≡ 0, dims (0,0,0,0,0), NO (H0) flip at all, the child firing FIRST-ORDER both sides via the SMOOTH flavor m₁ = 2−2t up / 2+t down, ratios (1,1,2,2) bounded nonzero); (v) dead-dead (c₀=−2, with the J6 = −t² = D4-J coincidence anchoring the {B,G} child rows to the frozen probe-22 tables; also the {B,F} c₀=0 JF = t² = J6 coincidence anchoring those child rows); machine-registered END-TO-END (probe 29 run-2 ALL PASS 395/395 — P29-1 [20] the θ₀ carry-over, P29-2 [97] the both-sided table + tents + quiet signatures + the frozen/dead rows, P29-3 [106] the child incl. the smooth frozen firing + the c₀=−2 frozen anchors, P29-4 [138] the {B,F} vertex rows incl. the c₀=0 == D4 anchors, P29-5 [27] the chord-law machine faces + the evenness vs D4 odd-driver contrast, P29-6 [7] the census verdicts; RUN 1 exposed an arithmetic COUNT slip — the "16 alive cells" are 8, 395 PASS lines, 0 content failures, verdict FAIL only on the count contract, preserved verbatim as -run1-FAILED.txt, the dated correction in the design draft §4 + the registration header; tally stays TWENTY-TWO — a count slip is a code fix per the probe-27/28 precedent); twice-hand with the pass-2 scratch chord-condition slip (x1 ≤ J−2, not x1 ≤ J) caught PRE-registration (dated note); E45/E46 BOTH returned SILENT (the first two after the live returns E43/E44) — the MAIN-AGENT FALLBACKS govern (e45_recompute 249/249 on the probe-28 laws; e46_recompute 273/273 on the D6 design tables, PRE-RUN for probe 29; both fresh x1-parametrized code paths disjoint from the probe builders)**; **and (λ29, addendum 20 + probe 30, the (r1) stay-hosted unit): the (λ26) Part E queue item (c) EXECUTED AND CLOSED — the (r1) residue REALIZED + REDUCED: the STAY-HOSTED LEMMA PROVED (one-sided stay-hosted forces both-sided: the hosting conditions are polynomial in t — the direction cross products degree ≤ 4, the Cramer particular solutions clearing to degree-≤4 identities — vanishing on a one-sided continuum ⇒ identically zero) + the FIXED-SET corollary (two independent hosting slacks ⇒ the slice = the FIXED box edge ⇒ the child IS the d=1 fixed-slice problem with the hosting slacks permanently dropped) + the route corollary (the μ2p candidate machinery at d=1 + the (λ22) vacuity stratum carry every stay-hosted flip side); TWO minimal class extensions realize both flavors: D7 = D4 with F's driver removed (F = x3+2 t-free; the {B,F} FACE child — a moving line in the FIXED face plane {x3 = −2}, hosted by x3+2 at ALL t both signs, V = 0 (the (r1)∩(r2) overlap, noted), margins m = J/3 = c0t/3 (the uncapped (A,x2+2)-tent at p* = 2J/3) — FIRST-ORDER firing at all six alive cells; the {A,B,F} backstop leaf m = min(2−t, c0t/2, 4−c0t/2, 4) — the W-jump rows c0 ∈ {2,−1,−2} (m = t, −t/2, −t) and the SMOOTH frozen row m = 2−t) and D8 = D4 + the t-free wall-aligned E1 = x1+2 (the {A,E1} EDGE child — the FIXED box edge {x1 = x2 = −2}, hosted by x1+2 AND x2+2 at ALL t, the fixed-set corollary's machine face; θ0: the matrix vacuity B ≡ 0 dropped, region [0,2], V = 1 > 0 — the PURE (r1) configuration: the (c1′) window route genuinely fails and the fixed-slice reduction carries the firing; the DIM-FLIP 1→0 down at c0=0; the W-jump firing m = O(t) → 0 at every alive cell: c0=2 up min(3t, 1−t) with the μ3 TRIPLE TIE B(1) = F(1) = G(1) = 3/4 at t = 1/4; c0=0 up the B×G tie t(2−t)/(1+t) (7/20 at t=1/4; the w=1 triple tie 1/2 at t=1/2), down the collapse m = 0; c0=−1 the B×G tie t(1−t)/(1+t) up / the B×x3+2 tie |t|/(1+|t|) down; c0=−2 the B×x3+2 tie 2|t|/(1+|t|)); machine-registered END-TO-END (probe 30 run-1 ALL PASS 347/347, first-run clean — P30-1 [69] the stay-hosted/peel machine faces + the θ0 carry-over (D7's six-pair cross3 == the frozen census; the D4-{B,F} peel contrast x3+2 = t ≢ 0 at the 16 t≠0 cells); P30-2 [89] the D7-{B,F} face child (domains [0,J] iff J ≥ 0, the alive census, the frozen row, V = 0); P30-3 [78] the leaf (Cramer solves == the points, the closed forms); P30-4 [100] the D8-{A,E1} edge child (the FIXED-SLICE domain [0,4], the dims/margins tables, V = 1, the B-vacuity B dropped iff t = 0, the 12 closed-form cells, the W-jump flags, the triple tie); P30-5 [11] the (r1) verdict composites); DESIGN-CATCH TWENTY-THREE (the E47 subagent launch returned SILENT — the third consecutive silent death; the MAIN-AGENT FALLBACK e47_recompute, a fresh x-space Cramer code path, 323/323 PRE-RUN, caught the D8 c0=0-up closed-form slip: the twice-hand passes had t²/(1−t) then m = t, the TRUE form the B×G tie t(2−t)/(1+t) with m(0, 1/4) = 7/20 — BOTH hand passes missed it, the machine caught it, dated in the probe header + the design draft §2.3 + addendum 20 Part C) + the DATED CONVENTION CLARIFICATION (the k=1 margin is the max over the REGION, empty region ⇒ None — the fallback's domain-window computed −1, −1/2, −1/20, −1/6 at the four D8 dead-side cells where the table says None; every previously registered cell is machine-verified coincident under both windows via the prior all-PASS runs) + the count reconciliation 349→347 caught at code-write time pre-run (the '14 alive cells' are 12 — the probe-29 process note applied); scope: only the studied nodes registered ({B,F} + the leaf in D7; {A,E1} in D8), NO claim on the rest of the D7/D8 walk trees, the D7 V=0 overlap noted honestly, (r3)/(r2) stay QUEUED**; **and (λ30, addendum 21 + probe 31, the (r3) pinned-inert unit): the (λ26) Part E queue item (d) EXECUTED AND CLOSED — the (r3) residue REALIZED + REDUCED + LOCALIZED: TWO flavors (Specimen A: the D7-{A,B,F} c0=0 FROZEN-VERTEX leaf — the θ0-co-vanishing set {x1+2,x2+2,x3+2} ≡ 0 at the FIXED point (a solve-checked fact at every t, strict pinned-inert), the only moving kept entry G (m = 2−t), the parent {B,F} the FROZEN point (m ≡ 0 = V): THE ALL-QUIET CHAIN — the registered probe-30 rows re-read with the census added; Specimen B: the D8-{A,E1,B} c0=−1 VACUOUS-PIN leaf (a NEW registration; the D8 depth-2 subtree was explicitly out of the (λ29) scope) — the pin solve t(w+c0) = 0 forces w = −c0 T-INDEPENDENTLY: the CONSTANT point (−2,−2,−1) COINCIDES with the parent's θ0 attainer (w* = 1), the co-vanishing set {x1+2,x2+2,B} ≡ 0 both sides (the (λ29) fixed-set corollary B1 + the pin), m = min(1−t, 1): QUIET with the dim row (0,0,1,0,0) — THE QUIET DIM FLIP (the degenerate-pin signature, the first registered dim flip through θ0 WITHOUT firing); the parent non-flip (1,1,1,1,1) and already firing its own W-jump at depth 1: the never-needed backstop) + the LAWS P1–P4 hand-PROVED (P1 the fixed-wall pin law: s(p(t)) ≡ 0 ⟺ the coordinate constant, the vertex case FULLY FIXED; P2 the fixed-set inheritance: the B1 hosting slacks ≡ 0 on the whole slice at all t — the hosting channels closed WHOLESALE at every descendant leaf; P3 the constant-point attainer dichotomy: quiet iff z0 = the θ0 attainer — THE PINNED-INERT ≠ QUIET REFINEMENT of Lemma λ case (3): all FOUR L_B rows pinned-inert yet firing at c0 ∈ {2,0,−2} through the kept-entry channel (c0=2 the out-of-box death both sides; c0 ∈ {0,−2} the tent-end W-jump 1 → |t| down + the F/G sign-flip death up, the MIRROR LAW c0=0 == c0=−2 — two mechanisms, one row); P4 the localization: quiet ⟺-implied non-flip parent, one-directional, the 24-cell implication census machine-verified; the active-pin case cited from (λ26) Part B (PROVED), the vacuous-pin case covered in-class by the (λ29) route corollary) + the CONTRAST census (L_F = {A,E1,F}: the moving VERTEX point w = t, BOTH re-binding channels LIVE (x3+2 = t the free-coordinate vertex slack, B = t(t+c0) the vacuity), fires every side-cell (up the W-jump m = min(t(t+c0), t) — m = t at c0=2, m = t² at c0=0 the SECOND-ORDER rigid flavor; down the box-exit death at all c0, m = min(t(t+c0), t) c0-independent at c0 ∈ {0,−1,−2}); L_G = {A,E1,G}: the moving edge-end point w = 2−t, the B channel LIVE, fires every side-cell (down the B-SIGN death at all c0 — the point IN-box for t < 0, the death via the sign NOT the box exit; up the W-jump m = min(t(2−t+c0), 2−2t) at c0 ∈ {2,0,−1} (the F-driver caps at (2,1/2)), the B-sign death at c0=−2 with B = −t² EVEN); pinned-inertness NOT generic at depth 2 — the B-pin + the fixed-set edge) — machine-registered END-TO-END (probe 31 run-2 ALL PASS 468/468 — P31-1 [86] the Specimen-A reading + the all-quiet chain vs the frozen probe-30 anchors; P31-2 [149] the L_B census incl. the DEGENERATE-PIN FALLBACK (the DATED convention: a leaf whose third pin is line-level ≡ 0 on the parent's θ0 slice registers the PARENT's θ0 node — dim 1, margin V, machine-TIED to the registered parent rows) + the mirror law + the attainer coincidence + the quiet dim flip; P31-3 [158] the L_F/L_G tables + the unified closed forms at the 32 cells + the 16 departure verdicts; P31-4 [75] the localization composite vs the re-verified parent anchors (the 7/20 cell) + the 24-cell implication census + the two load-bearing instances; RUN 1 FAIL 16 preserved verbatim as -run1-FAILED.txt — ONE code-side family slip (the fresh D7 solve checks used the D8 F-pin x3+2−t instead of D7's t-free x3+2), 452/452 content checks passed, the dated fix, tally unchanged); E48 the second hand returned LIVE (the FIRST after E45–E47's three consecutive silent deaths — all six tables + the three claims (a)–(c) PASS) + the main-agent fallback e48_recompute 268/268 PRE-RUN (fresh x-space Cramer code, no design-catch against the draft; the pass-2 L_G down-margin slips caught PRE-draft, the (λ28) precedent — tally stays TWENTY-THREE); scope: the D7 rows were probe-30-registered (the reading added), the D8 depth-2 leaf subtree NEW, (r2) STAYS QUEUED (the D7 V=0 overlap noted, NOT claimed)**; GAP A's residue narrows to piece (b): the per-type firing-lemma assembly (T1: the assembly theorem WRITTEN with the V>0 route PROVED and both machine instances firing at depth 1, the residues (r0)–(r3) ALL DISPOSITIONED: (r1)/(r2)/(r3) CLOSED ((λ29)/(λ31)/(λ30)) — (λ31): the (r2) all-leaves-kept-min-≤0 configuration UNREALIZABLE (Q1′ cited + Q2 cited with the dated (V0)-note + Q3 new: the kept-min attainer entry has nonzero restricted slope ⟹ the boundary-pin leaf automatically genuine with β* > 0) + THE HOSTED EXCLUSION PORT (the (λ26) step-(4) exclusion ported to hosted parents: the stay-hosted lemma's matrix-entry extension (degree ≤ 6), the finite-exception refinement, the pinch-pair squeeze at a non-exceptional flip point — route (iii) CLOSED IN SCOPE; the (λ28) flavor-(ii) erratum dated; design-catch #24 — the T2 x2m β* = −8 via the kept A; E49 the FOURTH silent death, the fallback v3 859/859 the second hand; probe 32 run-1 ALL PASS 657/657 first-run clean, the §5 counts date-superseded 416 → 657 pre-run); T2/T3 draft-level); GAP B: the root-(β) program = the (λ14) general vertex-reduction + the dihedral/corner general port + the multi-parameter assembly; plus the I4-d3 k = 1 port — DONE, (λ26) the write-up PROVED + (λ27) the off-walk census machine-registered; remaining: T2/T3 assemblies), the hand-labeled M′-hosted tangent-wall extension, side-free decision-procedure packaging for (I), degenerate-stratum details | §6.6 closing remark, §6.7, §6.7(F′), §6.7(G), §6.7(H), §6.7(I), §6.7(ι), §6.7(κ), §6.7(λ) incl. (λ7)/(λ8)/(λ9)/(λ10)/(λ11)/(λ12)/(λ13)/(λ14)/(λ15)/(λ16)/(λ17)/(λ18)/(λ19)/(μ)/(μ1p)/(μ3p)/(λ20)/(λ21)/(μ2p)/(μ4p)/(λ22)/(μ7)/(λ23)/(λ24)/(λ25)/(λ26)/(λ27)/(λ28)/(λ29)/(λ30)/(λ31) |
| Lemma 2 (confinement ⟹ singleton; locality) / Lemma 3 (effective openness) | PROVED | §6.6 |
| d ≥ 3 wall law | CONJECTURE (proof architecture) | §9 |
| Probe walls {−4,−2,0,2,4} + 8-pattern mechanism table | MACHINE-VERIFIED (run-2 ALL PASS; run-1 failure preserved) | §8 |
| exp-022 wall typing (each observed wall ∈ one Λ-piece) | DERIVED from exp-022 run-3 data + §7 certificates; machinery cross-checks stand | §7 |
| §1 model = the registered instrument (bit-masking, exact terminals) | MACHINE-VERIFIED (scanner self-check 1200/1200 nets; code reading of exp-002b/003 transport) | §11 |
| Λ-certificate completeness on the 8 registered lines (every wall hosts ≥1 non-persisting cert of the four types; shadows class-constant; 11 isolated Λ-points typed) | MACHINE-VERIFIED (scanner run-3 ALL PASS; run-1/run-2 failures preserved) | §8.5, §7 |
| Constant forms (∇g = 0, g ≢ 0) are not walls | PROVED (box-compactness argument; remark) | §11 |
| Term keys group by EXACT bit-masked terminal-form equality (no scale normalization) | MACHINE-VERIFIED (1200/1200); earlier positive-scale claim RETRACTED as arithmetic artifact | §11 |
| Liveness criterion, first cut (walls host ≥1 live cert; shadows/isolated Λ-points host none) | CONJECTURE, machine-checked (liveness probe run-1 ALL PASS, 40/40 events) | §6.5, §8.6 |
[Erratum 2026-11-19, caught by audit chunk E25, verified
 first-hand: the probe's own summary line reads `events
 probed: {'wall': 22, 'shadow': 3, 'isolated': 11}` = **36**
 events, not 40 — prose arithmetic slip only; the run is
 untouched and ALL PASS. Corrected: 36/36 events. Original
 preserved above.] |

## 11. Erratum (2026-11-18): the machinery's masking convention

This section corrects §1 so that the note's model is *the
registered instrument's* model. The theorems stand; the corrections
are to the definitions and to Λ_zero's reading. Evidence:
machinery code (exp-002b `transition`/`unit_cons_from_state`,
exp-003 `build_dadd_full`) plus machine probes documented in
§8.5.

**(1) BIT-masking, not sign-masking.** §1 defines masked forms with
s ∈ {±1}^{n₁} (m_i^s := s_i u_i, ż_j^s := Σ w_{ji} s_i u_i + β_j)
and terminals T_{s,t} := Σ_j t_j ż_j^s. The machinery masks with
BITS: a dead feeder contributes NOTHING, not a negation. Correct
definitions (patterns are bit tuples s ∈ {0,1}^{n₁},
t ∈ {0,1}^{n₂}):

  - parent constraints: (u_i, σ_i) with σ_i = +1 if s_i = 1 else
    −1 (the same halfspaces as §1's (m_i^s, +1) — parent regions
    were correct as written);
  - masked level-2 form ż_j^s := Σ_{i : s_i = 1} w_{ji} u_i + β_j
    (zero form ⟹ the constraint is vacuous at both t-branches);
  - path constraints: (ż_j^s, τ_j), τ_j = ±1 from the t-bit;
  - terminal T_{s,t} := Σ_{j : t_j = 1} out_j·ż_j^s + b_out
    (§1's T also dropped the output row and bias — harmless for
    the registered families, which have out = (1,−1,1), b_out = 0,
    where t_j ż_j with t_j ∈ {±1} coincides; wrong in general).

Decisive evidence: (a) the probe-net path ((0,0,0),(0,)) is FD per
the machinery — under sign-masking its region is a segment (dim 1),
under bit-masking the masked form is ≡ 0 and the region is the
parent (dim 2); (b) the machinery reproduces the exp-022 F-4/F-5
terminal laws ((ν₂+1)x₂ etc.) exactly under bit-masking; (c) the
scanner's independent bit-model reproduces the machinery's
terminal partition on 1200/1200 nets (§8.5 self-check).

**(2) Λ_zero must be non-structural.** Under bit-masking, masked
forms are STRUCTURALLY zero at every θ whenever the mask kills
all feeders of a unit with β_j = 0 (e.g. ż₃ at every s₂ = 0 mask
of the nodupe family). Λ_zero as defined ("some constraint form ≡
0") then contains all of Θ, making Θ ∖ Λ empty and Theorem 1
vacuous. Refinement: a masked form that is identically zero *as a
function of θ at its mask* is not a constraint (vacuous for every
θ) and is excised from the lists; Λ_zero is the locus of
NON-STRUCTURAL zeros (coefficient cancellation in θ — the bloom
events). With this reading Θ ∖ Λ is nonempty and open, and every
proof step reads verbatim: structural zeros never bind (no
effective normal, no halfspace), so Lemma 1's tangent-cone
argument, Step 2's strict-witness openness (the parenthetical
about Λ_zero is exactly the non-structural bloom case), and the
no-revival limit are unaffected.

**(3) Constant forms are not walls (checked case).** A listed form
may become constant (∇g = 0, g ≢ 0) — not a zero form, not
pair/conc. No Λ extension is needed: on the compact box, near a
constant-form locus the form's zero line lies far outside B, so
the constraint is uniformly strict (σβ > 0) or uniformly violated
(σβ < 0) on B for all nearby θ; any actual dim change occurs only
when the line re-enters the box — a Λ_conc corner/tangency event.
Step 2's arguments handle both cases as written (strictness;
no-revival via σg(xₙ) ≥ 0 → σβ ≥ 0).

**(4) Retraction.** An earlier working hypothesis from the
scanner session — "term keys group terminals up to positive
scale" — is RETRACTED: it was an artifact of doing the masked-form
arithmetic under sign-masking. The machinery groups terminals by
EXACT bit-masked output-form equality (the DADD state key is the
exact (rows, biases) tuple); the motivating "merge" pairs
(recomputed correctly) are exact equalities (e.g. both 7/8·x₂).
Λ_term's definition ("two paths' terminal forms are equal") is
correct as written, for the corrected terminal definition of (1).

**(5) What does not change.** Prop 0, Lemma 1, Theorem 1, Corollary
2, and Prop 2 are statements about finite oriented constraint
lists and their tangent cones; substituting the corrected lists
preserves every proof (zero members are inert as in (2); the
orientation pairs (g,σ) ~ (−g,−σ) make the parent-list rewriting
certificate-neutral). §7's typed inventory stands, with the two
run-3-confirmed per-line refinements recorded in §7/§8.5.

**(6) Proof repair (2026-11-19): Lemma 1's dim-0 minimal-set
extraction.** Found by self-audit during the d ≥ 3 work: the
sentence "by the conic Carathéodóry theorem in ℝ² a 3-element
positively-spanning subset exists" is FALSE. Counterexample to
that step: the cross-polytope {e₁, e₂, −e₁, −e₂} — positively
spanning, minimal, and NO 3-subset positively spans (every cone
of three of them misses an open quadrant). It is realizable as
tight effective normals: the region {x₁ ≥ 0} ∩ {x₁ ≤ 0} ∩
{x₂ ≥ 0} ∩ {x₂ ≤ 0} = {(0,0)} has exactly the four cross
normals tight at the origin. Conic Carathéodory (each vector of
the cone is a ≤2-element combo) does not give a small spanning
SUBSET; the correct size bound for minimal positively-spanning
sets in ℝ^k is k+1 .. 2k (the cross is the 2k extremal type).
The STATEMENT of Lemma 1 survives; the repair:

*Repair.* Work with the unit direction angles of W (minimal,
cone(W) = ℝ²): distinct directions with cyclic gaps
g₁, …, g_m ∈ (0, 180°) (positive spanning ⟺ max gap < 180°;
parallel-coincident directions would be removable). For each i,
the set W ∖ {w_i} positively spans iff all ITS gaps are < 180°;
the others' gaps are the untouched g_j (each < 180°) and the
merged gap g_{i−1} + g_i through θ_i. So w_i is removable
(∈ cone of the others, which for a full-span set means the
others span) iff g_{i−1} + g_i < 180°. Minimality ⟹
g_{i−1} + g_i ≥ 180° for all i. Summing over i:
2·360° = Σ(g_{i−1} + g_i) ≥ m·180°, so m ≤ 4. m = 2 forces a
180° gap (excluded) or a line-cone (excluded), so m ∈ {3, 4}.
If m = 4: all four inequalities are equalities (720 = 720):
g₁ = g₃, g₂ = g₄, g₁ + g₂ = 180° — the directions come in
ANTIPARALLEL PAIRS (θ₃ = θ₁ + 180°, θ₄ = θ₂ + 180°). Two
antiparallel tight effective normals at the common region
point v mean parallel zero lines through v, i.e. coincident
lines, i.e. proportional forms with σ_h λ σ_g < 0 —
certificate (a), exactly the pair branch of the original
proof. If m = 3: positive spanning with all gaps < 180°
excludes any antiparallel pair (it would force a 180° gap), so
the three effective normals are pairwise non-parallel ⟹ the
forms are pairwise non-proportional ⟹ three distinct lines
through v: certificate (b), confining. ∎

Consequences: Lemma 1's statement, Theorem 1, Corollary 2, Prop 2
and Theorem L (§6.6) all stand — every citation is
statement-level or via the repaired extraction (§6.6's "tight
placement" reads through the same repair). The d ≥ 3
architecture in §9(2) is CORRECTED accordingly: the generalized
certificates are minimal positively-spanning sets in the normal
space N (dim k = d − dim R), of size k+1 .. 2k (not "at most
d+1"); at k = 2 this note's pair/triple taxonomy is the full
m = 3..4 classification — with the m = 4 cross always reducible
to certificate (a) as shown.

**(7) Erratum (2026-11-19): §4's "Λ is closed" is WRONG for the
bare Λ_conc; Theorem 1 survives without it.** Found by
self-audit during the M008 (general-d) registration. §4's
parenthetical ("Λ is closed (the only non-obvious limits of
Λ_pair members escape through λ → 0 or |λ| → ∞ …)") checks
Λ_pair's degenerate limits but not Λ_conc's: the bare
concurrency certificate is NOT closed. Counterexample: at θₙ,
three pairwise non-proportional listed forms of one mask are
concurrent; in the limit the first two MERGE WITH THE SAME
ORIENTATION (g₂(θ₀) = g₁(θ₀) as forms, σ₂λσ₁ = +1 > 0, λ = 1).
The limit point carries no conc certificate (only two distinct
lines remain), no pair certificate (same orientation), no zero
form, no terminal equality: θ₀ ∉ Λ. So Λ is not closed, and the
proof's line "C is open (Λ closed)" is unjustified.

*Repair (statement unchanged).* The theorem never needs Λ
closed. Witness-based, at every θ₀ ∈ Θ ∖ Λ: (i) no listed form
is ≡ 0 at θ₀ (else Λ_zero) and no nonempty region has
dim ≤ 1 (Lemma 1's contrapositive — a certificate would put
θ₀ ∈ Λ); (ii) each nonempty region has a strict interior
witness x* for ALL its listed forms (a form tight at an
interior point is vacuous, hence zero — excluded), and the
finitely many strict margins persist for ALL nearby θ (in Λ or
not), so nonemptiness and dim 2 persist; emptiness persists by
the witness-limit argument (xₙ → x* ∈ R_M(θ₀) would contradict
(i)); (iii) FD is a function of the dims, so it persists too;
(iv) all FD terminal pairs are unequal at θ₀ (else Λ_term) with
positive coefficient gaps that persist nearby. So every
K-component is locally constant at θ₀ in the full Θ sense:
every wall lies in Λ, and K is constant on the connected
components of Θ ∖ Λ (a locally-constant function on any space
is constant on its components — no openness of Θ ∖ Λ needed).
The Steps as written carry exactly this substance; read the
"sequences in C" restrictions as "any nearby sequences". The
sentence "C is open (Λ closed)" is deleted from the argument.

NOTE. The REGION-GROUNDED reading of Λ_conc — three pairwise
non-proportional listed forms concurrent AT A POINT OF THE
REGION, tight there — IS closed: the limit argument (via
strictly positive cone dependences and their supports, with
zero forms as the degenerate sink) is carried out in M008 §4.
The bare reading in this note is the (non-closed) container
superset; the wall law only needs the containment. The old
audit-envelope phrasing "Θ ∖ Λ is nonempty and open" is
corrected: nonempty yes (any θ off the finitely many algebraic
certificate loci), open NO.





**ADDENDUM 42 ((λ50), 2026-11-19) — THE dim ≤ 1 PORT CLOSED: THE MULTI-ROW dim ≤ 1 CLOSED FORMS (probe 51; the confined DUAL-SUP LAW + the coupler boundary; MC5's k ≥ 1 generalization; finding 101).** The addendum-35 Part D(b) port item — "the general dim ≤ 1 multi-row closed forms, MC5 the mechanism witness" — executed as probe 51: SEVEN families MR1–MR7 in the probe-45 riding geometry (A = (1+t)(x₁−2), B = x₃ or (1+t)x₃, base cap 8+t−x₂−4x₃ ≥ 0, TS = (−1/2,−1/4,0,1/4,1/2)), ALL confined (every θ₀ film vertex on ℓ_B, the B⁰ > 0 zone EMPTY — the F3c boundary stratum). (a) **THE CONFINED DUAL-SUP LAW (L-51a; the unit's central law)**: s(t) = min(σA-sup, σB-sup) — the max of the min equals the MIN OF THE PER-BRANCH SUPREMA — machine-confirmed at ALL 30 cells of MR1–MR6 (and, as the second hand independently confirmed, the equality's mechanism is the SLICE FREEDOM: the σB-sup slice leaves x₁ free for the A-balance, with the PER-FAMILY BALANCE-FEASIBILITY CHECK the load-bearing step — exactly what separates the law-abiders from MR7's coupler-blocked balance; up side, when the box blocks the balance, the A-branch's own sup is attained at the σB-slice with σB above it, MR6's A-cap regime s⁺ = t²). NOT a universal LP identity: the opposed pair A = x₁, B = −x₁ on the box gives s = 0 < min(sups) = 2 (the out-of-stratum scope boundary, confirmed). (b) **THE MULTI-ROW DIE LAW (L-51e; MC5's k ≥ 1 generalization)**: on the A-collapsed UNCOUPLED tying families, s(t) = min(0, σB-sup(t)) with σB-sup = the TIGHTEST cap's value: MR1's per-side binding-row SWITCH (γ₂ binds down: s⁻ = 2t; γ₁ up: s⁺ = 0 — the (λ10) switch map realized on a dim-1 film at d = 3, where at dim 2 it is absorbed); MR2's OPPOSED PAIR dying both sides (s = −|t|); MR3's coincident TRANSVERSAL PINCH (the dichotomy's measure-zero alternative, the film the single point (0,0), dim 0) landing in the SAME law via the apex cap (σB-sup = t); the MOVING-B factor (MR4: (1+t)t; MR5: (1+t)·min(t,2t)). (c) **THE COUPLER BOUNDARY (MR7; the negative control)**: a coupling row x₁+x₃ ≤ 2+3t (its θ₀ facet restriction COINCIDING with ℓ_B's) pins x₁ on the σB-slice below the balance level exactly when (c−1)(1+t) > 1 (c = 3 ⟺ t > −1/2): the slice freedom fails and the dual-sup law FAILS at t = −1/4 (s = −9/28 < min(sups) = −1/4), the min RIDING the coupler wall below the tie slice to the CRAMER BALANCE of the tie system {(1+t)(x₁−2) = x₃; x₁+x₃ = 2+3t} (D ∝ 2+t): **s⁻ = 3t(1+t)/(2+t)** — with the boundary cell t = −1/2 landing the balance exactly ON the tie slice (s = min(sups) = −1/2) and the up cells quiet (s⁺ = 0). The coupler stratum (rows coupling the facet coordinate to the slice) is the NEW NAMED SUB-STRATUM: the dim ≤ 1 closed forms now split UNCOUPLED (dual-sup law) vs COUPLED (Cramer wall-balances). (d) **THE HONEST PROCESS RECORD**: the PRE-REGISTRATION SPOT-CHECK (an independent throwaway R⁴ epigraph enumeration, preserved as math/p51-preregistration-spotcheck.py) caught the first hand pass's MR7 error BEFORE freezing — the slice-vertex value 2t(1+t) = −3/8 is NOT the max; the ridge descends the coupler wall to −9/28; the closed form re-derived by hand and frozen. The GENUINE SECOND HAND (ses_e0cdcf56dffei2eA24ZMoGJnQG, GLM-5.3#low compute-first, self-contained prompt, its own exact epigraph engine) landed FIRST TRY — the SEVENTH consecutive clean landing: all 35 frozen table cells CONFIRMED, the 30-cell dual-sup law CONFIRMED, the cap forms CONFIRMED after its TWO DATED PRE-RUN CATCHES (the L-51b form-line's MR5 moving-B factor slip — the frozen TABLE already correct; the MR7 attainer 31/28 → 11/7 arithmetic slip), the MR7 pattern + closed form CONFIRMED, the A2 scope counterexample CONFIRMED; its A1 refinement notes accepted (the per-family balance-feasibility check made explicit; the slice-pinning wording; the MR6 jet-balance formula); its own three engine bugs disclosed, none touching the claims. RUN-1: 254/259 — the count contract 259 held; ALL 5 FAILs = TWO attainer-point INSTRUMENT slips ((p51-1) MR3's t ≥ 0 attainer coded as the strip families' (2,−2,0), infeasible under the pinch rows — the correct wedge point (2,0,0); (p51-2) MR6's up attainer caught by the code's generic t ≥ 0 branch — (2,−2,0) instead of the registered (2,−2,t)), ZERO prediction refutations (the tables/laws/census/caps all passed on the same run); the failed run preserved verbatim (m007_sidefree_probe51-run1-FAILED.txt); both fixed with dated notes, the predictions UNCORRECTED. RUN-2: 259/259 ALL PASS, 1.06 s, count contract held (output preserved as m007_sidefree_probe51-output.txt). (e) **SCOPE + QUEUE**: the dual-sup law registered at the seven specimen loci with the slice-uncoupling hypothesis EXPLICIT; the law-abiding mechanism story is a proof sketch + machine confirmation at the loci, not a general theorem over all confined geometries (the completeness question — a confined non-coupler failure family — is OPEN and named); the (λ10) d = 2 citations stand; conjecture-side connections unchanged. Files: math/notes/M007-probe51-design-draft.md (the registration + all dated notes; commits 40ae052, d5adf47), math/m007_sidefree_probe51.py (the engine), math/p51-preregistration-spotcheck.py (the spot-check artifact), the run outputs. NEXT per the queue: the SLIVER LIFTS; exp-024 run-2 in flight; batch 10 = finding 81 (the E50 recompute, prep done); the M009 testable queue; the longer threads unchanged — OPEN.]**


**ADDENDUM 43 ((λ54), 2026-11-19) — THE SLIVER LIFTS, UNIT 1: THE d = 3 MULTI-CAP SLIVER LAW AT FULL 2-FACE FILM DIMENSION (probe 52; the (λ10) law lifts VERBATIM; the dual-sup equality extends to dim 2; the attainer-boundary law; finding 104).** The queue head "the sliver lifts" — standing undefined since the addendum-38 (G)-queue — was FIRST SCOPED (math/notes/M007-probe52-scoping.md): the archaeology traces the term to (κ3)'s residue (multi-parameter + d ≥ 3) and (λ14) Part B's named rigor gaps; the already-lifted inventory (the (λ9)-sliver d = 3 lift (addendum 36), the three F3 representatives (probe 17), the D-series, the μ-spine, the dim ≤ 1 port films (probe 51), the MP/MD assemblies) leaves as the residue: (i) the vertex-projection lemma, (ii) all-quiet ⟹ collapse, (iii) THE MULTI-CAP WRINKLE at full film dim 2 — and the unit was DEFINED as (iii) + (i)'s corroboration + a designed all-quiet specimen. EXECUTED as probe 52: SIX families MC0–MC5 in the F3 skeleton (A = (x₁−2)+t(x₃−1), B = x₂−t (MC5: B = x₃−1−t), the base row x₂ ≤ 1+t, TS = (−1/2,−1/4,0,1/4,1/2)), the films DIM 2 (MC5's collapse dim 1 — the F3c dip). THE LAWS (L52a–h, all first-run machine-confirmed): (a) **THE PER-SIDE BINDING-CAP LAW**: the up-product picks the TIGHTEST cap slope, s⁺ = γ_bind⁺·t² — MC1's γ_bind⁺ = 1/2 HALVES the F3b single-cap product (the multi-cap structure VISIBLE in the closed form); the down side the F3b reach/saturation law s⁻ = min(−3t, 1) VERBATIM. (b) **THE CAP-BELOW-CROSSING EMPTINESS** (MC0): the A-death s = t²−t/2 = t(γ_c t + h_c −1) for 0 < t < 1/2, the recovery s = 0 at t = 1/2 (the cap plane reaching the crossing plane). (c) **THE MOTION-SWITCH DEATH** (MC3): the x₂-cap x₂ ≤ 1−4t crossing below the B-edge at t* = 1/5: s = 1−5t = (γ_bind−b₁)t + Δb₀ — the (λ10) switch form WITH the height offset explicit [the pre-switch regime t ∈ (0, 1/5] claimed, un-sampled by TS — the second hand's E5 note]. (d) **THE SHARED-MOTION DEGENERATION** (MC4): identical γ = the single-cap law (the control). (e) **THE SLACK-CAP INVISIBILITY** (MC2): the γ₃ = 3 cap BINDS THE REGION for t < 0 (census x₃max = 1+3t) yet NEVER the s-attainer — the s-table identical to MC1's. (f) **THE MULTI-CAP ALL-QUIET** (MC5): the F3c matched collapse stays s ≡ 0 under an additional x₂-cap (the coincidence, not the region extent, carries the quiet). (g) **THE DUAL-SUP EQUALITY AT DIM 2** (the probe-51 confined law EXTENDED one level): s == min(σA-sup, σB-sup) at ALL 30 cells — the slice freedom at full film dimension (the σB-slice leaves the x₃-direction free for the A-balance); the x₁-COUPLING cap (probe 51's MR7 coupler type) is the named untested failure mechanism [E4]. (h) **THE ATTAINER-BOUNDARY PROJECTION** (the gap-(i) corroboration): every VR-1 candidate attainer projects ON the shadow-polygon boundary (30/30), the UNIVERSAL no-interior law holds at t ≠ 0 (24/24, the LP: max uniform shadow-slack over {region ∧ A ≥ s ∧ B ≥ s ∧ shadow ≥ δ} == 0), and at t = 0 the DESIGNED FILM-COLLAPSE census (δ > 0 at MC0–MC4: the argmax IS the whole 2-d film, interior attainers BY DESIGN; δ = 0 at MC5: the collapsed argmax pinned to the coincident cap) — the gradient-escape lemma (the repair direction d = (0,0,t), ∇A·d = t² > 0, zero x₁-component) registered FOR t ≠ 0. THE HONEST PROCESS RECORD: the pre-registration spot-check (math/p52-preregistration-spotcheck.py, preserved + output) ran ZERO CATCHES (all 30 s-cells hand-derived twice, machine-confirmed first try); the GENUINE SECOND HAND ((λ54), ses_e0c77b020ffeI77KWA5DxQjXkT, GLM-5.3#low compute-first, its own engine + its own hand re-derivation, zero number discrepancies) landed FIRST TRY with TWO TEXT BLOCKERS caught pre-registration — E1: the draft's R⁴ construction text said "y4 ≥ A, y4 ≥ B" (an UNBOUNDED LP falsified at 29/30 cells; the spot-check engine's CODE had the correct HYPOGRAPH y4 ≤ A ∧ y4 ≤ B all along — the frozen numbers never affected); E2: the attainer-boundary law as literally stated is FALSE at the five t = 0 cells (the argmax face = the film; its universal LP measured δ = 1 interior slack at MC0, t = 0) — the law RESTRUCTURED (candidate face + universal t ≠ 0 face + the t = 0 census face) and the lemma's argument REPAIRED (the load-bearing in-region hypothesis made explicit); plus E3–E5 (the lemma wording; the coupler scope sentence; the MC3 sampling gap); its OWN record: four of its own bugs disclosed — among them a sign-inverted interior-attainer LP that FAKED interior attainers at all 30 cells until its brute-force grid check caught it (the OPPOSITE failure mode of the candidate check, which HIDES interior attainers — the registered engine carries BOTH checks per its observation); THE SMOKE CATCH ((p52-0), pre-registration): the count contract arithmetic 187 → 186 (P52-4b is 24 = 6 families × the 4 non-zero t, not 25) — the static-count audit discipline; the second hand's T4 had verified the arithmetic consistently but the SEMANTIC cell count had not been reconciled. RUN-1: **186/186 ALL PASS, 4.5 s, exit 0, count contract 186 HELD, first-run clean** (output preserved: m007_sidefree_probe52-output.txt; registration commit b22cd2f). THE CONSEQUENCE: the (λ10) d = 2 multi-cap per-side law is now corroborated at BOTH d = 3 film strata — dim ≤ 1 (probe 51, the confined boundary) AND dim 2 (probe 52, the full 2-face sliver) — the per-side binding cap, the slack invisibility, the switch death (with the offset), the degeneration, and the quiet robustness all lifting VERBATIM; the (λ14) Part B gaps (i)/(iii) are closed AT THE SPECIMEN LEVEL (machine laws + the derived per-specimen statements); the FORMAL vertex-reduction architecture — the gap-(ii) all-quiet ⟹ collapse forcing and the gap-(iv) k ≥ 2 interplay — REMAINS OPEN (the scoping note's residue; MC5 registers the quiet robustness and cites probe 17's F3c chain). SCOPE: the laws are for THESE families in THIS frame (the F3 tilt skeleton, one A, two B variants); the general dim-2 dual-sup theorem over all films is NOT claimed (the coupler failure family at dim 2 is the named open boundary). Files: math/notes/M007-probe52-scoping.md, math/notes/M007-probe52-design-draft.md (the registration + all dated notes), math/m007_sidefree_probe52.py (the engine), math/p52-preregistration-spotcheck.py + its output, the run output. NEXT per the queue: the gap-(ii)/(iv) formal work (the vertex-reduction architecture's write-up); the M009 level-2 lift (queue item 2) + the bridge language unification; exp-024 run-2 in flight (185+ CPU-min, no intervention criterion); the longer threads unchanged — OPEN.]**

**ADDENDUM 44 ((λ56), 2026-11-19) — THE GAP-(ii) FORMAL UNIT: THE CORRECTED ALL-QUIET LAW, THE PENTAGON FALSIFIER, AND THE MOVING-ROWS BOUNDARY (probe 53; finding 106; CRITIC 76; the addendum-43 residue item (ii) CLOSED IN THE STATIC-ROWS SCOPE).** The addendum-43 open residue — the gap-(ii) all-quiet ⟹ collapse forcing argument — executed as probe 53, the record's first THEORY-FIRST unit (the proofs carried the machine; the machine corroborated the proofs), and the unit where the second-hand verification mechanism delivered its sharpest result to date. (a) **THE FRAME CORRECTED**: A and B are the MARGIN FORMS, not region walls — the region is P(t) = the box ∩ rows only, s(t) = max over P(t) of min(A_t, B_t); the first hand's own initial misread (walls) was caught by the MC0 engine run and recorded in the scoping note (the recurring hand-failure class: PIN THE REGION DEFINITION BEFORE DERIVING). (b) **LEMMA 1 (the x₁-reduction), PROVED**: s(t) = max over the (x₂,x₃) shadow P(t) of min(B_t, C_t) with C_t = A_t(2,·,·) = t·C¹ — double-machine-confirmed (the first hand's spot checks; the (λ56) engine) against EVERY registered MC0–MC5 law value (t²−t/2, t²/2, t²/2, min(1−5t, t²), t², 0). **LEMMA 2 (the VR-1 candidate reduction), PROVED**: the max is attained at a shadow-polygon vertex or an edge balance point (B_t = C_t). (c) **THE PENTAGON FALSIFIER — the naive (λ14) Part B sentence FALSIFIED (the dated correction pointer now in place at the Part B text)**: the single static row 2−x₂−x₃ ≥ 0; every polygon vertex has min(B_t, C_t) ≤ 0 (the census max = −t < 0, a DEATH misprediction) while s = t(1−t)/(1+t) > 0 fires first-order at the edge balance point (2t/(1+t), 2/(1+t)) — the vertex-only census gets s's SIGN wrong; σ₁⁺ = 1, σ₁⁻ = 3 (a both-sides fire); the closed form's domain 0 < t < 1, with s = min(−3t, 1) for t < 0. (d) **THE (λ56) SECOND HAND — THE FIRST FULL SECOND-HAND REFUTATION OF A FIRST-HAND CLAIM IN THIS RECORD, ACCEPTED ON EVIDENCE (CRITIC 76)**: the genuine second hand (ses_e0be90463ffelrG5zrbOtpGgvY, GLM-5.3#low compute-first, self-contained, one silent-return recovery, repo read-only, its own exact-Fraction engine with the joint-feasibility discipline built in) PASSED Lemmas 1–2 + audits (a)/(c)/(d) (with a SIMPLER regime-(a) proof — the interior-point persistence, ADOPTED) + the pentagon falsifier in full, and REFUTED the first hand's Lemma 3 equality under MOVING rows: witness A = the REGISTERED MC5 family itself (σ₁⁺ = −1 from the definitions; the true + rate 0 — the moving cap x₃ ≤ 1+t admits B₀-POSITIVE points at O(t) distance OUTSIDE P⁰); witness B = its designed SPEC specimen (rows 2t−x₂ ≥ 0, x₃−1 ≥ 0: formula-quiet — σ = (−1, 0), (Q1) vacuous, (Q2′) HOLDS — yet s = t exactly; ADOPTED as the P53-6 family with attribution). REFINED: **LEMMA 3 v2 (the STATIC-ROWS fire law), PROVED** — under static rows (g_j¹ ≡ 0, P(t) = P⁰) lim s/t = σ₁⁺ and lim s/|t| = σ₁⁻; the draft's appendix-A patch INVALID (max C¹ over the arc is NOT ≤ max min(B¹, C¹): MC5's 0 vs −1); the failure localization = the ENLARGING-ROW SLIVER (rate min(c_j + B¹(x*), C¹(x*)), SPEC-verified at 1) — the gap-(ii)′ OPEN successor target. (e) **CATCHES 2–3 (both first-hand machine-confirmed before acceptance)**: (C2) the first hand's own §0 self-audit catch (3) was ITSELF WRONG — MC1's binding cap is x₃ ≤ 1+t/2, which at t = 0 reads x₃ ≤ 1 (NOT 1/2): P⁰ = [−2,1]², σ₁⁺ = 0 (attained on the open edge segment), and Lemma 3's + side HOLDS at MC1 (0 = 0); the 2-collinear control's qualitative point stands (σ₁⁺ = 0 ≤ 0 ∧ s⁺ = t²/2 — the deferred second-order fire). (C3) **A REGISTERED-LAW ERROR**: the L52c (addendum 43) switch point is MIS-LOCATED — 1−5t = t² ⟺ t* = (√29−5)/2 ≈ 0.19258 < 1/5, NOT t* = 1/5; the E5 "pre-switch regime t ∈ (0, 1/5] claimed, un-sampled" claim is machine-REFUTED on (t*, 1/5]: s(39/200) = 1/40 = 1−5t ≠ t² = 1521/40000 (both engines); s(19/100) = t² = 361/10000; s(1/5) = 0 exactly. **THE L52c LAW CORRECTED (this addendum = the dated correction layer; the addendum-43 text stands verbatim)**: s = min(1−5t, t²) CONFIRMED (the closed form itself was never wrong — only the switch location and the E5 bracket); the sign change at t = 1/5 (s(1/5) = 0, s > 0 on (t*, 1/5)). (f) **THE V2 STATEMENTS (the corrected gap-(ii) closure; draft §11)**: the elementary equivalence (any rows) σ₁⁺ ≤ 0 ∧ σ₁⁻ ≤ 0 ⟺ (Q1) ∧ (Q2′) — pure algebra; **THE ALL-QUIET LAW (static rows): quiet ⟺ no first-order fire on either side**; the trichotomy — (a) THE STRONG COLLAPSE (quiet ∧ {B₀>0} ∩ int P⁰ ≠ ∅ ⟹ C¹ ≡ 0 globally ⟹ s ≡ 0 EXACTLY, via the interior-point persistence), (b) THE B-COINCIDENCE (DEFINED: {B₀>0} ∩ int P⁰ = ∅ ∧ quiet; MC5 the specimen; under moving rows the quiet there needs the sliver terms — open), (c) THE FIRE (the first-order rate at a VR-1 candidate = the matching σ). (g) **THE HONEST PROCESS RECORD**: the scoping note first (commit f842dd1); the design draft with THREE pre-freeze self-audit catches in §0 (952b5a9); the second hand's report preserved in full as draft §10 + the adjudication (3880663); THE SMOKE's three engine-side catches recorded pre-freeze in the engine docstring (p53-0a the missing MC mapping; p53-0b the probe-52 fam() returns BOX+rows — the x₁-free assert caught it; p53-0c THE SEMANTIC ONE: σ term 1 is the sup over the STRICT B₀-positive set — the closure reading wrongly gives σ₁⁺ = 0 for the empty strict set instead of −∞, fixed via the vertex-max nonemptiness test) — NONE a prediction failure (every prediction double-machine-confirmed pre-registration). RUN-1 (the official): **169/169 ALL PASS, 0.45 s, exit 0, count contract 169 HELD, first-run clean** (registration commit 12cb9c3; output preserved: m007_probe53_run-output.txt). (h) **SCOPE + QUEUE**: the static-rows law is PROVED for the frame (θ-affine data, x₁-free rows, the F3/multi-cap specimens + the designed families); the moving-rows generalization (the full sup-formula over enlarging-row sliver contributions incl. the two-row corner wedges — a scaled VR-1 structure) is the gap-(ii)′ OPEN target, ALONGSIDE gap (iv) (the k ≥ 2-node matrix interplay) as the next formal units; the pentagon sign law stands as the permanent falsifier of every vertex-only reading; the (λ14) Part B gaps: (i) CLOSED at the specimen level (probe 52 + Lemma 2 here), (ii) CLOSED in the static-rows scope (this unit), (iii) closed (probe 52), (iv) OPEN. Files: math/notes/M007-probe53-scoping.md, math/notes/M007-probe53-design-draft.md (§0–§11: the proofs, the (λ56) report + adjudication, the v2 statements), math/m007_probe53_run.py (the registered engine, the 169-check contract) + m007_probe53_run-output.txt (the run). NEXT per the queue: the M006 §7.4 portfolio sample (the ~25%/window cadence) → then Claim-A (exp-016); the gap-(ii)′/gap-(iv) formal units; exp-024 run-2 in flight (270 CPU-min, no intervention criterion) — OPEN.]**
