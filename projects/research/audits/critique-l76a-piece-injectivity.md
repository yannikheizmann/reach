# Critique λ76a (chunk A of 2) — UNIT 94 items (i)–(vi): the E-FD-027-c piece-injectivity counterexample

Date: 2026-11-20. Auditor: independent second hand (GLM-5.3-long-context,
compute-first). Scope: `knowledge/CRITIC-PROTOCOL.md` lines 4243–4271,
items (i)–(vi) ONLY (the E-FD-027-d addendum items (vii)–(x) are chunk B
and were NOT audited). Method: re-derivation from first principles +
runnable exact-arithmetic checks (fractions.Fraction, no floats), using
the FROZEN machinery (`run_fd27.py` → `reps.py`/`rp`) and independent
re-implementations where the remit requires independence. No git commands
were run.

Scratch scripts (all in `audits/scratch-l76a/`): `a12_mech_nstar.py`
(items i, ii), `a34_stratum_c4.py` (items iii, iv), `a56_dag_semantics.py`
(item v, vi), `a7_x2_witness.py` (follow-up witnesses).

---

## (i) Within-parent injectivity (2-hinge subset-term analysis) + Mechanism A as an identity

**Hand derivation (verified symbolically and numerically).** Within a
parent p (fixed layer-1 active set, mask D_p), outer unit j's
pre-activation restricts to the affine function
v_j|p(x) = w_j D_p W1 x + (w_j D_p b1 + b2_j).

