# exp-021 — REGION-at-d3: does the finding-22 win survive the dimension lift?

Registered BEFORE any sweep run. Hand-derived expected values below
predate the probe; probe FAILs are preserved and corrected ONLY via
§0 log entries (append-only). Status line at the bottom.

## §0 Correction log (append-only)

- **E-021-pre-1 (pre-freeze, caught in self-review before the
  probe):** two §4 M-listings were arithmetically sloppy in the
  draft — (2,3,1) listed "max(3/2,3,3,3/4)" (the 3/4 should be
  3/2 = |δ/(1+ν)|, and the 3 = |δ/(1−ν)| term must be SKIPPED at
  ν=1) and (1,5,1) listed "max(5,5,∞?,5/2)" (sloppy skip notation).
  Both M VALUES (13/2 and 12) were already correct; only the
  listings were fixed. No expected value changed.
- **E-021-pre-2 (pre-freeze, caught in self-review before the first
  probe execution):** the probe's F-5'(i) load-bearing check was
  first drafted as a grid-pair comparison of routed f VALUES —
  wrong (two points in the SAME piece can differ in affine value:
  false positives). Replaced before execution by the exact check
  registered in §3.4(i): wall removal → feasible reduced pattern
  meeting two different PIECES, via dim3d feasibility over cells
  (reps3.wall_removal_collision). build3 was extended to return
  per-cell piece ids for this. The first executed probe was
  therefore ALL_PASS 291/291 (0 FAILs; preserved in
  probe-output.txt), including this check on all 18 witnesses.
  Cost measured: dim3d median 36 / max 115 calls, 0.17 s/net
  (vs the §5 P-H budget estimate ≤3× readout — comfortably under).
- **E-021-1 (post-freeze; run-1 REGISTERED RUN FAILED — prediction
  P-D's CELLS piecewise table was WRONG for the ν=−1 class; preserved
  in run-output-run1.txt and results/results-run1.json).**
  Run-1 verdict: 18,227 checks, **238 FAILs**, wall 147.9 s. The
  FAILs are EXACTLY the 119 ν=−1 nets (51 A + 51 B + 17 C) failing
  the two checks `P-D sum_k` and `P-D bytesC` — and NOTHING else:
  all wall extractions, all grid gates (0 failures across
  1.3M routings), canonicalization (1 object per family), all
  ops/bytes wins, all ratios, and all wall load-bearing checks
  PASSED for all 952 nets.
  **Diagnosis (machine-verified first-hand, diag_run1.py):** at
  ν=−1 the masked first-row form DUPLICATES the third row at every
  s₁=0 parent: z₁ = −ν·u₂ = u₂ = z₃ (embedded: x₂; tilted: x₂+x₃;
  non-prism: the shared u₂/u₃ coordinate form), so the distinct-form
  count k_s drops by 1 in each affected parent. Registered values
  wrongly used the generic-ν<0 class. The d=2 registration had
  exactly this class documented (exp-018 README §3: "Σk = 5
  (ν ∉ {0,−1}) or 4 (ν ∈ {0,−1})"; the ν ∈ {0,−1} cohort was
  MERGED at d=2 too) — a PORTING OMISSION, not a new phenomenon.
  The probe did not catch it because no ν=−1 witness was frozen
  (witness strata covered ν ∈ {1/2, 0, −1/2} only) — lesson
  recorded: witness strata must cover every structural ν-class of
  the grid.
  **Corrected CELLS classes (machine-verified: net_wnu3(−1,−5,−1),
  net_n3(−1,−5,−1), net_n3c(1,3,−1)):**
  A/B: ν>0 (5,5,791); ν<0, ν≠−1 (5,4,727); ν ∈ {0,−1} (4,4,661).
  C: ν>0 (13,11,1771); ν<0, ν≠−1 (13,8,1579); ν ∈ {0,−1}
  (10,8,1381). At d=3, exactly as at d=2, the zero-drop (ν=0)
  and dupe-merge (ν=−1) mechanisms COINCIDE in totals.
  **Corrections applied (all referenced here, none silent):**
  §3.2 and §4 tables corrected to four ν-classes; three ν=−1
  witnesses ADDED to §4 ((1,3,−1) per family; 21 total); §5 P-D
  restated over four classes with run-1 recorded as data;
  probe_smoke.py WIT extended to the same 21; run_exp021.py
  CELLS_BY_NU extended to four classes. Re-probe, then run-2.
