# M005 — The QDADD phase diagram: the deep class as a constructible
# parameter observable (two families complete; plus the size law)

Status: Theorem 1 PROVED (hand case analysis, exp-012 README
derivation; mechanically confirmed 187/187 across every cell, wall,
axis, and the origin). Proposition 2 PROVED (transport argument) —
and REFRESHED as Prop 2′ (signed matchings) after exp-013 exposed
the unit-matching gap (§6). Theorem 1′ PROVED (§6, the ν-family).
Remark 3 is a principle with two complete instances, not a general
theorem. §7 added after exp-014 (same day): Theorem 2 (the size
law, PROVED) + the exact f-region gluing construction + the
decoupling corollary. §6.5 added after exp-015 (2026-11-18): the
admissible-sign census CLOSED for the censused universe — Theorem
ε-A (family ε₁-rigidity: census-certified over the universe; hand
mechanism for the T1-survivors + the T2 slot-table kill; the full
general-parameter case analysis OPEN — erratum E-1), Theorem ε-B
(the forced-coset law, PROVED with the repaired F₀ definition —
erratum E-2; census-confirmed), Theorem 1″ (the
15-stratum FULL-certificate refinement, census-confirmed), Prop 2″-FD
(the FD-restricted certificate: sound, complete within the universe)
+ the certificate-vs-criterion corollary + the raw-state wall remark
+ the ε₁-conjecture with mechanisms.

## 1. Setup

The family N(w, δ) = [2,2,3,1] (exp-009's, extended to ALL
(w, δ) ∈ ℝ²):

  L1: u₁ = w·x₁ + δ, u₂ = x₂
  L2 rows: (1,−1), (1,−1), (0, 1)  (rows 1–2 duplicate)
  out: W = (1,−1, 1), C = 0

**Lemma 0.** f_{N(w,δ)} ≡ σ(x₂) for every (w, δ) (the output cancels
the duplicate pair; v₃ = σ(x₂); σ∘σ = σ on ℝ≥0). The family is a
2-parameter probe of a single fiber, lying entirely outside the
BBM-P/GM identifiable strata.

Masked forms at level-1 pattern s = (s₁, s₂) (level-2 row i's
on-the-region affine form):

  m₁ = m₂ = (s₁w, −s₂)·x + s₁δ      m₃ = (0, s₂)·x

**Key asymmetry.** At s₁ = 0 the masked forms forget (w, δ)
entirely; at s₁ = 1 they carry both: the level-2 layer probes u₁
only when u₁ fires.

## 2. Theorem 1 (the phase diagram) — PROVED

Write "FD" for full-dimensional (the QDADD quotient: 2-dim regions),
grading = FD paths per FD pattern in the order (1,1),(1,0),(0,1),(0,0).

**Theorem 1.** The QDADD class of N(w, δ) is exactly:

| Class | Region | States | FD paths | Grading |
|---|---|---|---|---|
| C_I | \|δ\| < 2\|w\| (w ≠ 0) | 4 | 13 | 2,2,1,8 |
| C_IIa | δ > 2\|w\| ∧ δ < 2+2\|w\|; ∪ {δ = 2\|w\|}; ∪ {w = 0, 0 < δ < 2} | 2 | 4 | 2,2 |
| C_IIb | δ ≥ 2+2\|w\| (> 2\|w\|); ∪ {w = 0, δ ≥ 2} | 2 | 3 | 1,2 |
| C_III | δ ≤ −2\|w\|; ∪ {w = 0, δ < 0} | 2 | 9 | 1,8 |
| C_0 | (w, δ) = (0, 0) | 4 | 18 | 1,8,1,8 |

Moreover: (i) any two members of one class CORRESPOND index-wise
(equal FD path sets, dims, and terminal maps); (ii) distinct classes
have distinct (states, FD paths, grading) signatures; (iii) on FD
paths the terminal map is always t₃·(0, s₂)·x (x₂-map at s₂ = 1,
0-map at s₂ = 0), independent of (w, δ) — class differences live
purely in feasibility grades.

*Proof (case analysis; mechanically verified in exp-012 at 187
points covering every region type).* Level-1: s₂ is always both-sides
FD; s₁ = 1 is FD iff δ > −2|w|, s₁ = 0 iff δ < 2|w|; w = 0 forces
s₁ unless δ = 0, where BOTH sides cover B (the origin's
double-cover). Level-2 per FD pattern: at (1,1), m₃ = x₂ forces t₃,
and the dupe rows force t₁ = t₂ on FD paths; the t₁ = 0 side of the
line L = {x₂ = wx₁ + δ} is FD iff max over the parent polygon of
φ = x₂ − wx₁ − δ is positive — at the internal vertex (−δ/w, 2),
φ = 2 > 0 (cut always), and in the external/w = 0 regime the corner
value is 2 + 2|w| − δ (cut iff δ < 2 + 2|w|; on the axis this is the
surviving-bias cut {x₂ = δ} with m₁ = δ − x₂); at the origin L is the
parent boundary and the below-L side is empty (1 FD path). At (1,0),
m₁ = u₁ ≥ 0 on the parent forces t₁ (the t₁ = 0 side is the 1-dim
level-1 boundary or empty), m₃ ≡ 0 frees t₃: 2 FD paths — except at
the origin, where m₁ ≡ 0 makes all 8 combos FD. At (0,1): m₁ = −x₂
forces t₁ = 0, m₃ = x₂ forces t₃ = 1: 1 FD path. At (0,0): all
masked forms vanish: 8 FD paths. Terminal maps: T = (t₁−t₂)·[m₁] +
t₃·[m₃], and on FD paths either t₁ = t₂ or m₁ ≡ 0, so T = t₃(0,s₂)·x
— (w,δ)-free given the path index. Assembling the per-regime
pattern counts gives exactly the table. ∎

