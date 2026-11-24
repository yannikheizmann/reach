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
