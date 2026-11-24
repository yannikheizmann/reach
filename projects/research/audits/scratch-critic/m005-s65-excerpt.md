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