**Corollary 1.1.** The fiber of σ(x₂) probed by this family realizes
exactly 5 QDADD classes; the class boundaries are the algebraic
curves |δ| = 2|w| and δ = 2 + 2|w| (the corner-touch wall lies
INSIDE C_IIb; the wall δ = 2|w| lies INSIDE C_IIa); the silent side
(δ < −2|w|) has no corner wall at all. exp-009's specimens: the
δ = 0 members are C_I; N(1,5), N(−1,5), N(3/2,5) are C_IIb; N(2,5)
is C_IIa; its "≥ 3 classes in one fiber" upgrades to exactly 5.

**Corollary 1.2 (no function-level class determinant at depth).**
One function (σ(x₂)) and one fingerprint (T-FP uniform over the
plane, exp-012 P-5) coexist with 5 distinct QDADD classes. Within
this fiber, NO function-level data determines the QDADD class; the
class is parameter-level constructible data (Theorem 1's map). The
shallow/deep asymmetry sharpens: at shallow depth the function
DETERMINES a canonical parameter form (M004); at depth it determines
only the fingerprint — the residual freedom is exactly visualized by
the phase diagram's walls.

## 3. Proposition 2 (grade-profile correspondence, depth 2) — PROVED

For depth-2 nets N, N′ with width matchings (π₁, π₂): if for all
level-1 patterns s and level-2 patterns t,
  (i) dim R_N(s) = dim R_N′(π₁s),
  (ii) dim R_N(s,t) = dim R_N′(π₁s, π₂t),
  (iii) T_N(s,t) = T_N′(π₁s, π₂t) on all FD paths,
then QDADD(N) ≅ QDADD(N′), the isomorphism induced by the path
bijection (s,t) ↦ (π₁s, π₂t). *Proof.* The QDADD's data — FD states
per level, the transition/edge structure, and terminal labels — is
exactly the feasibility-graded path structure with terminal labels;
(i)–(iii) transport it. ∎

The proposition is near-definitional by design: its value is
LOCALIZATION. Correspondence questions reduce to JOINT (masked-form)
feasibility grades — not unit-level regimes (exp-009's refutation),
not geometry (exp-012: the axis point N(0,1) corresponds index-wise
to the corner-clipping N(2,5)). Within the family, Theorem 1 makes
the condition fully explicit: same cell of the wall arrangement.

## 4. Remark 3 (constructibility principle — a principle, one instance)

Each feasibility grade dim R(s,t) is a quantifier-free-definable
function of the net parameters (vertex/LP conditions: strict and
non-strict polynomial inequalities in the entries). Hence, for any
fixed architecture: the QDADD class is a CONSTRUCTIBLE, locally
constant function of the parameters, whose walls lie in the
(semialgebraic) degeneracy locus where some grade drops from
full-dim. Theorem 1 is the first complete computation of such a
diagram. We state this as a guiding principle with one instance —
not as a proved theorem for all architectures (the general wall
structure, finiteness of wall types per architecture, and the
permutation-matching generality of Prop 2 remain open).

## 5. Position in the programme

- Closes the quantitative half of the exp-009 frontier
  (M003 Remark 4.10): the joint-level condition, at family scale,
  IS the grade-profile equality, with explicitly computed walls
  (refined by exp-013/§6: grade equality under SIGNED matchings —
  unit matchings alone miss the C_III ↔ C_III′ correspondences).
- The remaining deep question transforms: not "which condition
  separates correspondence" (answered: grades) but "which
  function-independent invariants label the cells" — i.e., canonicity
  at depth means choosing a constructible section of the class map,
  not a function-level canonical form.
- E2/E3 untouched by this note. d > 2 mechanical verification of
  M004 still queued.

Artifacts: `experiments/exp-012-qdadd-phase-diagram/` (README
pre-registration incl. the pre-run w=0 erratum, run, analysis,
results with the full 187-point table).

## 6. The second instance: the ν-family (exp-013) and Prop 2′
## (signed matchings — the unit-matching gap)

The ν-family N(w, δ; ν) = [2,2,3,1] (level-2 dupe rows
(1,−ν), (1,−ν), (0,1); out (1,−1,1); f ≡ σ(x₂) for ALL ν — the
w-family is its ν = 1 slice) stresses the principle with NEW wall
types and exposed a gap in Prop 2.

**Theorem 1′ (the ν-family phase diagram) — PROVED (exp-013 case
analysis; confirmed 408/408 at exact FD-path-index granularity).**
At fixed w ≠ 0, over the (δ, ν) plane, EIGHT index-wise classes:

| Class | Region | States | FD paths | Grading |
|---|---|---|---|---|
| C_I | internal, ν > 0 | 4 | 13 | 2,2,1,8 |
| C_I⁰ | internal, ν = 0 | 4 | 15 | 1,2,4,8 |
| C_I⁻ | internal, ν < 0 | 4 | 12 | 1,2,1,8 |
| C_IIa | δ > 2\|w\| ∧ ν > (δ−2\|w\|)/2; ∪ δ = 2\|w\| ∧ ν > 0 | 2 | 4 | 2,2 |
| C_IIb | δ > 2\|w\| ∧ ν ≤ (δ−2\|w\|)/2 (all ν ≤ 0); ∪ δ = 2\|w\| ∧ ν ≤ 0 | 2 | 3 | 1,2 |
| C_III | δ ≤ −2\|w\|, ν > 0 | 2 | 9 | 1,8 |
| C_III⁰ | δ ≤ −2\|w\|, ν = 0 | 2 | 12 | 4,8 |
| C_III′ | δ ≤ −2\|w\|, ν < 0 | 2 | 9 | 1,8 |

New wall types: (a) the **reader-sign wall ν = 0** — m₁ =
s₁w·x₁ − νs₂·x₂ + s₁δ vanishes at every s₁ = 0 pattern, the
dupe-kink-line argument fails, and the t₁ ≠ t₂ paths become
full-dim (the **zero-form bloom**: C_I⁰ and C_III⁰ GAIN paths on
the wall — the first instances where the QDADD is larger than its
neighbors); the wall splits the internal cone and the silent side
but not the δ > 2|w| regime (wall-type asymmetry: the reader's sign
matters only where s₁ = 0 patterns exist or the (1,1) parent is
cut); (b) the **tilted corner wall δ = 2ν + 2|w|** (ν > 0) —
exp-009's |w| > 3/2 law is its ν = 1 slice. Terminals remain
class-uniform (the same t₁ = t₂-or-m₁≡0 mechanism).

**Prop 2′ (grade-profile correspondence under SIGNED matchings) —
the correction of Prop 2.** C_III and C_III′ share the signature
(2, 9, (1,8)) and their QDADDs are isomorphic via: identity on
states, **bit-complement of the dupe rows at (0,1)** ((0,0,1) ↦
(1,1,1); the (0,0) 8-set is complement-invariant), terminals
equal — mechanically verified (exp-013 P-4: 10/10 pairs, exact).
But NO unit matching induces it: π₁ must fix (0,1) (its swap
image is absent), and no coordinate permutation maps (0,0,1) ↦
(1,1,1) (Hamming weight 1 ≠ 3); exhaustively confirmed: 0/24
unit-matching transports per pair. **Correction:** the matchings
in the correspondence condition must carry per-unit SIGN data:
Φ(s,t) = (π₁(ε₁ ⊕ s), π₂(ε₂ ⊕ t)) with ε ∈ {±1}^units (complement
the negated units' bits, then permute). Prop 2′: if such signed
data exists with dim R_N(s,t) = dim R_N′(Φ(s,t)) for all (s,t) and
terminals agree on FD paths, the QDADDs are isomorphic via Φ
(same transport proof as Prop 2). Note the ν-case is strictly more
general than a global form-negation (N1-type) move: m₁ and m₁′
negate only ON THE FEASIBLE PATTERNS (the s₁-terms of m₁ do not
flip); the sign data lives in the correspondence, not in a
parameter-level move. Prop 2 is the ε ≡ +1 special case.

**Remark 3 (updated after exp-015).** Two complete instances (w-family,
ν-family), three wall types (edge |δ| = 2|w|; corner δ =
2ν+2|w|; sign ν = 0 with the bloom). The ν-family also exhibits
the first correspondence NOT induced by parameter-level moves of
any recorded kind — the matching-level sign data is genuinely
new structure. The admissible-sign characterization (which ε
admit grade-matching transports in general) is CLOSED FOR THE
CENSUSED UNIVERSE by exp-015 (§6.5): the complete two-level
census over all 24 table-classes, with the family ε₁-rigidity
theorem proved and confirmed, the forced-coset law for ε₂, and
the FD-certificate completing QDADD-isomorphism. General
necessity of the ε₁-invisibility characterization beyond the
universe remains open (Conjecture ε₁).

Artifacts: `experiments/exp-013-nu-family-phase-diagram/` (README
pre-registration incl. the designed gap-probe §4, run, analysis,
results).

## 6.5 exp-015: the admissible-sign census — the ε characterization
## CLOSED for the censused universe

Two certificate levels are censused for every pair: **FULL** = Prop 2′
literal (T1 on all level-1 patterns, T2 on all joints with
absent = infeasible, T3 terminals on FD paths) and **FD** = the
restriction to FD parents/joints (T1 FD-parent-set bijection, T2 FD
image-set equality, T3 unchanged). Universe: the exp-013 GRID (408) +
AXIS (15: N(0,δ;ν)) + MICRO (6 designed ε₁-boundary nets) = 429
nets. The census runs over the 24 **table-classes** (exact equality of
the (dims1, all-joint-dims, FD-terminal) tables): the transport
conditions read only that table, and member key-uniformity per class
was verified (429/429) — so the class-level census IS the point-level
census.

**Theorem 1″ (the strata: FULL-certificate classes) — census-confirmed
(429/429).** At w ≠ 0 the FULL tables refine the 8 Thm-1′ classes
into **15 strata**: C_I 100, C_I⁰ 25, C_I⁻ 75, C_IIa-int 16,
C_IIa-edge 12, C_IIb-int 56, C_IIb-edge 9, **C_IIb-edge0 3**,
C_IIb-tilted 8, C_III-int 40, C_III-edge 12, C_III⁰-int 10,
C_III⁰-edge 3, C_III′-int 30, C_III′-edge 9 (sum 408). The
C_IIb-edge0 stratum (ν = 0 at δ = 2|w|) was MISSED by the hand
registration and caught by the run's key-uniformity check (honest
erratum, exp-015 correction 7): its wall parents carry no-cut dupe
forms — the νs₂u₂-term vanishes, the reader-sign-wall zero-form
mechanism appearing INSIDE a δ-wall. AXIS: the δ<0 slice folds into
the C_III-interior strata and δ>0 into C_IIa-int/C_IIb-int
(box-positive u₁ is grade-inert — masked-form forgetting); own
classes: the three origins and the tilted-axis member (corner EDGE
dim 1 vs the GRID tilted corner POINT dim 0).

**Theorem ε-A (family ε₁-rigidity, w ≠ 0) — CENSUS-CERTIFIED over the
universe (0 ε₁ ≠ 0 hits over ALL GRID pairs, both levels, complete
(ε₁,ε₂,π₁,π₂) enumeration); hand mechanism for the T1-survivor
classification + T2 kill derived; the full case analysis for the
general (w,δ,ν) ∈ ℝ³ family is OPEN (erratum E-1 below).** No
transport with ε₁ ≠ 0 exists between any two censused ν-family
members. The T1-survivor classification (mechanically probed,
`probe_audit_self.py`): an ε₁-flip passes T1 exactly when it maps
A's live-parent profile onto B's — three survivor classes:
(i) internal-cone pairs (all four parents live; every ε₁ passes T1),
(ii) mirror pairs L0 × L1 (C_III-type live at s₁=0, C_II-type at
s₁=1: ε₁ ∈ {(1,0),(1,1)} passes T1, mapping live side to live side —
e.g. N(1,−3,1) → N(−1,3,1) passes T1 at BOTH levels), and
(iii) same-side s₂-flips (L0×L0, L1×L1, ALL4×ALL4 with ε₁ ∈
{(0,1),(1,1)}: e.g. the complement pair C_III-int × C_III′-int
passes T1 at ε₁=(0,1)). Every survivor dies at T2 (census: 0
admissible (ε₂,π₂) for every ε₁ ≠ 0 survivor). T2-kill mechanism:
the joint-dim SLOT TABLES of the mapped blocks cannot match — the
u₁-carrying blocks (s₁=1 side: masked rows m = u₁ − νs₂u₂, with u₁ a
nonconstant form of slope w ≠ 0: its zero-line or forced-sign
structure produces dim-1/None slots at the t₁/t₂ positions in a
pattern that no u₁-free block (s₁=0 side: rows m = −νs₂u₂ or 0)
reproduces under any cube isometry (π₂,ε₂); concrete instances:
C_I-pairs: A's (1,0)-block has dim-1 slots at t₁=0∨t₂=0 vs B's
(0,0)-block all-dim-2; mirror pairs: A's (0,0)-block (8×dim-2
zero-forms) vs B's (1,0)-block (2 nonempty + 6 None/1 slots). ∎
(so stated for the censused universe; the general-parameter case
analysis is open — E-1.) The ε₁-freedom requires the flipped unit
to be QDADD-invisible, which the family at w ≠ 0 forbids for both
units.

**ERRATUM E-1 (self-caught during critic-audit preparation,
2026-11-18).** The first version of this proof claimed "T1 kills
all stratum combinations except the internal cone", which is FALSE:
mirror pairs and same-side s₂-flips pass T1 (probe_audit_self.py).
The theorem's census certification was never in doubt; the written
mechanism was incomplete. Corrected above (survivor classification
+ slot-table mismatch). The "row-grade multiset" language of the
first version is also corrected: T2 demands slot-wise table
equality, not multiset equality (the multisets can coincide while
the slot patterns differ, and vice versa).

**Theorem ε-B (the forced-coset law) — PROVED with the REPAIRED F₀
definition (erratum E-2 below); census-confirmed (368/368 nonempty
(pair, level, ε₁, π₁, π₂) combos, all cosets).** Fix (N,N′,ε₁,π₁,π₂)
and define **F₀ := the flips f (conjugated by π₂) whose flipped
target rows are BOTH (a) dim-symmetric on the relevant parents —
every flipped row's masked form vanishes identically ON each
relevant parent region, so both σ-sides of its bit are the full
parent (FD level: FD-relevant parents; FULL level: all feasible
parents) — AND (b) terminal-invariant — on FD-relevant parents the
masked form is the zero FORM (killing its output coefficient) or
the row's output weight is 0.** Then the admissible ε₂-set is ∅ or
a single coset ε₂* ⊕ F₀, and F₀ is a subgroup. Proof: F₀ is
⊕-closed (vanishing and zero-form/dead compose). ε₂ ∈ S, f ∈ F₀ ⟹
ε₂⊕f ∈ S: T1 untouched; T2 — the f-flip stabilizes N′'s joint-dim
table on the relevant parents by (a), so the FD image set (or the
full slot table) is unchanged; T3 — the FD terminals are unchanged
by (b). ε₂, ε₂′ ∈ S ⟹ ε₂⊕ε₂′ ∈ F₀: both witnesses biject the same
source joints onto the same target table, so their difference
g = ε₂⊕ε₂′ stabilizes the target joint-dim table (a) and fixes the
target FD terminal keys (b); the structural form of (a)+(b) then
follows by reading the row-wise conditions: a bit whose flip
changes no joint dim on a parent forces the row's masked form to
vanish on that parent (a live form cuts or forces — either way
some σ-side shrinks or empties); a bit whose flip changes no FD
terminal key with a live nonzero-weight row forces the masked form
to be the zero form on FD-relevant parents. ∎ Observed |F₀| ∈
{1, 4} (the 4s: the dupe rows' masked forms are the zero form at
the FD parents — mechanically confirmed for every observed coset,
probe_audit_self.py); observed admissible counts factor as
(#viable (ε₁,π₁)) × (#viable π₂) × |F₀|.

**ERRATUM E-2 (self-caught during critic-audit preparation,
2026-11-18).** The first version's FD-level F₀ read "masked form ≡
0 as a form on all FD-relevant target parents, or output weight 0"
— the disjunct is UNSOUND as stated: an output-dead row with a
live masked form has BIT-DEPENDENT joint dims (the σ-side asymmetry
at the parent boundary), so flipping it breaks the T2-fd image-set
preservation; "output weight 0" can only contribute together with
the dim-symmetry condition. No observed coset relied on the broken
disjunct (all observed |F₀|=4 cosets are form-vanishing cases), so
the census data is unaffected. Open testable prediction from the
repaired definition (QUESTION, not in the censused universe): an
output-dead row whose masked form cuts the INTERIOR of every
relevant parent (both σ-sides full-dim) would ALSO lie in F₀ —
a fourth invisibility mechanism absent from both cohorts; a future
probe family should instantiate it.

**The census (exact, both levels).** Same-table-class pairs:
2 (C_I-family, C_IIa, C_IIb incl. tilted, tilted-axis, edge0),
6 (C_III, C_III′), 8 (C_III⁰), 12 (origin ν ≠ 0), 16 (origin ν=0),
4 (UC, R), 2 (ID), 1 (IL, X); and adm_full = adm_fd as SETS for
every same-class pair (no full-level automorphism drops: at wall
parents the live masked forms are mutual negatives ON the parent, so
the unique full-dim joint IS the constrained pattern — no extra
pinning). Complement pairs (both levels): C_III-int↔C_III′-int 6,
C_III-edge↔C_III′-edge 6, origin+↔origin− 12 — ε₂ always FORCED
(ε₂ = the dupe-bit complement), all viable π₂ free (one forced ε₂
per π₂). FD level additionally: ALL same-FD-class pairs (the strata
merge — the separation below) and ALL C_III × C_III′ pairs: 6.
Everything else: ∅.

**Prop 2″-FD and the certificate-vs-criterion corollary —
census-confirmed.** The FD-restricted certificate is SOUND for
QDADD-isomorphism (the transport proof moves only FD data) and
COMPLETE within the censused universe: adm_fd ≠ ∅ ⟺ QDADD-iso
(same FD-class, or the complement pairs). The FULL certificate is
strictly stronger: **28 ordered mixed pairs** (wall/interior
same-FD-class strata; e.g. C_III-int × C_III-edge: fd 6, full 0)
have isomorphic QDADDs but NO full-certificate — Prop 2′'s literal
all-(s,t) hypothesis is SUFFICIENT, NOT NECESSARY. The two levels
certify two different objects: the FD level grades the QDADD
quotient; the FULL level grades the feasibility-graded DADD.

**Remark (raw-state walls; one k2 per pattern).** Raw DADD
k2-states are ONE PER FEASIBLE LEVEL-1 PATTERN
(levels[0]["trans"]: (key1,s1) ↦ k2), shared iff the masked-form
σ-states coincide as FORMS. Wall members' extra raw states (96
mechanical checks: 2 per member across the five edge strata) are
reached ONLY from degenerate (non-FD) parents — the QDADD
quotient's first wall-visible work at depth. Unread/constant
double-covers COLLAPSE pattern states (origins, U, C, R: raw 2
despite 4 feasible patterns).

**Conjecture ε₁ (QDADD-invisibility) — mechanisms PROVED, general
necessity OPEN.** For depth-2 nets, ε₁ with a 1 in position j is
admissible only if unit j's contribution is QDADD-invisible: every
level-2 row reading u_j has s_j-flip-invariant joint grades
(mechanisms: A₂-column-j = 0 unread; u_j ≡ 0 constant; both-sided
box-inert forced forms) AND flip-invariant FD terminal keys (row
output-dead or masked form ≡ 0 on FD parents). Designed micro
boundary: ADMITTED {U (unread), C (constant), ID (inert +
output-dead), R (unread u₂), origins (constant)} vs REFUSED {IL
(inert but terminal-visible), X (grade-visible though output-dead),
all w ≠ 0 family pairs, axis δ ≠ 0 (forced bit)}. The U/C
table-MERGE is the structural moral: the graded table sees the
INVISIBILITY, not the mechanism (unread-u₁ and constant-u₁ nets
have identical tables).

Honest scope: everything above is within the censused universe (two
families' grids + the designed cohorts); the general necessity of
Conjecture ε₁ and the behavior at depth > 2 / other architectures
remain open. Seven registration corrections (six probe/hand-caught
pre-run, one run-caught) are recorded verbatim in the experiment
README and analysis — the census is the ground truth for the
corrected map. Two POST-COMMIT proof-text errata (E-1: the Thm ε-A
written mechanism missed the T1-survivor classes; E-2: the Thm ε-B
F₀ "output weight 0" disjunct insufficient without dim-symmetry)
were self-caught 2026-11-18 during critic-audit preparation
(hand re-derivation + `probe_audit_self.py`) and are patched in
place above; the census data was never affected.

Artifacts: `experiments/exp-015-admissible-sign-census/` (README
pre-registration with corrections 1–7; probe_smoke.py,
probe_smoke2.py; run_exp015.py; results/results-run1.json [the
first execution, with the C_IIb-edge miss preserved];
results/results.json [ALL_PASS]; analysis.md; probe_audit_self.py
[the E-1/E-2 evidence]).

### §6.5 addendum (exp-016): the E-2 QUESTION answered — the
### FOURTH ε₂-invisibility mechanism EXISTS

The E-2 erratum's QUESTION (does an output-dead interior-cut row —
dim-symmetric ∧ terminal-invariant, non-bloom/non-dupe/non-forced
— form a fourth ε₂-invisibility mechanism?) is answered by
designed instances (exp-016; all six registered predictions PASS;
machinery verbatim from exp-015):

**Claim B (realization, MACHINERY-CERTIFIED).** With a
parent-uniform input unit the mechanism is realized PURELY: D4 =
[2,2,2,1], W1 = I, b1 = (3,1) (u1 = x1+3 always active on B, so
parents (0,·) are infeasible: dims1 has None slots), dead row
(1,−1) with bias −3 — masked forms x1 at (1,0) and x1−x2−1 at
(1,1): genuine interior cuts, dim-symmetric sides, non-vanishing,
not duplicate, not forced — and its t1-flip ε2 = (1,0) transports
D4 to itself at BOTH certificate levels with identity parent-maps
(self-count (2,2); no bloom co-occurs anywhere). The census
universe (b2 ≡ 0 ⟹ all always-active-parent rows strictly forced)
could not have contained such an instance — consistent with
Thm ε-B's data.

**Claim A (impossibility in the fully-cutting minimal class,
CONJECTURE-GRADE — hand argument, formal proof OPEN; CORRECTED
2026-11-18 by erratum E-3, self-caught same day by the B16
adversarial search).** [2,2,2,1], W1 = I, both u's cutting: (i) at
the all-inactive parent every row ≡ its bias c_j; if c_j ≠ 0 the
row is forced there, and NO parent can force the opposite sign
(every parent's closed region contains points where z_j = c_j —
the corner argument, airtight), so the flip is unmirrorable under
any parent-map; (ii) if c_j = 0, mixed-parent profiles are
forced-with-segment (dim-1 zero set on the parent boundary), and
the only T2-competing parent-swap ((1,0)↔(0,1)) dies at T3 unless
the output form is x1↔x2-symmetric at mixed parents — impossible
unless the live row reads nothing. D1/D1p/D2/D3 (the round-1
candidates, falsified by the pre-run smoke probe and kept as
negative instances) are the machinery-verified witnesses of
(i)/(ii). **E-3 (correction):** the originally registered
exemption list ("form-vanishing at every parent or duplicate") was
INCOMPLETE — the D1-PATTERN compound (row form-vanishing at some
parents, forced-with-segment at the others; T2-passage via the
mixed-parent swap) is a further T2 escape, T3-killed unless the
FD terminal is constant, in which case it yields genuine
transports (D5 — itself a fully-cutting-class instance). The
630-candidate exact search (classes C1–C5, all in-class): 615
no-flip, 15 hits all the D1-pattern compound, 0 PURE instances —
a row that is a genuine interior cutter at EVERY feasible parent
with a T2-admissible flip NEVER occurs in this class. So: the
PURE fourth mechanism is impossible in the fully-cutting minimal
class (Thm ε-B's mechanism list for non-constant terminals
remains complete there, CONDITIONAL on the corrected claim); the
COMPOUND fourth mechanism occurs at T2 and reaches transport
level only through terminal-constancy.

[2026-11-19 dated correction, erratum E-4 (full text + machine
evidence in the exp-016 README §5): the parenthetical above ("Thm
ε-B's mechanism list for non-constant terminals remains complete
there") and the terminal-constancy clause are FALSE as stated — a
THIRD escape exists in the fully-cutting minimal class, the
ANTI-SIGNED STRICTLY-FORCED PAIR (both rows strictly forced at
every parent, c₁c₂ < 0), machinery-verified to transport at BOTH
certificate levels with NON-CONSTANT f (round-2 spot-check 29/29;
round 1 preserved at 17/24 with three smoke catches). The pure-
mechanism impossibility STANDS (trivially at (0,0): every row's
masked form there is the constant c_j — forced or blooming, never
an interior cut); Thm ε-B's coset law is untouched (F₀ trivial
for the new escape — it is a genuine coset witness, not an inert
flip). The formal target is reframed to the COMPLETED escape
classification.]

[2026-11-19 dated correction, erratum E-5 (full text + machine
evidence in the exp-016 README §5; artifacts in
audits/scratch-critic/exp016-B16-corrected/): the (λ58) second hand
ADJUDICATED E-4 — ACCEPTED, with every catch first-hand re-verified.
Two corrections enter here. (1) The search-evidence sentence above
("615 no-flip, 15 hits all the D1-pattern compound") is an artifact
of the B16 search's own t12 argument-order bug (ε₂ and π₁
transposed at the call site, line 226 vs signature line 60; every
ε₂=(1,1) tuple was never evaluated; the 15 D1 hits were unaffected
only because ε₂ = π₁ = (1,0) there). Corrected run: 568 no-flip,
68 exempt-flips (anti-parallel duplicates — legitimate census
escapes the bug also missed), 47 refutations = 15 D1-pattern + 24
anti-signed (8 tuples × 3 outw, sitting INSIDE the original
630-grid at b1=(−3/2,1/2)) + 8 C1-compound-variant. The E-4
causal story ("C1–C5 never entered the small-|w| regime") is
superseded: the regime was reached via small parent spans; the miss
was the bug, not grid coverage. (2) "the census universe (b₂ ≡ 0
throughout)" (exp-016 README §1/E-3 passage; not in this file) is
factually wrong — exp-015 micro nets ID/IL have b₂=(5,0) —
immaterial to every conclusion drawn from it. Finding 107 is
AUDITED-ACCEPTED; the adjudicated escape list (census mechanisms +
D1-pattern compound + anti-signed strictly-forced pair) remains
CONJECTURE-GRADE for completeness.]

