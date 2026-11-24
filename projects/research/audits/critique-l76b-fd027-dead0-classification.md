# Critique λ76b (chunk B of 2) — UNIT 94 items (vii)–(x): E-FD-027-d/e, the #7820 adjudication, the dead-0 census

Date: 2026-11-20. Auditor: independent second hand (GLM-5.3-long-context,
compute-first). Scope: `knowledge/CRITIC-PROTOCOL.md` lines 4633–4669 (the
UNIT 94 addendum items (vii)–(x)) plus the two DATED UPDATE blocks (the
executed analyze19 classification; the E-FD-027-e dead-0 census and the
#7820 falsification family). Chunk A (items i–vi) was adjudicated
separately (`audits/critique-l76a-piece-injectivity.md`) and is not
redone here. Method: exact-arithmetic re-derivation (fractions.Fraction
everywhere), the FROZEN machinery via importlib (`run_fd27.py` →
`rp`/`reps`), fresh independent code for every classification, and
perturbation (falsification) families for every causal claim. No git
commands were run; no frozen file was edited.

Scratch (all in `audits/scratch-l76b/`): `common.py` (loader, independent
forward pass, exact witness finder), `s1_net80.py` (items vii+ix),
`s2_ensemble.py` (item viii + fresh classification; log
`s2_log.txt`, data `s2_results.json`), `s3_skips.py`/`s3b_skips.py`
(skip classification + maskable-error hunt; `s3_kinds2.json`,
`s3_detail2.json`), `s4_7820.py` (#7820 extended family + no-zero-stratum
causality; `s4_out.txt`), `s5_dead0.py` (dead-0 census, full rebuild of
all 86 finds + per-comp mechanism classification; `s5_det.json`),
`s6_strata.py` (remaining stratum causality probes + the b1origin label
check).

---

## (vii) The corrected bridge argument on find #80's geometry

**What the record claims** (E-FD-027-d, M3): the unit-2-inactive bridge
ray along a shared parent line is connected, but unit-1's OWN kink can
cross it — the term changes along the bridge — so Mechanism A can
produce disconnected equal-term comps ("the #80 mechanism"); M2 records
that #80 sits on the Mechanism-A codim-1 stratum (W2[0][1] = 0) and has
7 comps / 6 terms with the shared term on comps [0, 4], 3-point verified.

**Re-derivation (machine, exact).** With the frozen machinery,
`reps.build` on #80 (W1=[[1,−2],[1,0]], b1=(0,−1), W2=[[−1,0],[−2,−2]],
b2=(1,1), outw=(1,−1)) reproduces pieces 7, distinct terms 6, shared
term `(0,0,0)` on comps [0, 4]. The inner coordinates are z1 = x1−2x2,
z2 = x1−1; u1 = 1−relu(z1), u2 = 1−2relu(z1)−2relu(z2), f = relu(u1)−relu(u2).
Full analytic cell decomposition (hand-derived, machine-verified):

- **comp 0** = the all-inner-dead cell {z1 ≤ 0, z2 ≤ 0} ∩ box. There
  u ≡ b2 = (1,1) — BOTH outer units LIVE — and f ≡ outw·b2 = 1−1 = 0.
  Witness (−8, −7/2): z = (−1,−9), u = (1,1), f = 0 (machine).
- **comp 4** = the both-outer-dead region: part A {z1 ≥ 1, z2 ≤ 0} and
  part B {z1 ≥ 1, z1+z2 ≥ 1/2, z2 ≥ 0}, merged across their shared
  facet {z2 = 0, z1 ≥ 1}. Witness (−8,−8): z = (8,−9), u = (−7,−15)
  both ≤ 0, f = 0 (machine).
- **The separating band**: {0 < z1 < 1, z2 ≤ 0} with f = z1 on
  0<z1<1/2 and f = 1−z1 on 1/2<z1<1 — strictly positive, verified at
  24 grid points, max f = 1/2. A second separating band {z1 ≤ 0,
  0 < z2 < 1/2} with f = 2z2 borders comp 0 on the z2-live side.