*Constant-part identity.* v_j|p = v_j|p' iff
Σ_{k ∈ diff(p,p')} w_jk (W1_k x + b1_k) ≡ 0. In particular, **if w_j
kills every column where the parents differ, the whole affine function —
slope AND constant part u_j = w_j D_p b1 + b2_j — is parent-invariant**
(the direction Mechanism A uses; w_j = (α,0) with inner unit 1 active in
both parents is the special case). The converse holds on generic nets
(live, pairwise-distinct inner rows) and can fail only when a differing
inner unit is dead (W1_k = 0, b1_k = 0) or two differing inner units
have identical affine rows — exactly the "up to dead units" caveat the
record carries.

*2-hinge subset-term analysis.* Within one parent the cell term for
outer combo C is T_C = Σ_{j∈C} outw_j v_j (affine). If T_C = T_{C'} on
an open cell for C ≠ C', then Σ_{j∈δ} ±outw_j v_j ≡ 0 over the
symmetric difference δ. |δ| = 1 forces v_j ≡ 0 — a dead form, excluded
from live cells by the machinery (`distinct_live_forms` drops zero
forms). |δ| = 2 forces outw_1 v_1 = ±outw_2 v_2 — **the forms must be
parallel (proportional)**. So within-parent injectivity can only fail
under a parallel-forms coincidence; generically it holds.

**Evidence** (`a12_mech_nstar.py`):

```
abstract identity test: 18504 parent-pairs; Mechanism-A direction
  (kills => invariance) failures: 0; converse failures on GENERIC nets
  (live, distinct inner rows): 0; converse failures explained by
  dead/duplicate inner units: 74
subset-term test: 17874 combo pairs; equal-term collisions: 10 ALL
  with parallel forms, 0 with non-parallel forms
```

**N* hand enumeration** (parents = quadrants since W1 = I, b1 = 0;
live combos determined by exact 2D feasibility via vertex enumeration;
7 live cells total):

```
within-parent equal-term collisions (distinct live combos): 0
cross-parent equal-term live-combo pairs: 2
  cross-parent shared term (0,0,0): parent(0,0) combo() == parent(0,1) combo()
  cross-parent shared term (1,0,0):  parent(1,0) combo(1) == parent(1,1) combo(1)
```

i.e. every term collision on N* is cross-parent: the empty-combo
constant 0 and the Mechanism-A combo {1} term x1 (outer unit 1 has
w = (1,0), so its contribution z1 = x1 is identical in both parents
where inner unit 1 is active).

**VERIFIED.** Mechanism A is an identity (constant part included); the
2-hinge derivation is correct; within-parent injectivity holds on N*.

---

## (ii) N*'s region with the frozen machinery + independent 3-witness verification

Frozen `reps.build` on N* (W1 = I, W2 rows (1,0),(1,−1), b2 = (0,−1),
outw = (1,1)):

```
W=4  P(pieces)=4  |table|=9  distinct piece-ids in table=4  distinct terms=4
walls: (0,1,0), (1,-1,-1), (1,0,-1), (1,0,0)
  piece 0 <- patterns [0, 4, 8] : term 0
  piece 1 <- patterns [7]      : term 2x1 - 1
  piece 2 <- patterns [1, 5, 9, 11] : term x1
  piece 3 <- patterns [15]     : term 2x1 - x2 - 1
sharing structure: {term 0: 3 patterns, term x1: 4 patterns}  [and 2 singletons]
```

— exactly the recorded claim (9 realizable patterns → 4 distinct terms;
constant 0 shared by 3, term x shared by 4) and the frozen
`e-fd027c-output.txt` numbers.

**Independent verification** (own grid step 1/4 on [−4,4]², own sign
convention a·x + c ≥ 0 → bit 1, no reuse of the frozen script's
witness logic):

```
independent verification: 9/9 patterns witnessed (3 non-collinear
  + full-cell check), 0 term mismatches; grid pts on walls: 124;
  grid-only patterns not in table: []
all interior-grid patterns realizable: True
frozen route_eval vs net on sample: 0 mismatches
```

Every pattern cell was checked at ALL of its interior grid points (not
just 3 witnesses): f(x) equals the table's affine term everywhere, 0
mismatches.

**VERIFIED.**

---

## (iii) The codim-1 stratum claim + a Mechanism-A instance with w_j = (0, α)

**(0, α) construction** (outer unit reading only inner unit 2): all five
candidate instances are non-injective, e.g.

```
(0,1),(1,-1), b2=(0,-1), outw=(1,1) : 6 patterns -> 3 piece-ids  non-injective=True
(0,2),(1,-1), ...                   : 6 -> 4                  non-injective=True
(0,1),(1,1),  ...                   : 12 -> 5                 non-injective=True
```

So the Mechanism-A failure is realized with w_j = (0, α) as well — the
stratum is symmetric in the two entry patterns, as recorded.

**6-point b2_2 family, independent re-run** (frozen N* shape, vary b2_2):

```
b2_2 ∈ {-2,-1,-1/2,-3,-1/4,-5}: 9 patterns -> 4 terms each; 6/6 non-injective
```

Matches the frozen output exactly. As *evidence*, the family shows the
failure is stable under a full-dimensional perturbation inside the
stratum (not a codim-3 coincidence) — adequate for the recorded
"verified robust" claim, and the identity in (i) supplies the actual
proof of the mechanism. Adequate; not a proof of the full stratum
picture (see the flaw below).

**FLAWED as recorded, however — the stratum does not force failure.**
The README/script say "Piece-injectivity therefore **fails on** the
codim-1 stratum {some outer unit reads a single inner unit}". That
universal direction is false: the frozen census itself contains
on-stratum nets that are pattern-injective. Runnable counterexample:
**X1** (W2 = identity, every outer row reads exactly one inner unit,
outw = (1,1,1) all live) has |S| = P = 6 — pattern-injective (verified
by recomputation with the frozen machinery and consistent with
results.json, |table| = P on 419/419). The correct statement is
one-directional: Mechanism-A forced sharing can only arise on the
stratum (necessary condition), and it does arise on a full-dimensional
subset of it (N*, the (0,α) instances, the 6-point family) — but
stratum membership alone does not produce failure: cross-parent
same-outer-combo live cells must also exist (in X1 the outer activity
pattern coincides with the inner one, so each outer combo is realized in
exactly one parent).

**PARTIAL.** Existence direction, the (0,α) construction, and the
robustness family: VERIFIED. The recorded "fails on the stratum"
phrasing (stratum sufficient): FLAW, counterexample X1 (and indeed all
408 family nets are on the stratum and trivially injective, see (iv)).

---

## (iv) C4: the random_net nonzero rule and the census explanation

**(a) The random_net rule itself: VERIFIED.** The frozen exp-028
`random_net` uses `nonzero()` for all four W2 entries and both outw
entries (`run_fc1.py` lines 93–102). Regenerating all 30 nets:

```
random_net(1..30): zero W2/outw entries found: 0
```

**(b) The C4 explanation of the 419/419 census observation: FLAW.** C4
as recorded (README §E-FD-027-c and the script docstring) claims "the
frozen generators force every W2/outw entry nonzero (the LCG random_net
nonzero rule) — the codim-1 Mechanism-A stratum is excluded BY
CONSTRUCTION of the census universe". This is factually false for the
419-net census, which contains **not one** random_net net (the universe
is 408 family + 6 designed + 5 E-cohort, `run_fd27.all_nets()`), and is
in fact **overwhelmingly on the stratum**:

```
universe size: 419
  family: zero W2 entries in 408/408; ON the Mechanism-A stratum: 408
          (net_wnu's W2 row (0,1) reads only inner unit 2, outw live)
  six:    zero W2 entries in 1/6 (D5); on-stratum (strict def.): 0
  X:      zero W2 entries in 5/5 (W2 = identity); on-stratum: 5
  TOTAL on-stratum census nets: 413 / 419
```

Precise counterexample to the recorded exclusion claim: X1's W2 = I has
zero entries (exhibited by `run_fd27.Xnet`), X1 is in the census, and
X1 is pattern-injective — so neither "generators force nonzero" nor
"stratum ⟹ failure" describes the census. The 419/419 pattern-injectivity
observation is real (verified below) but its true explanation is: the
408 family nets are trivial (W = 1, P = 2, |S| = 2), and the on-stratum
X-nets are injective because each outer combo is realized in only one
parent (activity alignment), not because the stratum was excluded. C4
conflates exp-028's generator (which does exclude the stratum, but
contributes no census nets) with exp-027's universe (which does not).
This does not affect the counterexample C1/C5 themselves — only the
explanation layer.

**Census injectivity re-check** (results.json + frozen-machinery
recomputation of a 9-net sample spanning family/six/X, including
on-stratum X1):

```
records: 419 ; |table|==P: 419/419 ; T==P: 417/419 ; all three equal: 417/419
fam(1,-7,-2): |S|=2 P=2 ... pattern-injective=True
X1: |S|=6 P=6 distinct-terms=6 ... pattern-injective=True
X2: |S|=6 P=6 distinct-terms=5 ... maxpiece-term-injective=False   <-- see (vi)
X4: |S|=5 P=5 distinct-terms=4 ... maxpiece-term-injective=False  <-- see (vi)
```

**FLAW** (of the C4 sub-claim "excluded BY CONSTRUCTION"; the nonzero
rule for random_net itself and the 419/419 observation are verified).

---

## (v) The DAG measurement: N = 6, L = 4 under all four constructions; the shared subtrees

All four frozen builders on N*, piece mode:

```
A:            N=6 L=4 digest=cff2baaa0549
C(tie_high=T):N=6 L=4 digest=cff2baaa0549
C(tie_high=F):N=6 L=4 digest=cff2baaa0549
C2:           N=6 L=4 digest=cff2baaa0549
B:            N=6 L=4 digest=cff2baaa0549
|S|-1 = 8 ; term mode (A): N=6 L=4 (T=4)
```

Byte-identical reduced DAGs across all constructions (canon True),
matching the frozen output (`N=6 L=4 (|S|-1 = 8) canon=True r2v=0`);
the shared cherries have structurally distinct children (L0 vs L2), so
R2v-strict cannot fire, consistent with r2v = 0.

**Which subtrees are R1-shared** (independent content-signature
reduction of the positional pattern trie): the full trie on the 9 live
patterns has 8 internal nodes (|S| − 1); the three level-4 cherries
over the pattern pairs **{0,1}, {4,5}, {8,9}** — each the fork
"last wall bit 0 → piece 0 (term 0), bit 1 → piece 2 (term x1)" — are
content-identical and merge into one hash-cons node (−2 internal nodes):

```
positional internal nodes (full trie): 8 ; R1 classes: 6
R1-MERGED internal node at trie positions covering patterns
  {0,1}, {4,5}, {8,9}  (the (L0, L2) cherry)
leaf classes: label 0 <- [0,4,8]; label 2 <- [1,5,9,11]; 1 <- [7]; 3 <- [15]
```

8 − 2 = 6 = N; 4 distinct piece labels = L = 4. The sharing is exactly
the Mechanism-A term-x1 structure: the three subtries that distinguish
"term 0" from "term x1" at the deepest wall bit are the same object.

**VERIFIED.**

---

## (vi) The semantics boundary (pattern count vs maximal-piece count)

**N* itself.** Frozen machinery: |S| = 9, pieces (union-find comps,
verified in `reps.py` lines 173–220: cells merged by equal-term
adjacency, one term per comp asserted) = 4, distinct terms = 4;
multi-pattern comps {0: [0,4,8], 2: [1,5,9,11]}. So:

```
pattern->term injective: False ; maximal-piece->term injective: True
```

The addendum's N*-specific statement is correct: the 9→4 collapse is
entirely the cells-finer-than-kink-structure phenomenon, absorbed by
merging; the counterexample is NOT an artifact of the pattern/table
convention — at the pattern level the collapse and the DAG consequence
(N = 6 ≠ |S|−1, item v) are genuine.

**Equivalence of the two readings on the 419 census: VERIFIED.**
|table| = P on 419/419 (results.json, plus 9 sample recomputations with
the frozen machinery) — the E-FD026-b reading is sound on the census.

**FLAW in the addendum's hand analysis, however.** The E-FD-027-c
addendum registers as OPEN: "can MAXIMAL-PIECE injectivity fail
in-class — two DISCONNECTED equal-term comps?", arguing "the
equal-term cells always have a connected zero-jump bridge, hence
merge; the remaining route is a parameter-coincidence (equal terms on
non-adjacent cells = codim-3; realizability open — construct or
prove)". **The repo's own frozen census already contains two
counterexamples to that analysis**: results.json records T < P on
X2 (T=5, P=6) and X4 (T=4, P=5), and recomputation with the frozen
machinery confirms both:

```
X2 ([2,3,3,1], on the Mechanism-A stratum via W2 = I):
  SHARED term (0-vector, 0) on comps [0, 5]
  comp 0 <- pattern 0  (quadrant III), comp 5 <- pattern 7 (quadrant I)
  witness (1,1): f=0, piece 5 ; witness (-1,-1): f=0, piece 0
X4 ([2,4,4,1]): SHARED term 0 on comps [0, 4]
```

For X2 (f = relu(x1) + relu(x2) − relu(x1+x2)): the two 0-comps are the
all-dead quadrant III and the cancellation quadrant I; they meet only at
the origin (no shared facet), so the frozen union-find correctly keeps
them as two comps with the same term — `len(pieces) > len(set(terms))`,
exactly the phenomenon the addendum declared unrealized. It occurs at
codim 2 in outw (outw1 + outw3 = outw2 + outw3 = 0), not codim 3, and
in the architecture class (though not in [2,2,2,1] — the [2,2,2,1]
question is chunk B's E-FD-027-d business). The addendum's "always
merge" bridge argument and the "realizability open" status are both
contradicted by data frozen in this repo before the addendum was
written.

**PARTIAL.** The two-reading equivalence (419/419) and all N*-specific
addendum statements: VERIFIED. The addendum's "always merge / codim-3 /
realizability open" hand analysis: FLAW, counterexamples X2 and X4 in
the frozen census.

---

## Non-blocking observations

- X2's two 0-comps touch at a single point (the origin): as a point
  set the zero set is connected, but under the frozen piece semantics
  (cells glued along shared facets) they are two comps. Any future
  "connectedness" claim about pieces should state which semantics.
- The D5 net has a zero W2 row (0,0) with a live outer unit reading
  zero inner units — also a parent-invariant (constant) contribution;
  the "up to dead units" caveat should arguably cover zero-read rows
  as well as zero outw entries.
- My (i-a) converse test found 74 invariance-without-killing cases, all
  explained by dead or duplicate inner rows; the family generator
  `net_wnu` itself has duplicate W2 rows (1,−ν),(1,−ν) — relevant
  context for why family nets resist the generic analysis.

## Verdict summary

- (i) 2-hinge within-parent injectivity + Mechanism A identity: **VERIFIED**
- (ii) N* region 9→4 + independent 3-witness verification: **VERIFIED**
- (iii) codim-1 stratum + (0,α) construction + 6-point family: **PARTIAL** (existence verified; the recorded "fails on the stratum" sufficiency phrasing is a FLAW, counterexample X1)
- (iv) C4 generator-exclusion explanation of the census: **FLAW** (413/419 census nets are ON the stratum; random_net is not in the census; random_net's own nonzero rule verified)
- (v) N=6, L=4 under all four constructions + R1 subtree identification: **VERIFIED**
- (vi) semantics boundary: **PARTIAL** (two-reading equivalence 419/419 and N* statements verified; the addendum's "always merge / codim-3 / realizability open" analysis is a FLAW — X2 and X4 in the frozen census already have disconnected equal-term comps)

The load-bearing content of E-FD-027-c — the counterexample (C1), its
mechanism identity (C2, existence direction), and the DAG consequence
(C5) — is genuine and independently confirmed. The flaws are in the
explanation layers: C4's census-exclusion story (iv), the
stratum-sufficiency phrasing (iii), and the addendum's
maximal-piece-openness analysis (vi).