**Structural corollaries (machinery-certified).** (a) T3 is
load-bearing: D1 vs D1p (bias-shifted) share ALL T1/T2 data and
differ only in terminal keys; D1×D1p = 0 with kills ONLY at T3
(exactly 2 T2-survivors per level, both terminal-killed) — the
dim-table level alone would merge them. (b) Terminal constancy
unlocks parent-symmetry: D5 (dead row with D1's bloom+mirror+cut
profile; live row reading nothing, f ≡ 1 constant — DEGENERATE,
flagged) has ALL FOUR of its T2-passing maps survive T3 — the
mixed-swap and (1,1)-flips that D1's distinct terminals reject:
terminal keys are what pin parent orientation (table-level dual
of the U/C merge in §6.5). (c) Kill attribution stratifies
non-equivalence: T1 = activity-pattern mismatch (all 64 tuples
die at T1 for D4-pairs), T2 = table mismatch, T3 = terminal
mismatch, SHAPE = width mismatch — the certificate reports WHERE
equivalence breaks. (d) The coset law (Thm ε-B) extends to the
designed universe: self ε2-sets {00}, {000}, {00,10} — all
xor-subgroups.

Artifacts: `experiments/exp-016-fourth-mechanism-probe/` (README
with the honest correction log: round-1 falsification preserved in
probe-output-run1.txt; round-2 registration + ALL_PASS probe;
registered run ALL_PASS with cross-validation; analysis.md;
results/results.json).