- **Separating wall segments (nonzero term jump)**: on the wall
  {x1−2x2 = 1} (the z1 = 1 line, wall tuple (1,−2,−1)), segment
  {z1 = 1, z2 ≤ 0}: comp-4 side affine term `(0,0,0)`, band side
  affine term `(−1,2,1)` [= 1−z1] — the affine TERMS differ (nonzero
  term jump) while f itself is continuous (verified: f → 0 at the
  wall from both sides). Likewise {z1 = 1/2}: terms (1,−2,0) vs
  (−1,2,1); {z1 = 0}: terms (0,0,0) vs (1,−2,0).
- **Bridge ray check**: the shared parent line between comp 0's parent
  (z1d,z2d) and part A's parent (z1l,z2d) is z1 = 0; the unit-2-inactive
  bridge ray is {(2t, t) : t ≤ 1/2}. Machine check of all six walls:
  three are parallel to the ray, the other three cross only at
  t ∈ {1/2, 3/4, 3/4} — **no wall/kink crosses the open ray**. The
  merge of comps 0 and 4 is blocked not by a kink crossing the bridge
  ray but by the positive-width f>0 band (bounded by the parallel sign
  lines z1 = 1/2 and z1 = 1 of u2's and u1's masked forms).
- **Causality of the recorded stratum**: falsification family
  (machine): the sharing SURVIVES W2[0][1] += {+1/2, +1, −1/2, −1}
  (breaking the "Mechanism-A" zero; pieces 7→8, sharing intact) and
  DIES under b2[0]±1/2, b2[1]±1/2, outw[0]±1/2, outw[1]±1/2 — exactly
  the perturbations breaking outw·b2 = 0. So #80's sharing is caused
  by the codim-1 stratum **{outw·b2 = 0}** (comp 0's constant term)
  plus the open both-dead configuration (comp 4), NOT by the W2 zero.

**Assessment.** The corrected argument's operational conclusion — the
would-be bridge merge is blocked because the term is not the shared
term on the connecting region, so equal-term comps can stay
disconnected — is verified on #80's geometry (band, wall segments, term
jumps all exhibited). But the recorded mechanism story is wrong twice:
(a) the literal picture "unit-1's kink line crossing the bridge ray"
has no instance in #80 (no wall crosses the open bridge ray; the
blocking band is bounded by sign lines parallel to the parent line);
(b) #80's sharing is NOT a Mechanism-A effect and NOT caused by the
W2[0][1]=0 stratum — comp 0's f≡0 is the all-inner-dead constant
outw·b2 = 0 (both outer units live), comp 4's is both-outer-dead, and
the family shows the W2 zero is causally irrelevant. This also
sharpens erratum C3's re-gloss: "disconnected both-outer-dead regions"
describes only comp 4.

