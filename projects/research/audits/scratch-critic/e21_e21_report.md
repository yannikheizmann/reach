# E21 audit — exp-021 §3 frozen registration derivations (paper-math review)

Auditor: independent re-derivation, BY HAND, of every registered formula and
value in `experiments/exp-021-region-at-d3/README.md` §2–§4. Repo outputs
(run/probe/results) were NOT trusted as the basis of any verdict below; they
are mentioned only as final corroboration. Net definitions were taken
directly from the frozen builders in `reps3.py` (lines 60–91).

Sources read: `experiments/exp-021-region-at-d3/README.md`,
`experiments/exp-021-region-at-d3/reps3.py`,
`experiments/exp-018-exact-rep-efficiency/README.md` (§2.1–§2.3, the
claimed verbatim source of the lifted protocols).

---

## Item 1 — ops_NET = 13·n1 + 9 → 35 (n1=2), 48 (n1=3): **VERIFIED**

Hand count of the dense worst-case forward pass of [3,n1,3,1], counting
every scalar op, multiplication by 0 included (the §2.1 protocol):

Layer 1 (n1 rows, d=3 inputs + bias), per row:
- products w·x₁, w·x₂, w·x₃ (all three counted, even 0-coefficients): **3 mult**
- sum of the 3 products: **2 add**
- add bias: **1 add**
- ReLU compare vs 0: **1 compare**
→ 7 per row → **7·n1**.

Layer 2 (n2=3 rows, n1 inputs + bias), per row:
- n1 mult + (n1−1) add + 1 add (bias) + 1 compare = **2·n1 + 1**
→ **n2·(2n1+1)**. The duplicated z₂ row is counted like any other row
("none elided") — correct worst-case accounting.

Output (linear, no compare): n2 mult + (n2−1) add + 1 add (bias) = **2·n2**.

Total: 7n1 + n2(2n1+1) + 2n2 with n2 = 3 → 7n1 + 6n1 + 3 + 6 = **13n1 + 9**.

- [3,2,3,1]: 14 + 3·5 + 6 = 14 + 15 + 6 = **35** = 13·2+9 ✓
- [3,3,3,1]: 21 + 3·7 + 6 = 21 + 21 + 6 = **48** = 13·3+9 ✓