## 7. The E2 addendum (exp-014): the size law, exact f-region
## counting at depth, and the Hanin–Rolnick positioning

The standing E2 direction asks what the exact per-net structure
sizes say against the region-maxima literature. Reference: Hanin–
Rolnick NeurIPS 2019 ([S-07], verified-verbatim): Thm 5 bounds the
AVERAGE activation-region density in a cube at initialization
(continuous biases required). Our toy scale cannot probe the
exponential regime (naive bound 2⁵ = 32), so no quantitative
tension test is possible; what closes exactly is the following.

**Setup.** Parent-local, architecture-general. At a full-dim
parent pattern s of any ReLU net (verified instance: level 2 of
[2,2,3,1]), let m₁..m_n be the level-2 masked affine forms (§1
conventions). Define: **z_s** = #rows with m_i ≡ 0; the distinct
nonzero forms; **k_lin** = #distinct forms with nonzero linear
part; **cells_s** = #full-dim sign-combo regions of the
distinct-form arrangement ∩ parent; **paths_s** = #full-dim (s,t)
paths (the QDADD contribution at s).

**Theorem 2 (the size law) — PROVED (exp-014 README proof;
mechanically confirmed at all 2814 parent instances: fiber 1780,
R7 528, R1 506).**

  paths_s = cells_s · 2^{z_s}.