**PARTIAL.** Bridge-blocked disconnection verified with full geometry
(comps' cells, separating band, nonzero-jump wall segments); the M2/M3
attribution of #80 to the Mechanism-A/W2-zero stratum is causally
FLAWED (runnable counterexample: the W2[0][1]-perturbation family keeps
the sharing; every outw·b2-breaking perturbation kills it).

---

## (viii) Ensemble arithmetic: 10,000 nets, 4,632 pattern-sharing, 86 maximal-piece-sharing, 140 skips

**Fresh full re-run (independent code, frozen machinery, exact
Fractions, 1311 s):** `s2_ensemble.py` regenerates the ensemble from
the recorded recipe (LCG seed 20261120, values F(next(g)%5−2), zeros
allowed) and recomputes everything with fresh classification code:

```
nets 10000 | skips 140 | pattern-sharing A(term-level) 4684 |
      B(comp-level) 4637 | maximal-piece-sharing finds 86
no-zero finds: 11 -> [729, 775, 1074, 1109, 1559, 2054, 2957, 6066, 7397, 7820, 8608]
dead0-style: zero-term sharing 79 | nonzero-term only 7 | both 0
finds with outw.b2 == 0: 48/86
skip exception types: {'AssertionError': 140}
```

- **10,000 nets: VERIFIED.** **86 maximal-piece-sharing finds:
  VERIFIED** — the find indices reproduce the frozen `finds86.json`
  exactly (all 86, including the 11 no-zero list), all 86 rebuild
  with matching pieces/terms, and the fresh dead-0 classification
  reproduces **79 / 7 / 0** on independent code (twice: fresh
  ensemble pass AND full rebuild-from-parameters in s5).
- **140 skips: VERIFIED, and fully classified (the remit's
  question).** All 140 are a single exception class: the frozen
  `reps.build` cross-check `assert f_B == pieces`
  (`tropical_box`'s piece count vs the union-find comp count), with
  f_B < pieces always (138 cases by 1, 2 by 2, 5 by 3 — matching the
  recorded exception-message distribution exactly). To answer "is
  any skip a maskable error hiding a find?" I instrumented reps.build
  to skip ONLY that assert (the region is fully computed before it;
  nothing else touched; `s3_skips.py`/`s3b_skips.py`):
  - **140/140 skipped nets are would-be finds under the machinery's
    own union-find semantics** (`pieces > #distinct terms` — the find
    predicate would fire on every one). At first sight the skip
    class therefore hides finds.
  - **But the geometry shows none is a genuine maximal-piece-sharing
    find.** For every one of the 152 sharing pairs (witnesses found,
    terms independently verified against my own forward pass, exact
    midpath scans): **f equals the shared term along the ENTIRE
    witness-to-witness segment** — the pair is CONNECTED — and the
    two cells share a genuine FACET (dim of the closed-cell
    intersection = 1, machine-checked via the machinery's own
    `dim2d`). Two adjacency-rule gaps in the frozen union-find
    explain every non-merge: (a) same-parent cell pairs differing in
    TWO combo bits (per-parent proportional outer forms with
    coincident break lines, e.g. skip #774: parents equal, combo
    diff [0,1], dim-1 intersection, equal terms) are never compared
    (rule (a) requires exactly one differing bit); (b) cross-parent
    cell pairs in Hamming-2 parents (coincident inner hinge lines,
    e.g. skip #618: parents (0,0) vs (1,1) sharing a facet; skip
    #1832: (0,1) vs (1,0)) are never compared (rule (b) iterates
    `_hamming1_pairs` only). The tropical count f_B — which counts
    connected affine regions correctly — equals **#distinct terms for
    140/140** skips: under a corrected adjacency every skipped net
    is maximal-piece INJECTIVE. The cross-check assert therefore
    correctly refuses to certify nets on which the union-find comp
    count is provably overcounted; no genuine find is being masked.
  - Consistency cross-tab (152 pairs over 140 skips:
    133×1 + 2×2 + 5×3 = 152 missed merges) matches the recorded
    exception-message counts exactly.
  - The 86 REPORTED finds are unaffected by the adjacency gaps: they
    all passed the same cross-check (f_B == pieces on every buildable
    find), so their comps are genuine connected-component counts
    under BOTH routes.
- **4,632 pattern-sharing: QUESTION.** My fresh counts under the two
  natural definitions — A: distinct terms among table values <
  #patterns (the E-FD-027-c "9 patterns → 4 terms" sense) = **4,684**;
  B: distinct piece-ids < #patterns = **4,637** — bracket but do not
  reproduce the recorded 4,632. The probe's exact definition is
  unrecorded, and the transcript it is cited from
  (`maxpiece_output.txt`, named in the frozen e_fd027d docstring)
  does not exist anywhere in the repo (verified by find + grep). The
  qualitative claim "pattern-level sharing ≈ 46%" is robust (46.4–46.8%
  under both definitions); the exact figure 4,632 is unverifiable as
  recorded. (Minor secondary caveat: any pattern-sharing count over
  the ensemble covers only the 9,860 buildable nets.)

**PARTIAL.** 10,000 / 86 / 140 (and the skip exception distribution)
VERIFIED exactly by a full independent re-run; the dead-0 79/7/0
census and the analyze19 flags confirmed on the same fresh pass; the
140 skips fully classified — no skip hides a genuine find (all 140
are facet-connected equal-term pairs that the frozen cross-check
correctly refuses; the union-find adjacency gaps responsible are
exhibited with runnable examples). The 4,632 pattern-sharing figure
is QUESTIONED: not reproducible under either natural definition
(4,684 / 4,637), with its cited transcript absent from the repo.

---

## (ix) The midpath evidence: 1-of-7 non-affine points — genuine band or vertex-touch?

**What the record claims** (E-FD-027-d, M2): the straight midpath
between the two comps' witnesses passes non-affine points (separation
evidence); the frozen run recorded exactly 1/7 interior samples
breaking the shared affine function.

**Machine verification and sharpening.** With the frozen convention
(cell-vertex witnesses), wa = (−4,−2) (comp 0) and wb = (−4,−4)
(comp 4); the path is x(t) = (−4, −2−2t), along which z1 = 4t,
z2 = −5. Reproduced exactly: 1/7 interior samples non-affine (k=1,
t=1/8: f = 1/2). Dense exact scan (801 points): f ≠ 0 on the open
interval t ∈ (0, 1/4), with closed form f(t) = 4t for t ∈ (0,1/8) and
f(t) = 1−4t for t ∈ (1/8, 1/4) (the kink of f at t = 1/8 is u2's sign
line z1 = 1/2 — a genuine kink crossed by the path, as recorded).

**Band vs vertex-touch: genuine band.** (a) The non-affine set along
the path is an open subsegment of positive length (1/4 of the path;
the k/8 sampling resolves it with a single interior point because its
endpoints lie exactly on sampled boundary points t = 0, 1/4). (b) The
two comps' closures are DISJOINT with positive separation: comp 0
requires z1 ≤ 0, comp 4 requires z1 ≥ 1 (both parts) — no common
point, so this is not an X2-style meet-at-a-vertex situation. (c) The
f>0 band {0<z1<1, z2≤0} of width 1 (z1-units) lies between them, and
perpendicular probes at the non-affine midpoint show f ≠ 0 in the
transverse direction too (2/6 probes at ±1/8, ±1/4, ±3/8 — the band
is thin but two-dimensional). (d) The separating wall segment with
nonzero term jump exhibited under (vii): {z1 = 1, z2 ≤ 0}, affine
terms (0,0,0) vs (−1,2,1).

**VERIFIED.** The 1-of-7 figure reproduces; the separation is a
genuine positive-width kinked band between positively-separated comp
closures, not a vertex-touch artifact; the separating wall segment
and its nonzero (affine-)term jump are exhibited exactly.

---

## (x)-a The executed analyze19 classification (75/11, the 19→11 correction, the stratum predicates)

**What the record claims** (E-FD-027-e): the classification ran
(maxpiece_analyze19.py): 75/86 with zeros; no-zero CORRECTED 19→11;
10/11 no-zero finds on other degenerate strata (w1prop: #729, #775,
#1109, #1559, #2957, #7397; w2prop: #1109, #8608; b1origin:
#1074, #2054, #6066); one candidate #7820.

**Mechanical verification (fresh code, no reuse of the frozen
script's logic beyond the recorded recipe).**
- All 86 finds rebuild from the frozen `finds86.json` parameters with
  the frozen machinery and reproduce their recorded pieces/terms
  (86/86 assert-clean, `s5_dead0.py`).
- The four stratum predicates (zero over all five parameter groups,
  W1-row proportionality, W2-row proportionality, b1∥W1-row) recomputed
  from the parameters: **0 flag mismatches over 86 finds** vs the
  recorded dump.
- No-zero count with the full definition: **11** ✓ (indices match the
  recorded list exactly).
- The "19" of the superseded count is explained exactly: it is the
  no-zero count under the narrower definition (zeros of W1, W2, outw
  only — or equivalently W2, outw, b1, b2): **19**. The recorded
  correction story ("a narrower probe") is arithmetically confirmed.
- [FRESH ENSEMBLE CROSS-CHECK — s2 result inserted in section (viii).]

**Causal audit of the strata (falsification families, ±1/2 minimal
off-stratum perturbations, exact builds).** Membership is not
explanation; I tested each recorded stratum's causal role:

- **w1prop (duplicate inner rows): CAUSAL — all 6 finds.** Breaking
  W1-row proportionality (W1[1][0] ± 1/2) kills the sharing on #729,
  #775, #1109, #1559, #2957, #7397 (12/12 probes; e.g. #729: pieces
  4→3, shared term gone). Note #2957's shared term is a nonzero
  affine (2,−4,−2) — the genuine Mechanism-A residue the dead-0
  census counts in its 7.
- **w2prop: INCIDENTAL for #8608.** Breaking W2-row proportionality
  (W2[1][0] ± 1/2) does NOT kill #8608's sharing (pieces 7→8 and
  7, sharing intact); breaking outw·b2 = 0 does. #1109 carries both
  flags and both perturbations kill its sharing, so its w2prop
  membership is harmless there.
- **b1origin: (i) mislabeled, (ii) INCIDENTAL for all 3 finds.**
  (i) The label "inner hinge through origin" is geometrically false
  for these finds: they are no-zero finds, so b1 = (−2,−2), (−1,−1),
  (1,1) has no zero entry and NO inner hinge line W1[j]·x + b1[j] = 0
  passes through the origin; the coded predicate is "the bias VECTOR
  (b1[0],b1[1]) is parallel to an input ROW of W1" (a space-mixing
  condition with no hinge-through-origin reading I could construct or
  find). (ii) Causality: breaking the proportionality (b1[0] or b1[1]
  ± 1/2 — 8/8 probes on #1074, #2054, #6066) leaves the sharing
  intact; every outw[0] ± 1/2 probe (breaking outw·b2 = 0) kills it.
  All three finds are (live-cancel(u=b2), dead) pairs with
  outw·b2 = 0 (s5 classification).
- **The missing stratum: {outw·b2 = 0} (codim 1).** On the
  all-inner-dead parent every net's term is the CONSTANT outw·b2; it
  equals 0 on a codim-1 stratum, and any disconnected both-outer-dead
  region (open condition) then shares its constant-0 term.
  **48/86 finds have outw·b2 = 0**, including #7820, #80, all three
  b1origin finds, and #8608. This stratum is absent from the
  analyze19 list and from the README's stratum inventory; for at
  least 5 of the 11 no-zero finds it is the actual cause.

**Assessment.** The executed classification's arithmetic is exactly
reproducible (75/11, the 19→11 correction, every flag). Its
explanatory layer is partly wrong: 4 of the 10 "other degenerate
strata" no-zero finds (#8608, #1074, #2054, #6066) are on their
recorded strata only incidentally — the causal stratum is the
unrecorded {outw·b2 = 0}; the b1origin label is geometrically
unsupported. The w1prop stratum (6 finds) is genuinely causal.

**PARTIAL.** Counts and flags VERIFIED (fresh, 0 mismatches; 19→11
correction confirmed exactly); stratum causality FLAWED for the
b1origin trio and #8608 (runnable counterexamples: off-stratum
perturbations that preserve the sharing), with the correct stratum
{outw·b2 = 0} identified and machine-verified.