- **E-021-2 (post-run-2; audit-caught prose erratum — E21 paper-math
  chunk, VERIFIED first-hand by the main agent).** §3.2's non-prism
  per-parent k sentence read "k = 2 for every parent with (s₂,s₃) ≠
  (0,0) or s₁=1" — WRONG for parent (1,0,0): there z₃ ≡ 0 (both its
  units masked off) is dropped as a zero form, so k_(1,0,0) = 1 for
  EVERY ν (z₁ = u₁ alone). Corrected sentence below. NO registered
  total, table value, prediction, or machine datum is affected:
  Σk = 6×2 + 1 + 0 = 13 (ν ∉ {0,−1}) and 10 (ν ∈ {0,−1}) were
  always correct, and were validated by the run, the B21 independent
  recompute (per-parent), and E21's hand recount.

## §1 The question, the universe, the honest scope

**Finding 22 (exp-018, d=2):** for the ν-family [2,2,3,1] the
function-level REGION representation (pieces + walls + routing
table) strictly dominates the NET circuit and the CELLS
computation-level form on BOTH registered metrics (ops 10 vs 26
CELLS vs 31 NET; bytes 154 vs 599 vs 320) — and all 408 family
nets collapse to ONE byte-identical canonical object.

**Question (STATE next-action 1):** does this win survive the
dimension lift to d=3 — where the exp-020 programme has just built
and audit-closed the full readout machinery (d3mach) and answered
the wall inventory (finding 24: NO new strength-wall type; corner
walls move/split; ν=1 box-uniform globally, box-local at B-layer)?

**Universe (952 nets, all built and machinery-validated in
exp-020, artifacts committed at e14f483):**
- Part A embedded ν-family [3,2,3,1], 408 nets (w ∈ {1,−1,2} ×
  δ-grid × ν-grid);
- Part B tilted prism [3,2,3,1] (u₂ = x₂+x₃), 408 nets;
- Part C non-prism [3,3,3,1] (u₂ = x₂, u₃ = x₃), 136 nets.
All have outw = (1,−1,1) and the z₁ = z₂ dupe (frozen exp-013
family spec). M per net from the E-020-pre-1 formula
2+|δ/w|+max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|) (zero
denominators skipped), certified box [−M,M]³.

**NOT in scope (honest):** general architectures (n1, n2 beyond the
designed families), other weight patterns, asymptotic claims,
wall-clock performance claims, and the OQ6 lower-bound program
(separate next-action). The wall-minimality ANALYTIC claim at d=3
is registered with the F-5/E18 labeling discipline: the necessity
argument is stated and its concrete instances machine-checked;
full generality at d=3 remains conjecture-grade.

## §2 Representations and registered cost models (the exp-018 §2 port)

### §2.1 NET — the parameter circuit

The net itself (rp.Net). Parameters #p = n1·d + n1 + n2·n1 + n2 +
n2 + 1; at d=3: [3,2,3,1] → #p = 21; [3,3,3,1] → #p = 28.

**Evaluation protocol** (worst case, dense — exp-018 §2.1
verbatim, dimension-lifted): layer-1 row: 3 mult + 2 add (dot) +
1 add (bias) + 1 compare = 7 ops → 7n1. Layer-2 row: n1 mult +
(n1−1) add + 1 add + 1 compare = 2n1+1 → n2·(2n1+1). Output: n2
mult + (n2−1) add + 1 add = 2n2. Every scalar op counted, none
elided (multiplication by 0 included).

**ops_NET(d=3) = 7n1 + n2(2n1+1) + 2n2** = 13n1+9 at n2=3:
[3,2,3,1] → **35**; [3,3,3,1] → **48**.
**bytes_NET = 16·#p + 16**: 21 → **352**; 28 → **464**.

### §2.2 REGION — the function-level canonical form (d=3)

Built per net ON THE CERTIFIED BOX [−M,M]³ (function level, like
exp-018) by the registered extraction protocol (mechanical, no
per-family hard-coding):