For input dimension d, cells_s ≤ Σ_{j=0}^d C(k_lin,j); the
displayed experimental bound 1 + k_lin + C(k_lin,2) is for d=2
ONLY. Parents here are convex full-dimensional accumulated path
regions, not unions of regions that happen to reach one state.

*Proof.* Group rows by form identity. (i) A nonzero form f with
multiplicity ≥ 2: two rows of f with differing bits force the
region into {f = 0}, codimension ≥ 1 (f affine and not ≡ 0 on a
full-dim set), so never full-dim: on FD paths all rows of f carry
the cell's sign. (ii) A constant-nonzero form contributes exactly
its forced side. (iii) A zero-form row contributes no constraint
and nothing to the output map: its bit is free — 2 per zero row,
independently, all realizing the same geometric cell with the same
terminal. So each of the cells_s geometric cells realizes exactly
2^{z_s} paths. The bound is the plane line-arrangement bound
(constant forms add no cells). ∎ (Parent- and level-local: the
same factorization holds at every level of any architecture; the
QDADD size decomposes EXACTLY as geometric complexity ×
degenerate multiplicity. The bound is TIGHT: cells = 7 observed.)

**The gluing construction (exact f-region counts at depth; the
depth-analogue of M004's cell machinery).** Vertices: the
geometric cells (s, combo) over all full-dim parents — the same
objects Thm 2 counts. Edges: pairs with EQUAL terminal maps and
dim2d(region + region′) ∈ {1, 2} — dim 1 = a shared full-dim-1
boundary piece (f is one affine function across it); dim 2 =
the u_j ≡ 0 **double-cover** (a constant level-1 row makes the
two patterns s_j ∈ {0,1} cover the same region; equal maps on an
open overlap are forced by f's single-valuedness). **f_regions =
#components** — exactly (validated: 595/595 fiber nets with known
f = σ(x₂) give exactly 2, spanning every wall type incl. the C_0
double-cover; plus an independent exact affine-fit check on the
starkest random specimen).

**Definition and proof obligation (post-run audit).** Here a function
region is a connected component of the open local-affinity locus
in int(B), with its affine label; it need NOT be convex. This is
not a count of maximal convex linear regions. After collapsing
zero-form double-covers, the cells tile B with disjoint interiors.
An equal-label segment overlap of positive length supplies an
interior crossing where f is locally that affine map; unequal-label
facets cannot be crossed in the local-affinity locus. Conversely,
an open connected subset of the plane is polygonally connected;
a connecting path can be perturbed to avoid the finite vertex set
and cross cell edges away from endpoints. It therefore induces
a chain of equal-label adjacencies. This proves the component
criterion in both directions, including non-face-to-face tilings.
Checking ALL pairs also handles proportional level-1 rows: two
nonconstant parent boundaries can coincide, so two-bit-different
parents need not meet only at a point.

The net-48 25-point affine fit alone was NOT a certificate of
global affinity. Its independent certificate is algebraic: its
second layer's first row is the constant 2, and its output weights
are (1,0,0) with zero bias, hence f=σ(2)=2 on all inputs.

**Cor 2.1 (the function/computation decoupling, mechanical).**
Across the 595-net fiber: f_regions = 2 (constant — it is the
KNOWN function σ(x₂)) while FD paths span 3–18. This sharpens
Cor 1.2: the function determines only the fingerprint — and even
the function's OWN region count is constant while the
representation's computation size varies 6×. Random-scale
(exploratory): R1 contains nets with f constant on B (f_regions =
1) carrying 10 FD paths (16 naive); at fixed f_regions the path
counts spread widely (e.g. R7 f_regions = 4: paths 4..11).

**Observation (class-uniform factorization, mechanical).** For
all 9 fiber classes the per-parent (cells, z) decomposition is
class-determined (e.g. C_I is always (0,0): 1·2³; (0,1): 1·2⁰;
(1,0): 1·2¹; (1,1): 2·2⁰), and the class gradings of Thm 1/1′
factor through Thm 2 — the ν = 0 bloom is exactly z_s = 2 at
(0,1). C_III′ shares C_III's factorization but not its index
content: counts do not determine index-wise classes (cf. the
Prop 2′ signed-matching gap). Within-family statement; general-
architecture extension open.

**Position vs Hanin–Rolnick (scope, honest).** S-07 Thm 5 is
average-case under continuous biases; the exact per-net statements
here are orthogonal refinements: (i) exact counts with a sharp
factorization (Thm 2); (ii) exact local constancy with algebraic
walls (Thm 1/1′) — a property of the count function their
framework does not address; (iii) the region/size decoupling
(Cor 2.1) — invisible to function-level counting. No tension
claimed; the exponential regime is untestable at toy scale.

Artifacts: `experiments/exp-014-exact-structure-sizes-e2/`
(README pre-registration incl. two pre-run errata, run,
analysis, results).

## 7.5 The exp-017 addendum: the tropical-size refinement of the
## census — exactly two walls, both QDADD-invisible

Status: mechanically VERIFIED over the censused universe
(408 grid + the exp-016 six); the completeness statement is
conjecture-grade and universe-limited. Artifacts:
`experiments/exp-017-tropical-sizes-probe/`.

**Setup.** For a trained-state net write the tropical split
f = P − Q with P = Σ_{j∈J⁺} outw_j σ(z_j), Q = Σ_{j∈J⁻}
|outw_j| σ(z_j) (exact rationals; the max-plus composite
P_B/Q_B/refinement_B/f_B = maximal-affine-region counts on B =
[−2,2]², computed by the exp-014 cell+gluing machinery; P_R² the
same counts on a certified big box [−M,M]², M exact).

**The two-wall refinement (verified 408/408 + 6/6).** Group the
grid by the §6.5 reader-sign table_key (15 classes over the
grid). The full tropical signature (per-parent cell tuple +
global (P_B, Q_B, ref, f_B, FD, P_R²)) is constant on 8 classes
and splits on 7, and EVERY split is one of:

1. **The reader-sign wall (ν=0 inside C_IIb):** Q_B = 1 at ν=0
   (Q = σ(z₁) = u₁⁺ affine) vs Q_B = 2 at ν≠0 (Q =
   u₁+(1−ν)x₂⁺ carries the {x₂=0} kink). The registered witness
   pair (1,3,0)/(1,3,−1/2) shares its census class: the wall is
   tropical-visible, QDADD-invisible.
2. **The composition-cancellation wall (ν=1, all four ν>0
   classes):** σ(z₁)'s x₂-strength −ν cancels σ(z₃)'s +1 inside
   P, so P's B⁺-piece (form u₁) and D⁺-piece (form u₁+(1−ν)x₂)
   merge: P_B drops (C_I 4→3, C_IIa 3→2, C_IIb 2→1) and P_R²
   drops (4→3). Probe-caught (E-017-f): the merge lands INSIDE B
   throughout C_I (u₁ crossing B is C_I's definition), and the
   global merge eats one far-side piece in C_III (gap 2→1).

**Remark (why the census is blind).** The reader-sign tables
record sign combinatorics; both walls are STRENGTH coincidences
(kink strengths 0 vs ≠0; −ν + 1 = 0) that leave every sign table
invariant. Corollary (mechanical): the tropical-size layer is a
strict refinement of the census exactly at these walls —
size-carrying representations (tropical/semidefinite) generically
split sign-census classes. For d>2/n>2 the wall-type inventory
question (Remark 3) reopens at the size layer: do new strength
walls appear?

**The size tables themselves** (per-parent cells, glued sizes,
box-vs-global gaps 0/1/2, f_B = f_R² = 2 family-identical via
the z₁/z₂ dupe, P-F: pruned Newton polygons are points/segments
everywhere — only the trivial factorization) are recorded in the
exp-017 README §4/§9 and results.json; the P-E chain f ≤
refinement ≤ FD held 414/414 with refinement < FD strict
everywhere, and f < refinement iff adjacent (P,Q)-cells with
equal f-forms exist (universe-limited operational law).

## 7.5bis The exp-020 answer: the d=3 wall inventory — NO new
## strength-wall type; corner walls move and split

Status: mechanically VERIFIED at family scale (952 nets: the
complete embedded ν-family sweep 408, the tilted prism family 408,
the non-prism n₁=3 family 136); negative result, universe-limited
(three designed families), exactly as pre-registered. Artifacts:
`experiments/exp-020-d3-wall-inventory/` (frozen registration +
probe arc 306/306 + registered run 6,071/0 + analysis).

**The answer to the §7.5 question.** At d=3 the size layer's
strength-wall inventory is UNCHANGED IN TYPE: exactly the two known
strength walls, ν=0 (reader-sign) and ν=1 (composition-
cancellation), both unmoved in all three families, both again
sign-census-invisible. What the dimension lift changes is
exclusively BOUNDARY-VISIBILITY geometry:

1. **The corner wall MOVES in the prism family** (δ = 2ν+2|w| →
   δ = 4ν+2|w|; the shadow-reduction lemma — d3mach readouts ==
   frozen d=2 tropics on the stretched box [−2,2]×[−4,4] —
   verified 408/408 across two codebases and two dimensions), and
2. **the corner wall SPLITS into a two-level structure in the
   non-prism n₁=3 family**: single-coordinate parents carry
   δ = 2ν+2|w|, double-coordinate parents δ = 4ν+2|w|, with a
   genuinely-3D intermediate regime (δ−2|w|)/4 < ν ≤ (δ−2|w|)/2
   (witness W4 = (1,5,1); strata S1/S2/S3 on the single wall).

**New family-scale law (the run's sharpest observation):** the
composition wall ν=1 is box-UNIFORM in the global layer (P_R³ =
5 at ν=1 for ALL δ — the certified box restores every parent
with u-floor 0) but box-LOCAL in the B-layer (it bites only where
(1,·,·) parents exist, δ > −2|w|; the silent glued rows are
stable on both sides). The registered d=2 CIII rows show the same
pattern (glued (2,1,2,2) both sides, P_R² 4→3), so the law is
dimension-stable: **box geometry, not strength, decides local
wall visibility.**

**The M certificate at d=3** (all three families, 952/952):
M = 2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|) — every
collected plane (kinks AND P/Q monomial-differences) contains the
pencil point P* = (−δ/w, 0, 0), forcing M0 = |δ/w| exactly; prism
and non-prism certificates coincide because the pencil does all
the work.

**The embedded exactness datum:** the (census class, ν-piece)
partition is the EXACT signature partition of the embedded family
(266 change-pairs, 0 between-key coincidences; mirror 136/136) —
the d=2 analytic key structure transports to d=3 without
coincidence, a cleaner statement than the measurability
formalization requires.