Matches `ops_net` in reps3.py (n1(2d+1) + n2(2n1+1) + 2n2). Cross-check of
the accompanying byte model (not requested but load-bearing in §3.3):
#p = n1·d + n1 + n2·n1 + n2 + n2 + 1 → 21 / 28; bytes_NET = 16·#p+16 →
**352 / 464** ✓, and the d=2 anchor (§1's "31 NET, 320 bytes" for
[2,2,3,1]: #p = 19 → 16·19+16 = 320; ops 5·2+3·5+6 = 31) is consistent.

## Item 2 — ops_REGION = 7W + 7 → 14 (W=1), 21 (W=2): **VERIFIED**

Re-derived from the routing procedure (`route_eval`, README §2.2):

- Per wall (a1,a2,a3,c): value v = a1x1 + a2x2 + a3x3 + c →
  3 mult + 2 add (combine three products) + 1 add (c) + 1 compare (v ≥ 0)
  = **7 ops**. W walls → 7W. (3-coord affine query = 2d+1 = 7, the exact
  lift of d=2's 5.)
- Table lookup: **1 op** (registered convention: composing the W sign bits
  into the index is folded into this single op — same convention as
  exp-018 §2.2 "one table index (1 op)". A modeling choice, honestly
  registered, applied identically at d=2; noted, not a flaw.)
- Affine eval of the routed piece's term t·x + tb:
  3 mult + 2 add + 1 add = **6 ops** (dense, zero coefficients counted —
  consistent with the protocol; the exact lift of d=2's 4).

Total: 7W + 1 + 6 = **7W + 7** → W=1: **14**; W=2: **21** ✓.
Anchors: d=2 gave 5W+5 = 10 at W=1 ✓ (the lift is uniform: query 5→7,
term 4→6).

## Item 3 — bytes_REGION = 16·4·(P+W) + 2^W + 8 → 202, 396: **VERIFIED**

Byte inventory of the REGION object as registered (§2.2):
- P piece terms and W wall planes, each 4 rationals (3 coefficients +
  bias) × 16 B = 64 B per form → **64·(P+W)**;
- dense routing table over 2^W sign patterns, 1 B per entry (piece id;
  P ≤ 4 here; the exp-018 §2.2 convention "1 byte; P ≤ 255") → **2^W**;
- 8-byte header → **8**.

- Embedded/tilted (P=2, W=1): 64·3 + 2 + 8 = 192 + 10 = **202** ✓
- Non-prism (P=4, W=2): 64·6 + 4 + 8 = 384 + 12 = **396** ✓

Sanity on P/W from the §3 f-collapses (re-derived independently):
embedded f = σ(x₂) → pieces {0, x₂}, wall {x₂=0}; tilted f = σ(x₂+x₃)
→ pieces {0, x₂+x₃}, wall {x₂+x₃=0}; non-prism f = σ(x₂)+σ(x₃) →
pieces {0, x₂, x₃, x₂+x₃} (P=4), walls {x₂=0}, {x₃=0} (W=2; the
x₂+x₃=0 locus is only a dim-1 edge touch, not a wall) ✓. The d=2 anchor
16·3·(2+1)+2+8 = 154 matches §1's quoted d=2 value ✓.

## Item 4 — ops_CELLS = 7·n1 + 7·k_max + 8 → 36 / 43: **VERIFIED**

Re-derived from the two-level CELLS evaluation (§2.3; exp-018 §2.3
verbatim, dimension-lifted):
- n1 u-queries: each a 3-coordinate affine form + ReLU compare = 7 → **7n1**;
- k_max z-form queries (worst-case parent): the per-parent distinct
  masked forms are stored as FULL 3-coordinate affine forms (r, b),
  r ∈ R³ (reps3.py `distinct_live_forms` reads `forms[j] = (r, bb)`;
  e.g. embedded (1,1): z₁-form = (w,−ν,0) with bias δ) → 7 each, not
  2n1+1 — this is exactly the d=2 lift (d=2 charged 5 per form-eval,
  `ops_CELLS = 5n1+5k_max+6` at exp-018 line 135) → **7·k_max**;
- 2 table indices (parent table 2^n1, cell table 2^k_s) + 6-op term eval
  = **8**.

Total: 7n1 + 7k_max + 8 with k_max = 2 in every family and every ν-class
(the (1,1) / (1,1,·) parent always retains k = 2):
- n1=2: 14 + 14 + 8 = **36** ✓
- n1=3: 21 + 14 + 8 = **43** ✓

## Item 5 — bytes_CELLS, all eight registered values: **VERIFIED**
(with one minor wording note on §3.2, below)

Formula: 16·4·(n1 + Σk + ΣC) + 2^n1 + Σ_parents 2^{k_s} + 8
(u-forms, distinct z-forms, cell terms at 64 B each; parent table 2^n1;
per-parent dense cell tables; 8 B header — matches `bytes_cells` in
reps3.py).

### Embedded/tilted (n1=2), hand-derived per parent s = (s₁,s₂)
(All 4 parents are full-dim on the certified box: M > |δ/w| gives u₁ =
wx₁+δ both signs; u₂ spans ±M.) Masked forms: z₁ = s₁·u₁ − ν·s₂·u₂
(bias s₁·δ), z₂ dupe, z₃ = s₂·u₂; zero forms excluded.

| parent | k (ν∉{0,−1}) | k (ν=0) | k (ν=−1) | C (ν>0) | C (ν<0) |
|---|---|---|---|---|---|
| (1,1) | 2 {u₁−νu₂, u₂} | 2 {u₁, u₂} | 2 {u₁+u₂, u₂} | 2 (z₁ two-sided iff ν>0) | 1 |
| (1,0) | 1 {u₁} | 1 | 1 | 1 | 1 |
| (0,1) | 2 {−νu₂, u₂} | 1 {u₂} (z₁≡0 dropped) | 1 {u₂} (dupe merges) | 1 (z₁ one-signed) | 1 |
| (0,0) | 0 | 0 | 0 | 1 | 1 |

Σk = **5 / 5 / 4**; ΣC = **5 (ν>0) / 4 (all ν ≤ 0 classes)**;
Σ2^k = 4+2+4+1 = **11** (ν∉{0,−1}); 4+2+2+1 = **9** (ν∈{0,−1}).
C_(1,1)=2 iff ν>0 re-derived: within u₁,u₂ ≥ 0, z₁ = u₁−νu₂ takes both
signs iff ν>0 (u₁=ε, u₂=M ⇒ negative side nonempty); at ν=1 open u_min=0
still gives the negative side ✓ (the §4.3 ν=1 note is right).

- ν>0: 64·(2+5+5) + 4 + 11 + 8 = 768 + 23 = **791** ✓
- ν<0, ν≠−1: 64·(2+5+4) + 4 + 11 + 8 = 704 + 23 = **727** ✓
- ν=0: 64·(2+4+4) + 4 + 9 + 8 = 640 + 21 = **661** ✓
- ν=−1: same k/C profile (dupe-merge instead of zero-drop) → **661** ✓
  (distinct mechanisms — z₁≡0 dropped vs z₁=z₃ merged — identical totals;
  the README's "COINCIDE in totals" claim is arithmetically exact.)

### Non-prism (n1=3), hand-derived per parent s = (s₁,s₂,s₃)
z₁ = s₁u₁ − ν(s₂u₂ + s₃u₃), z₃ = s₂u₂ + s₃u₃:

| parent | k (ν∉{0,−1}) | k (ν∈{0,−1}) | C (ν>0) | C (ν<0/0/−1) |
|---|---|---|---|---|
| (1,1,1) | 2 | 2 | 2 | 1 |
| (1,1,0) | 2 | 2 | 2 | 1 |
| (1,0,1) | 2 | 2 | 2 | 1 |
| (1,0,0) | 1 {u₁} | 1 | 1 | 1 |
| (0,1,1) | 2 | 1 | 1 | 1 |
| (0,1,0) | 2 | 1 | 1 | 1 |
| (0,0,1) | 2 | 1 | 1 | 1 |
| (0,0,0) | 0 | 0 | 1 | 1 |

Σk = 2+2+2+1+2+2+2+0 = **13** / **10**; ΣC = 3·2+5·1 = **11** (ν>0) /
**8** (all other classes); Σ2^k = 4+4+4+2+4+4+4+1 = **27** /
4+4+4+2+2+2+2+1 = **21**.

- ν>0: 64·(3+13+11) + 8 + 27 + 8 = 1728 + 43 = **1771** ✓
- ν<0, ν≠−1: 64·(3+13+8) + 8 + 27 + 8 = 1536 + 43 = **1579** ✓
- ν=0 and ν=−1: 64·(3+10+8) + 8 + 21 + 8 = 1344 + 37 = **1381** ✓ (both)

All eight registered values (791/727/661/661 twice; 1771/1579/1381/1381)
**VERIFIED**, including the per-parent table sums 11/11/9 (A/B) and
27/21 (C). The d=2 anchors (599/551/501 = 16·3·12/11/10 + 4 + 11/11/9 + 8)
recompute exactly too.

**Minor wording note (not a numeric error):** §3.2's sentence "k = 2 for
every parent with (s₂,s₃) ≠ (0,0) or s₁=1" is imprecise as literally
parsed: parent (1,0,0) has s₁=1 but k = 1 (z₃ ≡ 0 dropped; only the
u₁-form is live). The registered totals (Σk = 13/10) are nonetheless
correct, as my per-parent recount shows; the sentence should read
"k = 2 iff (s₂,s₃) ≠ (0,0); k = 1 for (1,0,0); 0 for (0,0,0)".

## Item 6 — M formula witnesses: **VERIFIED**

M = 2 + |δ/w| + max(|δ/w|, |δ/ν|, |δ/(1−ν)|, |δ/(1+ν)|), zero
denominators skipped.

- **(1,7,1/2):** |δ/w| = 7; |δ/ν| = 7·2 = 14; |δ/(1−ν)| = 7/(1/2) = 14;
  |δ/(1+ν)| = 7/(3/2) = 14/3; max = 14 → M = 2 + 7 + 14 = **23** ✓
- **(1,3,−1):** |δ/w| = 3; |δ/ν| = |3/(−1)| = 3; |δ/(1−ν)| = 3/2;
  1+ν = 0 → skipped; max = 3 → M = 2 + 3 + 3 = **8** ✓

Additional spot checks (all consistent with §4 rows): (1,1,1/2):
max(1,2,2,2/3)=2 → M=5 ✓; (1,1,0): ν=0 skipped, max(1,1,1)=1 → M=4 ✓;
(2,3,1): 1−ν=0 skipped, max(3/2,3,3/2)=3 → M=13/2 ✓; (1,5,1): 1−ν=0
skipped, max(5,5,5/2)=5 → M=12 ✓; (−1,4,1/2): max(4,8,8,8/3)=8 → M=14 ✓.
Provenance sanity: the four denominators correspond to the u₁-zero
(δ/w), the z₁-zero at x₁=0 (δ/ν), and the (z₁−z₃)/(z₁+z₃) zeros
(δ/(1+ν), δ/(1−ν)) — the right set of affine forms whose zero geometry
the certified box must contain; +2 margin keeps both signs feasible.

## Item 7 — ν=−1 dupe mechanism: **VERIFIED**

From the frozen builders (reps3.py, verbatim):

- `net_wnu3` (embedded): W1 = [[w,0,0],[0,1,0]] ⇒ **u₂ = x₂**;
  W2 = [[1,−ν],[1,−ν],[0,1]] ⇒ **row0 = (1,−ν), row2 = (0,1)**, b2 = 0.
- `net_n3` (tilted): W1 row1 = [0,1,1] ⇒ **u₂ = x₂+x₃**; same W2.
- `net_n3c` (non-prism): W1 rows [0,1,0],[0,0,1] ⇒ **u₂ = x₂, u₃ = x₃**;
  W2 row0 = (1,−ν,−ν), row2 = (0,1,1).

At a parent s with s₁ = 0: h₁ is masked to 0, so the masked first-row form
is z₁ = −ν·h₂ (embedded/tilted) / −ν·(h₂+h₃) (non-prism). **At ν = −1:
−ν = +1, so z₁ = h₂ = z₃ identically** — the first-row masked form equals
the third row:
- embedded: z₁ = z₃ = u₂ = x₂ ✓
- tilted: z₁ = z₃ = u₂ = x₂+x₃ ✓
- non-prism: z₁-form = s₂u₂ + s₃u₃ = z₃-form (the shared u₂/u₃ coordinate
  form) ✓

Both are affine forms in x with identical (r, b) — they merge in the
distinct-live-form list, so k_s drops by exactly 1 at each s₁=0 parent
where the form is nonzero: embedded/tilted only (0,1): Σk 5→4;
non-prism (0,1,0),(0,0,1),(0,1,1): Σk 13→10. This reproduces exactly the
E-021-1 corrected classes (item 5) and the (1,3,−1) witness rows
(Σk 4 / Σk 10 → bytes 661 / 1381). At parents with s₁ = 1 the h₁ term
survives and no dupe occurs; at (0,0,·) both forms are zero and dropped
regardless — the mechanism is exactly as diagnosed.

## Item 8 — F-5′ honest labeling: **VERIFIED (no overclaim)**

Checked against the README text itself:

- **Necessity = STATED, not claimed proved.** §1 (lines 94–97): "the
  necessity argument is stated and its concrete instances
  machine-checked; full generality at d=3 remains conjecture-grade."
  §3.4(i) presents the dimension-generic rel-interior argument as an
  "Argument (dimension-generic restatement…)", with the machine-check
  ("removing any single wall … checked per wall, per net") carrying the
  concrete instances. I checked the sketch itself for coherence: wall π
  carries a rel-int dim-2 face F between pieces A ≠ B; any other plane
  meets the polygon F in a line or not at all; a polygon minus finitely
  many lines has nonempty rel-interior, so a point p ∈ rel-int(F) avoids
  every candidate plane; all planes are then locally sign-constant near
  p, so A- and B-points arbitrarily close to p share one pattern and no
  table can assign both pieces. Sound as far as it goes; its hidden
  premise (every wall has such a face) is precisely what the per-wall
  machine-check verifies per instance. The heading "(any routing plane
  set must contain every wall)" states the claim, but the body and §1
  keep it at stated+machine-checked grade — conservative, not
  overclaiming.
- **Sufficiency = machine-checked on the families, analytic claim
  conjecture-grade.** §3.4(ii): the table-construction assert + grid
  gates are the machine-checks; "The analytic convexity argument at d=3
  … is CONJECTURE-GRADE at d=3 beyond the families tested —
  machine-checked here at family scale (952 nets)". P-G repeats: "The
  necessity/sufficiency ANALYTIC claims carry the §3.4 labeling."
- **Edge-touch case = conjecture-grade analytic, machine-tested.** §3
  flags {x₂+x₃=0} as NOT a wall (dim-1 line touch only), calls it "the
  d=3-specific stress case for F-5' routing", resolves it by the ≥0 tie
  convention with grid A containing the tie points; §3.4(ii) explicitly
  folds "edge/vertex-only piece touches" into the conjecture-grade
  clause.

The README says exactly what the task's honest labeling requires, and
nowhere upgrades necessity to a general proof or sufficiency to a
theorem.

---

## Corroboration (context only — NOT the basis of any verdict above)

`results/results.json` shows bytesR 202 and bytesC 791/727/661 on
embedded/tilted rows; `run-output.txt` reports run-2 "RUN: ALL_PASS"
(dim3d median 36 / max 115). Consistent with my hand values, but the
verdicts above rest on the independent re-derivations.

## Verdict table

| # | Item | Verdict |
|---|---|---|
| 1 | ops_NET 13n1+9 → 35/48 | **VERIFIED** (hand count 14+15+6 / 21+21+6) |
| 2 | ops_REGION 7W+7 → 14/21 | **VERIFIED** (7/wall dot+compare, +1 index, +6 term) |
| 3 | bytes_REGION → 202/396 | **VERIFIED** (64(P+W)+2^W+8) |
| 4 | ops_CELLS → 36/43 | **VERIFIED** (7n1+7·2+8; z-queries are 3-coord forms, 7 each) |
| 5 | bytes_CELLS 791/727/661, 1771/1579/1381; tables 11/11/9, 27/21 | **VERIFIED** (full per-parent recount; minor §3.2 wording slip on parent (1,0,0), totals unaffected) |
| 6 | M witnesses (1,7,1/2)→23, (1,3,−1)→8 | **VERIFIED** (max 14 / max 3 with the 1+ν=0 skip) |
| 7 | ν=−1 dupe: z₁ = −ν·u₂ = u₂ = z₃ at s₁=0 | **VERIFIED** from reps3.py W2 row0=(1,−ν)/row2=(0,1), u₂=x₂ / x₂+x₃ / (u₂,u₃)=(x₂,x₃) |
| 8 | F-5′ honest labeling | **VERIFIED** (necessity stated+machine-checked; sufficiency conjecture-grade; edge-touch conjecture-grade; no overclaim) |

**Overall: 8/8 VERIFIED.** No arithmetic or conceptual flaw found in the
frozen §3 derivations. Two non-blocking notes: (a) the §3.2 non-prism
per-parent k sentence misdescribes parent (1,0,0) (k=1, not 2) while the
registered Σk totals are correct; (b) the "1 table index" op convention
does not scale with W (bit-composition uncounted) — a registered
convention inherited unchanged from d=2, applied symmetrically to both
reps, not an error.
