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