---

## (x)-b The dead-0 census (79/86 zero-term, 7/86 nonzero, 0 both)

**What the record claims** (E-FD-027-e addendum): 79/86 share the
CONSTANT-ZERO term ("Mechanism B: disconnected both-outer-dead
regions"), 7/86 nonzero-term sharing only ("the genuine
Mechanism-A residue ... the zero-reading stratum instances proper"),
0 both.

**Verification (full, fresh).** Rebuilt all 86 finds from frozen
parameters with the frozen machinery; classified every shared term
with independently coded logic (same term format as the machinery:
((g1,g2), c); zero-test g1=g2=c=0). Result:

```
with zero-term sharing : 79   (frozen census: 79)
with nonzero-term only : 7    (frozen census: 7)
both                   : 0    (frozen census: 0)
```

Exact reproduction. The frozen script's classification logic is also
correct on its own terms (one shared TERM counted once regardless of
how many comps share it; zero test matches the machinery's term
format; per-find flags zs>0 / nz>0 / both).

**But the recorded mechanism gloss is wrong for the majority.** I
classified, for every comp sharing the constant-0 term, HOW its term is
zero at an exact witness point (independent forward pass; u ≤ 0 both =
both-outer-dead; u = b2 = live constants = all-inner-dead
cancellation; else live-other):

```
zero-sharing comp-pair types (79 finds):
  ('dead','dead')                      27 finds
  ('dead','live-cancel(u=b2)')         37 finds
  pairs involving live-other comps     15 finds
```

- Only **27/79** are the recorded "two disconnected both-outer-dead
  regions" (and note: that structure needs NO algebraic coincidence —
  it is an open configuration condition).