1. masked_forms_direct3 + certified_box3 (d3mach, exp-019/020,
   audit-closed); per parent s (full-dim on the big box:
   dim3d == 3): live cells from subset_cells3 over the live rows
   (outw ≠ 0); each cell carries cons (3D polytope), combo, term.
2. **Adjacency + gluing:** same-parent cell pairs with Hamming-1
   combo difference, and cross-parent pairs with Hamming-1 u-bit
   difference; a pair is adjacent iff dim3d(consA + consB) ∈
   {2, 3} (shared dim-2 face or overlap — the exp-014 criterion
   at d=3, exp-019-validated). Adjacent equal-term pairs: union
   (union-find). Adjacent different-term pairs: WALL = the zero
   PLANE of the differing form (same-parent) or of the differing
   u-row (cross-parent), canonicalized.
3. **Pieces** = union-find components (each has a single term —
   asserted). **Walls** = deduped canonical planes, sorted.
4. **Dense pattern routing table** over 2^W sign patterns (tie
   convention: plane value ≥ 0 → bit 1): a pattern is feasible
   iff it meets some cell with dim3d == 3; the table maps pattern
   → piece; a feasible pattern hitting two pieces is an ASSERT
   FAILURE (this is the sufficiency machine-check).

**canonical_plane(a1,a2,a3,c):** first-nonzero coefficient
positive (negate iff a1<0, or a1=0 ∧ a2<0, or a1=a2=0 ∧ a3<0) —
the canonical_line rule lifted.

**Evaluation protocol:** W plane queries (3 mult + 2 add + 1 add
+ 1 compare = 7 each) + 1 table index + piece term (3 mult + 2
add + 1 add = 6). **ops_REGION = 7W + 7.**
**bytes_REGION = 16·(d+1)·(P+W) + 2^W + 8 = 16·4·(P+W) + 2^W +
8** (terms and planes at 4 rationals × 16 bytes; dense table;
8-byte header).

### §2.3 CELLS — the computation-level form (d=3)

exp-018 §2.3 verbatim, dimension-lifted: per-parent distinct
nonzero live forms (k_s), live cells (C_s), per-parent dense cell
tables (2^k_s), parent routing table (2^n1).

**ops_CELLS = 7n1 + 7·k_max + 8** (n1 u-queries, k_max z-queries
worst case, 2 table indices, 6-op term). **bytes_CELLS = 16·4·(n1
+ Σk_s + ΣC_s) + 2^n1 + Σ_s 2^k_s + 8.**

### §2.4 Conversion cost accounting

dim3d calls are counted throughout the build (the exp-018 dim2d
patch discipline); reported per net (median/max) + wall-clock.
One-time conversion, never charged to per-query ops.

## §3 The three f-collapses and the expected objects (HAND-DERIVED, pre-probe)

All three families share outw = (1,−1,1) with the z₁ = z₂ dupe,
so f = σ(z₁) − σ(z₂) + σ(z₃) = σ(z₃) IDENTICALLY (the exp-013
mechanism, lifted):

- **Embedded:** z₃ = h₂ = σ(x₂) ⟹ **f = σ(x₂)**. Pieces {0, x₂}
  on {x₂ ≤ 0 | x₂ ≥ 0}: **P = 2**; wall **{x₂ = 0}**: **W = 1**,
  canonical plane (0,1,0,0). f_R³ = 2 for all 408 (exp-020 rowsA
  big[3], registered data).
- **Tilted:** z₃ = h₂ = σ(x₂+x₃) ⟹ **f = σ(x₂+x₃)**. Pieces
  {0, x₂+x₃}: **P = 2**; wall **{x₂+x₃ = 0}**: **W = 1**, plane
  (0,1,1,0). f_R³ = 2 (rowsB).