- **37/79** are (both-dead region) + (all-inner-dead LIVE-cancellation
  comp with term outw·b2 = 0) — the missing codim-1 stratum again;
  all 37 have outw·b2 = 0 (37 of the 48).
- **15/79** involve comps where f ≡ 0 with at least one outer unit
  LIVE: inspection shows these are zero-OUTW stratum instances (a
  live outer unit with outw_j = 0 contributes nothing; e.g. #656
  outw=(0,−2), witness u=(2,0); #1837 outw=(−2,0), u=(0,1/2)) or
  live-live cancellations — all 15 are zero-flag finds, so the
  "75/86 zeros" classification already covers them, but they are NOT
  "both-outer-dead".

The 7 nonzero-term finds: verified their shared terms are nonzero
affine/constant functions (e.g. #1109's shared term is the constant
3; #2957's is (2,−4,−2)); these are the cross-parent equal-affine-term
sharing (Mechanism A proper / duplicate-mask), consistent with the
recorded gloss.

**PARTIAL.** The census counts 79/7/0 and the shared-term
classification logic: VERIFIED exactly (full independent re-run). The
recorded mechanism attribution ("Mechanism B = both-outer-dead
regions", stated as the gloss for all 79 and for #7820 specifically)
is FLAWED as a mechanism story: it is literally accurate for 27/79;
37/79 are dominated by the unrecorded codim-1 stratum {outw·b2 = 0}
pairing a both-dead region with the all-inner-dead live-cancellation
comp; 15/79 are zero-outw/cancellation structures.

---

## (x)-c Adjudication of #7820: the same-row question

**What the record asks** (DATED UPDATE lines 4660–4669 + the E-FD-027-e
addendum): does W2[0] = W1[1] = (−1,−2) cause the disconnected sharing
(third named stratum), or is it incidental (first genuine codim-3
coincidence)? The first-hand falsification family
(net7820_family.py, re-run verbatim) recorded: sharing survives all
W2[0] perturbations ±1, ±1/2; dies under b2[0]±1 and outw[0]±1.

**Verbatim family re-run: reproduced** (all 16 probes match the
recorded outcomes: W2[0]-perturbed nets keep the constant-0 sharing
[0,5] or [0,4]; b2[0]±1 and outw[0]±1 kill it; W2[1][0]±1 and
W1[1][1]±1 keep it).

**My adjudication — the same-row structure is incidental, and #7820
is NOT a codim-3 coincidence, but the causal stratum is not the
recorded one either.** The two sharing comps (machine, exact
witnesses):

```
comp 0 witness (-4, 3/2): z=(-4, 0)  u=(1, 2) = b2  f=0   <- ALL-INNER-DEAD parent:
                          both outer units LIVE; term = outw.b2 = (-2)(1)+(1)(2) = 0
comp 5 witness (-4,-4):   z=(-15,11) u=(-21,-9)      f=0   <- both outer units DEAD
```

The sharing is the constant 0 realized twice: once as the all-inner-dead
parent's constant term outw·b2 (a codim-1 algebraic condition,
outw·b2 = 0), once as a both-outer-dead region (open condition). The
same-row structure W2[0] = W1[1] touches NEITHER: it only makes
u1 = 2x2+2 in the both-live parent (the recorded Q2 observation), a
region not involved in the sharing.

**Extended family (all 14 scalar parameters × deltas {+1,−1,+1/2,−1/2},
56 probes, exact):**

```
probes 56, sharing-with-outw.b2!=0 violations: 0
tabulation (outw.b2==0?, sharing?): {(True,True): 39, (True,False): 1,
                                    (False,True): 0, (False,False): 16}
```

Every probe that breaks outw·b2 (all b2[0], b2[1], outw[0], outw[1]
deltas: 16 probes) kills the sharing; no probe with outw·b2 ≠ 0 keeps
it. 39/40 probes with outw·b2 = 0 keep it — including every W2[0]
(same-row) perturbation, every W1, every b1 perturbation. The single
exception (W2[1][1]+1) has outw·b2 = 0 but loses the sharing because
it destroys the both-dead region itself (u2 = relu(z1)+2 is then never
≤ 0) — consistent with the open-condition part of the story.

**Answers to the recorded questions:**
- "Does the same-row structure cause the sharing?" — **NO**
  (incidental), confirming the dated update's refutation, now with
  the sharper reason: the same-row structure lives on the W2[0] read,
  but comp 0's term outw·b2 does not involve W2 at all, and the
  dead comp survives all same-row-breaking perturbations.
- "Is #7820 the ensemble's first genuine codim-3 coincidence?" —
  **NO.** It sits on the codim-1 stratum {outw·b2 = 0} (one equation
  in the four parameters (outw, b2)), which — together with the open
  existence of a disconnected both-dead region — forces exactly the
  observed sharing. The "controlled by b2[0]/outw[0]" observation in
  the E-FD-027-e addendum is the shadow of this stratum: b2[1] and
  outw[1] perturbations kill the sharing just as reliably
  (verified), which the entry-specific reading would not predict but
  the stratum equation outw·b2 = 0 does.
- Consequently the answer to addendum item (x) as a whole: **no
  find in this ensemble is a genuine codim-3 coincidence.** The 86
  finds decompose as: 75 with zero entries (recorded); 6 on the
  causal duplicate-inner-row stratum (w1prop); and the remaining 5
  (#8608, #1074, #2054, #6066, #7820) on the codim-1 stratum
  {outw·b2 = 0} — a stratum missing from the classification list,
  which should be added as the third named stratum (with the
  b1origin/w2prop incidental memberships noted).

**VERIFIED (adjudication) with a correction:** the same-row question
is genuinely closed — refuted as cause, and #7820 is not a codim-3
coincidence. The recorded causal gloss, however, needs the erratum:
the sharing is NOT "two disconnected both-outer-dead regions"; it is
the all-inner-dead live-cancellation comp (term outw·b2 = 0) plus one
both-outer-dead comp, and the controlling object is the stratum
equation outw·b2 = 0, not the parameter entries b2[0]/outw[0].

---

## Process record (§28 recovery protocol)

This chunk-B audit spanned a session death and continuation. My first
turn's `s2_ensemble.py` launch survived the death as an orphan and was
killed by the main agent at ~13:18 BEFORE writing any JSON; the
continuation turn's fresh run (started 13:14, reniced per the serial
policy) is the ONLY run that produced data — it completed at ~13:37
(elapsed 1311 s). Integrity verified: `s2_log.txt` contains exactly 20
monotone progress lines (500@75 s … 10000@1311 s) followed by the final
summary ending "saved s2_results.json", with no interleaved lines from
the orphan; `s2_results.json` was written only by the fresh run. All
numbers in this report derive from that run (plus the rebuild-based
checks, which are deterministic from frozen data). Final `ps` check at
report time: no leftover process of this audit exists.

## Non-blocking observations

1. **Provenance gap:** the E-FD-027-d docstring cites the probe
   transcript `maxpiece_output.txt` as the source of the ensemble
   totals; that file does not exist anywhere in the repo (only the
   docstring references it). The totals 10,000/86/140 are now
   independently re-derived (section viii), so only the exact 4,632
   pattern-sharing figure remains unverifiable as recorded.
2. The dead-0 census's "zero-term sharing" is a statement about the
   shared TERM, not the mechanism; any future prose calling all 79
   "Mechanism B (both-outer-dead)" instances would inherit the flaw
   documented in (x)-b (27/79 dead-dead; 37/79 outw·b2 = 0 pairs;
   15/79 zero-outw/cancellation).
3. 27/79 dead-dead finds show constant-0 sharing needs no parameter
   coincidence at all (open configuration condition): the
   "degeneracy stratum" framing under-describes this class.
4. The 7 nonzero-term finds' record ("zero-reading stratum instances
   proper") is consistent with the data (all are zero-flag or
   w1prop finds; shared terms verified nonzero), though #2957's
   sharing is w1prop-caused rather than zero-reading — the "proper"
   attribution fits the 6 w1prop finds' structure generally.
5. **Frozen-machinery observation (no recorded number affected):** the
   union-find adjacency in `reps.build` merges only same-parent
   one-bit combo diffs and Hamming-1 cross-parent pairs; equal-term
   cells sharing a facet across a same-parent two-bit combo diff
   (coincident outer-form break lines) or across Hamming-2 parents
   (coincident inner hinge lines) are never compared and stay split.
   The registered f_B cross-check catches every such overcount (140
   ensemble skips, 140/140 with f_B = #distinct terms, i.e. all
   maximal-piece injective under a corrected adjacency), so no
   census or ensemble figure is corrupted — but the gap should be
   recorded with the machinery, and the E-FD-027-d layer's "140 skips
   (recorded, never dropped)" could now carry the one-line
   classification: skips = adjacency-overcount refusals, not hidden
   finds.

## Verdict summary

- (vii) corrected bridge argument on #80's geometry: **PARTIAL** — bridge-blocked disconnection, band, and nonzero-jump wall segments VERIFIED with full exact geometry; the "kink crossing the bridge ray" imagery has no instance in #80, and the Mechanism-A/W2-zero attribution of #80's sharing is causally FLAWED (family counterexample; true cause: outw·b2 = 0 + both-dead open condition).
- (viii) ensemble arithmetic: **PARTIAL** — 10,000 nets / 86 finds / 140 skips (and the skip exception distribution) VERIFIED by a full fresh re-run (1311 s, independent code; the 79/7/0 census and all analyze19 flags confirmed on the same pass); the 140 skips fully classified: 140/140 are would-be finds under raw union-find semantics but NONE hides a genuine find — every sharing pair (152) is facet-connected with equal terms (two exhibited adjacency-rule gaps: same-parent two-bit combo diffs; Hamming-2 parent pairs), f_B = #distinct terms on 140/140, i.e. all maximal-piece injective under corrected adjacency, and the frozen cross-check correctly refused them; the 86 reported finds pass the same cross-check and are unaffected. The 4,632 pattern-sharing figure: QUESTION (4,684 term-level / 4,637 comp-level under the two natural definitions; the probe's definition unrecorded and its cited transcript absent from the repo).
- (ix) midpath 1-of-7: **VERIFIED** — genuine positive-width kinked band (f ≠ 0 on the exact interval t ∈ (0,1/4), comps' closures positively separated), not a vertex-touch; separating wall segment {z1=1, z2≤0} exhibited with affine terms (0,0,0) vs (−1,2,1).
- (x)-a analyze19 classification: **PARTIAL** — 75/11 counts, 19→11 correction, and all 86 flag sets VERIFIED fresh (0 mismatches); stratum causality FLAWED for #1074/#2054/#6066 (b1origin, also geometrically mislabeled) and #8608 (w2prop) — runnable off-stratum survivors; actual cause the unrecorded codim-1 stratum {outw·b2 = 0}; w1prop VERIFIED causal (6/6 finds).
- (x)-b dead-0 census: **PARTIAL** — 79/7/0 counts and classification logic VERIFIED (full independent rebuild); the "Mechanism B = both-outer-dead" gloss FLAWED as mechanism (27/79 dead-dead, 37/79 all-inner-dead live-cancellation with outw·b2 = 0, 15/79 zero-outw/cancellation).
- (x)-c #7820 adjudication: **VERIFIED with correction** — same-row structure REFUTED as cause (incidental); #7820 NOT a genuine codim-3 coincidence: it sits on the codim-1 stratum {outw·b2 = 0} (56-probe family: 0 violations; b2[1]/outw[1] also kill the sharing, as the stratum predicts and the entry-specific reading does not); the "two disconnected both-outer-dead regions" gloss corrected to (all-inner-dead live-cancellation comp) + (both-dead comp); addendum item (x) closes as "all 86 finds degenerate, no genuine codim-3 coincidence".