- **Non-prism:** z₃ = h₂+h₃ = σ(x₂)+σ(x₃) ⟹ **f = σ(v)**, v ∈
  {0, x₂, x₃, x₂+x₃} piecewise; σ(v): {x₂>0, x₃>0} → x₂+x₃;
  {x₂>0, x₃≤0} → x₂; {x₂≤0, x₃>0} → x₃; {x₂≤0, x₃≤0} → 0.
  Pieces {0, x₂, x₃, x₂+x₃}: **P = 4**; walls **{x₂=0},
  {x₃=0}**: **W = 2**, planes (0,1,0,0), (0,0,1,0). f_R³ = 4
  (rowsC). **{x₂+x₃=0} is NOT a wall** (caught at design time:
  the 0-piece and x₂+x₃-piece share only the dim-1 LINE
  {x₂=0 ∧ x₃=0} — no dim-2 face; this EDGE-TOUCH case is the
  d=3-specific stress case for F-5' routing, resolved by the
  ≥0 tie convention: the line is routed to the x₂+x₃-piece whose
  term vanishes there, and f is continuous across it).

**Why the mechanical extraction yields exactly these walls:** the
f-term of a cell depends only on the parent's (s₂, s₃) bits (the
dupe cancels all z₁/z₂-combinatorics and s₁ never enters f), so
(a) same-parent Hamming-1 pairs always have EQUAL terms → union,
no wall; (b) cross-parent s₁-bit pairs: equal terms → union; (c)
cross-parent s₂/s₃-bit pairs: terms differ exactly when the
s₂/s₃-flip changes v's active coordinates → wall = that u-row's
zero plane. Hence: embedded {x₂=0}; tilted {x₂+x₃=0}; non-prism
{x₂=0, x₃=0} — all inside every certified box (M ≥ 2).

### §3.1 Expected REGION objects (constant per family — the canonicalization collapse)

| family | P | W | ops | bytes | table size |
|---|---|---|---|---|---|
| embedded (408) | 2 | 1 | **14** | **202** | 2 |
| tilted (408) | 2 | 1 | **14** | **202** | 2 |
| non-prism (136) | 4 | 2 | **21** | **396** | 4 |

(ops_REGION = 7W+7; bytes_REGION = 64(P+W)+2^W+8.) All 952 nets
→ THREE byte-identical canonical objects (per family).

### §3.2 Expected CELLS objects (piecewise in sign(ν); hand-derived per-parent k_s/C_s)

Per-parent distinct-live-form counts k_s and live-cell counts C_s
(on the big box; live = all three rows; the dupe collapses to one
distinct form; zero forms excluded):

- Embedded and tilted (n1=2; parents (s₁,s₂); IDENTICAL counts —
  the prism shadow): k_(1,1)=2, k_(1,0)=1, k_(0,1)=2 (ν ∉ {0,−1})
  / 1 (ν ∈ {0,−1}: at ν=0 z₁ ≡ 0 is dropped as a zero form; at
  ν=−1 z₁ = −νu₂ = u₂ = z₃ DUPLICATES z₃ and the two rows merge
  in the distinct list — E-021-1), k_(0,0)=0. C_(1,1)=2 iff ν>0
  else 1 (z₁ = u−νv two-sided iff ν>0 on the big box; v ≥ 0
  one-sided; z₃ = v active-only); C_(1,0)=1; C_(0,1)=1 (z₁ =
  −νv one-signed on v>0); C_(0,0)=1. k_max = 2.
- Non-prism (n1=3): k = 2 for every parent with (s₂,s₃) ≠ (0,0)
  [E-021-2: this correctly gives k=2 only for those six parents at
  ν ∉ {0,−1}; the OLD wording wrongly included (1,0,0) via "or
  s₁=1" — there z₃ ≡ 0 is dropped, so k_(1,0,0) = 1 for every ν];
  k = 1 for (1,0,0) (z₁ = u₁ alone; z₃ a zero form); k_(0,0,0)=0;
  at ν=0 the (0,·,·) parents drop to k=1 (z₁ ≡ 0) and at ν=−1 they
  drop to k=1 by the z₁=z₃ dupe (E-021-1). Σk = 13 (ν ∉ {0,−1}) /
  10 (ν ∈ {0,−1}). C:
  (1,1,1),(1,1,0),(1,0,1) → 2 iff ν>0 else 1; all other parents
  → 1. ΣC = 11 (ν>0) / 8 (ν<0 and ν=0). k_max = 2.

**Expected bytes_CELLS** (16·4·(n1+Σk+ΣC) + 2^n1 + Σ2^k + 8;
four ν-classes per E-021-1 — run-1 had wrongly merged ν=−1 into
the generic negative class):

| family | ν>0 | ν<0, ν≠−1 | ν=0 | ν=−1 |
|---|---|---|---|---|
| embedded (n1=2) | Σk 5, ΣC 5, tables 11 → **791** | Σk 5, ΣC 4 → **727** | Σk 4, ΣC 4, tables 9 → **661** | Σk 4, ΣC 4, tables 9 → **661** |
| tilted (n1=2) | same → **791** | → **727** | → **661** | → **661** |
| non-prism (n1=3) | Σk 13, ΣC 11, tables 27 → **1771** | Σk 13, ΣC 8 → **1579** | Σk 10, ΣC 8, tables 21 → **1381** | Σk 10, ΣC 8, tables 21 → **1381** |

(At d=3 exactly as at d=2 — exp-018's 599/551/501 split — the
ν=0 zero-drop and the ν=−1 dupe-merge classes COINCIDE in totals.)

**Expected ops_CELLS** = 7n1 + 7·2 + 8: embedded/tilted → **36**;
non-prism → **43**.

### §3.3 Expected per-net comparison (the registered tables)

| family | ops REGION/NET | bytes REGION/NET/CELLS |
|---|---|---|
| embedded | 14 / 35 | 202 / 352 / 791, 727, 661 (four ν-classes, §3.2/E-021-1) |
| tilted | 14 / 35 | 202 / 352 / 791, 727, 661 (four ν-classes, §3.2/E-021-1) |
| non-prism | 21 / 48 | 396 / 464 / 1771, 1579, 1381 (four ν-classes, §3.2/E-021-1) |

**Margins (the d=2 comparison, exp-018 registered values):**
d=2 ν-family: ops 10/31 = 3.10×, bytes 154/320 = 2.08×.
d=3: ops 14/35 = **2.50×**, 14/35 = **2.50×**, 21/48 = **2.29×**;
bytes 202/352 = **1.74×**, 202/352 = **1.74×**, 396/464 = **1.17×**.
The win SURVIVES but NARROWS. Drivers (registered interpretation):
(a) byte cost per form grows (d+1) = 4 vs 3; (b) the non-prism
function GAINS pieces with the coordinate count (P=4: v has
genuinely more affine pieces) while its NET gains only parameters;
(c) ops grow slower (plane queries cost 7 vs 5 but W stays ≤ 2).

**The ops-ordering flip (a genuine d=2↔d=3 difference, registered
as a prediction):** at d=2 ops ordered REGION (10) < CELLS (26) <
NET (31). At d=3 embedded/tilted: REGION (14) < NET (35) ≤ CELLS
(36) — CELLS and NET SWAP, because a z-query costs 7 (not 5)
while the NET's output layer grows proportionally less.
Non-prism keeps REGION (21) < CELLS (43) < NET (48).

### §3.4 F-5' — wall minimality at d=3 (registered statement + labeling)

**(i) Necessity (any routing plane set must contain every wall).**
Argument (dimension-generic restatement of the E19-audited F-5
necessity): let π be a wall plane and F a relative-interior
dim-2 face between pieces A ≠ B on π. Any other plane π' meets F
in a line (or not at all); a polygon minus finitely many lines
has nonempty relative interior, so pick p ∈ rel-int(F) avoiding
ALL planes of a candidate routing set S (finite). Every plane of
S is then locally constant near p, so A-points and B-points
arbitrarily close to p share one S-pattern — the table cannot
assign both pieces → routing fails. Hence π ∈ S. The d=3-specific
content is exactly the dimension shift (faces are polygons;
planes ∩ faces are lines). **Machine-check:** removing any single
wall from the extracted set creates a feasible reduced pattern
that meets two different pieces (collision) — checked per wall,
per net.
**(ii) Sufficiency (walls route f).** Pattern regions are convex;
the table-construction assert (a feasible pattern meeting two
pieces fails the build) is the machine-check; grid gates below
test the concrete routing. The analytic convexity argument at
d=3 (including edge/vertex-only piece touches, as in the
non-prism EDGE-TOUCH case) is CONJECTURE-GRADE at d=3 beyond the
families tested — machine-checked here at family scale (952
nets), consistent with the F-5/E18 labeling precedent.
**(iii) Tie convention.** ≥ 0 → bit 1 (d=2 convention, kept); the
non-prism edge line {x₂=0 ∧ x₃=0} routes to the x₂+x₃-piece with
vanishing term there; f is continuous, so both conventions agree
ON the tie locus; grid A contains the tie points to test this.

## §4 Witness tables (FROZEN expected values; probe validates BEFORE any registered run)

21 witnesses (6 per family + the three ν=−1 dupe-class witnesses
added by E-021-1), expected values from §3 (REGION
constant per family; CELLS piecewise; M from the formula):

### §4.1 Embedded [3,2,3,1]

| net | M | REGION (P,W,ops,bytes) | CELLS (Σk,ΣC,ops,bytes) | NET (ops,bytes) |
|---|---|---|---|---|
| (1,1,1/2) | 2+1+max(1,2,2,2/3)=**5** | 2,1,14,202 | 5,5,36,**791** | 35,352 |
| (1,1,0) | 2+1+1=**4** | 2,1,14,202 | 4,4,36,**661** | 35,352 |
| (1,1,−1/2) | 2+1+max(1,2,2/3,2/3)=**5** | 2,1,14,202 | 5,4,36,**727** | 35,352 |
| (2,3,1) | 2+3/2+max(3/2, 3, [1−ν=0 skip], 3/2)=**13/2** | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (−1,4,1/2) | 2+4+max(4,8,8,8/3)=**14** | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (1,7,1/2) | 2+7+max(7,14,14,14/3)=**23** | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (1,3,−1) [E-021-1] | 2+3+max(3,3,3/2,[1+ν=0 skip])=**8** | 2,1,14,202 | 4,4,36,**661** | 35,352 |

### §4.2 Tilted [3,2,3,1] (u₂ = x₂+x₃)

| net | M | REGION | CELLS | NET |
|---|---|---|---|---|
| (1,1,1/2) | 5 | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (1,1,0) | 4 | 2,1,14,202 | 4,4,36,661 | 35,352 |
| (1,1,−1/2) | 5 | 2,1,14,202 | 5,4,36,727 | 35,352 |
| (2,3,1) | 13/2 | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (−1,4,1/2) | 14 | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (1,7,1/2) | 23 | 2,1,14,202 | 5,5,36,791 | 35,352 |
| (1,3,−1) [E-021-1] | 8 | 2,1,14,202 | 4,4,36,661 | 35,352 |

### §4.3 Non-prism [3,3,3,1]

| net | M | REGION | CELLS | NET |
|---|---|---|---|---|
| (1,1,1/2) | 5 | 4,2,21,396 | 13,11,43,**1771** | 48,464 |
| (1,1,0) | 4 | 4,2,21,396 | 10,8,43,**1381** | 48,464 |
| (1,1,−1/2) | 5 | 4,2,21,396 | 13,8,43,**1579** | 48,464 |
| (1,3,1/2) | 2+3+max(3,6,6,2)=**11** | 4,2,21,396 | 13,11,43,1771 | 48,464 |
| (1,5,1) | 2+5+max(5, 5, [1−ν=0 skip], 5/2) = **12** | 4,2,21,396 | 13,11,43,1771 | 48,464 |
| (1,1,1) | 2+1+max(1, 1, [1−ν=0 skip], 1/2) = **4** | 4,2,21,396 | 13,11,43,1771 | 48,464 |
| (1,3,−1) [E-021-1] | 2+3+max(3, 3, 3/2, [1+ν=0 skip]) = **8** | 4,2,21,396 | 10,8,43,**1381** | 48,464 |

(Non-prism ν>0 rows all share Σk 13 / ΣC 11 — including ν=1: the
z₁ = u−v two-sidedness at ν=1 uses u_min = 0 open, so C_(1,1,1) =
2 ✓ matches the exp-020 global-layer internal law.)

**Grid gates (registered):** per net, exact equality of routed
REGION f vs net f on:
- **Grid A:** [−2,2]³ step 1 (125 points; includes ALL wall planes'
  tie points and the non-prism edge line {x₂=0 ∧ x₃=0});
- **Grid B:** {±1/4, ±3/4, ±5/4, ±7/4}³ (512 points; no ties on
  any family wall — pure strict-side routing);
- **Grid C:** [−M,M]³ step M/4 (729 points; big-box coverage;
  0 included).
All 952 nets on all three grids; any mismatch is a run FAIL.

## §5 Registered predictions

- **P-A (extraction correctness, all 952):** build asserts pass
  (each piece single-term; feasible patterns hit exactly one
  piece); pieces == machinery f_R³ (rowsA/B/C big[3]: 2/2/4);
  extracted wall SET == the §3 analytic set exactly (embedded
  {(0,1,0,0)}; tilted {(0,1,1,0)}; non-prism {(0,1,0,0),
  (0,0,1,0)}); grid gates A/B/C zero failures.
- **P-B (canonicalization):** within each family every REGION rep
  is byte-identical (pieces, terms, walls, table): 408→1, 408→1,
  136→1; 952 nets → 3 canonical objects (stored once each as
  artifacts).
- **P-C (ops win, all 952):** ops_REGION < ops_NET strictly:
  14 < 35 (embedded, tilted), 21 < 48 (non-prism).
- **P-D (bytes win + ordering, all 952):** bytes_REGION <
  bytes_NET < bytes_CELLS strictly, with bytes_CELLS matching the
  §3.2 four-class piecewise table (791/727/661 embedded+tilted by
  ν-class incl. the ν=−1 dupe class; 1771/1579/1381 non-prism;
  corrected by E-021-1 after run-1's 238 FAILs — the original
  three-class table is preserved in run-output-run1.txt).
- **P-E (the ops-ordering flip):** ops_CELLS ≥ ops_NET for
  embedded+tilted (36 ≥ 35) — the d=2 REGION<CELLS<NET ops
  ordering becomes REGION < NET ≤ CELLS; non-prism keeps
  REGION (21) < CELLS (43) < NET (48). Both orderings verified
  per net from the registered formulas.
- **P-F (margins):** the win ratios equal §3.3 exactly (2.50×,
  2.50×, 2.29× ops; 1.74×, 1.74×, 1.17× bytes); the narrowing vs
  d=2 (3.10×, 2.08×) is reported as data with the §3.3 drivers.
- **P-G (F-5' machine checks, all 952):** for every wall of every
  net, removing it yields a feasible reduced pattern meeting two
  different pieces (collision) — every wall is load-bearing; and
  the extracted set routes f exactly (P-A grids) — sufficiency.
  The necessity/sufficiency ANALYTIC claims carry the §3.4
  labeling.
- **P-H (conversion cost, honest accounting):** per-net dim3d
  call counts (median/max) + wall-clock reported; one-time;
  budget note: exp-020's readout baseline is ≤1.4 s/net worst,
  260.6 s for the full 952-net readout sweep; exp-021's build
  adds adjacency + table dim3d calls (estimated ≤ 3× readout);
  the PROBE measures the true cost before the run and any
  budget correction is logged via §0.

## §6 Honesty and discipline

- Exact Fractions everywhere; no randomness; CPU (Apple M1, 8 GB).
- Every expected value above was hand-derived BEFORE the probe;
  the probe validates the machinery against THESE tables (not
  vice versa); probe FAILs preserved verbatim; corrections only
  via §0 entries; predictions may only be corrected BEFORE the
  registered run, with the correction logged.
- The registered run script is committed BEFORE execution
  (executed code == committed code).
- Negative or surprising results are reported as data (the P-E
  flip is registered as a prediction precisely because it is a
  dimension-lift DIFFERENCE, not a confirmation of d=2 order).
- Artifacts compact: per-net rows only (no member lists); the
  three canonical REGION objects stored once.

STATUS: run-1 executed (147.9 s) and FAILED — 238/18,227 checks,
all and only the ν=−1 CELLS class (P-D); everything else passed
on all 952 nets. Diagnosis + corrected four-class registration:
E-021-1 (§0, append-only; original artifacts preserved in
run-output-run1.txt + results/results-run1.json). Re-probe with
21 witnesses, then run-2. Nothing beyond run-1 has run.
