# CRITIQUE λ69 — UNIT 88: exp-032/033, FB-P3 / F-33.1 (the Wall Law closed form) — second hand

**Auditor:** λ69 (independent second hand, compute-first).
**Date:** 2026-11-20.  **Rules:** CRITIC-PROTOCOL.md lines 1–33
(binding rules 1–8; rule 2: FLAW requires a runnable counterexample
or precise proof; rule 3: clean verification is a valuable outcome;
rule 7: files written, no git commands run).
**Remit:** CRITIC-PROTOCOL.md lines 4045–4072 (UNIT 88).
**Scratch scripts:** `audits/scratch-l69/` (rerun_552.py, rerun_400.py,
l2_certified.py, l5_enum.py, c1_jump_locus.py; all exact
`fractions.Fraction`, CPU-only, frozen modules imported unmodified).

**Primary sources read:** PROOF-ATTEMPT-wall-law.md (full),
exp-032 README + fb2_closed_form.py + audit-output.txt, exp-033
README + PREREGISTRATION-FB-P3.md + run_exp033.py + run-output.txt +
results-e033.json, exp-017 tropics.py (full), exp-026 run_fb1b.py
(full), exp-013 net_wnu/WS/DS/NUS.

**Guardrail compliance (recurring-error class 10, protocol lines
4074–4093):** every machinery call in my scripts goes through
`fb.key_at` (which clears `fb._dp_cache` per call); no direct
`type_key(net)` call on a fresh net was made anywhere.  The
machinery's own cross-validation assert (tropical_box masked-form
assert) stayed active in all runs.

---

## 0. Independent re-derivation of L1–L5 from the machinery source

I re-derived all five lemmas by hand from `tropics.py`
(`masked_forms_direct`, `subset_cells`, `glue_count`, `pruned_hull`,
`certified_box`) and `run_fb1b.py` (`type_key`/`canonical`), starting
from `net_wnu` (W1 = diag(w,1), b = (δ,0); W2 rows (1,−ν),(1,−ν),(0,1);
outw (1,−1,1); so Jp = {z1,z3}, Jm = {z2}), before trusting any
first-hand statement.  Results (all confirmed by the computations in
§1–§3 below):

- **L1 (presence).** min u1 on the box = δ−2W, max = δ+2W; strict
  inequalities; at |δ|=2W the region is the box edge {u1=0} (dim 1).
  Agrees with (a) and with `presence()` in fb2_closed_form.py. ∎
- **L2 (cut).** Wedge {0 ≤ u1 < νx2, x2 ≥ 0} ∩ box: empty for ν ≤ 0;
  for ν > 0 interior points exist iff −2W < δ < 2W+2ν (u1 ranges over
  (δ−2W, δ+2W) for interior x1; the binding constraint is x2 < 2 ⟺
  u1 < 2ν).  Certified box: the level-1 kink line (w,0,−δ) IS among
  `certified_box`'s collected lines (tropics.py lines 299–300 collect
  all level-1 rows), so M2 ≥ |δ/w| and M ≥ 2+|δ/w| > |δ/w| — the
  u1-line's zero crossing is interior to the big box; both parents
  are full-dim there (|w|M ≥ 2W+|δ|); hence cut(big) = [ν>0]. ∎
  (machine-checked in §2.)
- **L3 (cells).** At (0,·) and (1,0) the z-kink lines coincide with
  parent boundaries or are zero forms (excluded by subset_cells);
  one cell per side when present.  At (1,1) the only interior kink is
  L_A (z1 and z2 share the form (w,−ν,δ); z3's kink x2=0 is the
  parent edge): cells = 1+[cut] per side.  Agrees with (c). ∎
- **L4 (survival).** I wrote out the monomial tables per parent and
  checked each survival region by hand region algebra — including the
  subtle ones: z3 at (1,1) survives iff {x2 ≥ z1+z3} = the wedge has
  interior (iff ν>0, big box); z1 at (1,1) needs {x2 ≤ 0}: dead; the
  (0,1) Q-side zero-form merge at ν=0.  All agree with (d) and with
  `surv_canons()`. ∎
- **L5 (glue).** Complete term table derived independently (see §1).

**Verdict: VERIFIED** — L1–L5 re-derived from the machinery source;
no discrepancy found between my derivation and the proof document §2.

---

## 1. Remit item (1): adversarial check of the L5 equal-key enumeration

**Hand derivation.** I derived the complete cell/term table myself:

- P-terms: (0,0): 0; (0,1): x2 (ν≥0) / (1−ν)x2 (ν<0); (1,0):
  (w,0,δ); (1,1)-main: (w,1−ν,δ); (1,1)-wedge: x2.
- Q-terms: (0,0): 0; (0,1): 0 (ν≥0) / −νx2 (ν<0); (1,0): (w,0,δ);
  (1,1)-main: (w,−ν,δ); (1,1)-wedge: 0.
- ref-keys: (0,0): (0,0); (0,1): (x2,0) [ν≥0] / ((1−ν)x2,−νx2)
  [ν<0]; (1,0): (u,u); (1,1)-main: (z12,z12); (1,1)-wedge: (x2,0).
- f-terms (z1−z2 cancel): (0,0): 0; (0,1): x2; (1,0): 0; both (1,1)
  cells: x2.

Checking all pairwise form-equalities by hand, I find exactly the
doc's equal-key pairs and no others (any other pair differs by an
affine form that is nonzero because w ≠ 0).  Adjacency (dim ≥ 1 of the
region intersection) then gives exactly the doc's merge conditions.
I also confirmed by hand the two easy-to-miss cases: the (0,0)–wedge
Q-pair is equal-key (0=0) but meets only in the point {u1=0, x2=0}
(dim 0 → correctly NOT merged), and the (0,1)–(1,1)main f-pair glues
for ν ≤ 0 (both z12-bits are 1) but not for ν > 0 (bits opposite →
point), where the wedge chain (0,1)~wedge~main carries the x2-component
instead — in every case the x2-cells form ONE component and f_B = 2.

**Machine check** (`l5_enum.py`): I wrapped the frozen machinery's own
`glue_count` to capture its exact global cell lists (P, Q, ref, f;
small and certified box) at 264 adversarial parameter points covering
every combination of p0, p1, ν-sign, ν ∈ {0,1}, and cut, then
enumerated ALL equal-key cell pairs (same-parent included) and
computed the machinery's own gluing dimension `dim2d(consA+consB)`.
Observed glued pairs were compared point-by-point against the doc's
predicted pair set (predicted independently in the script from
p0/p1/c/ν only):

```
adversarial grid: 264 (w, d, nu) points
f_B values observed (small): [2]
f_B values observed (big):   [2]
f glued-pair types observed across the whole grid:
    (((0, 0), 'c'), ((1, 0), 'c'))  [allowed]
    (((0, 1), 'c'), ((1, 1), 'main'))  [allowed]
    (((0, 1), 'c'), ((1, 1), 'wedge'))  [allowed]
    (((1, 1), 'main'), ((1, 1), 'wedge'))  [allowed]
equal-key but NOT glued pairs (P/Q/ref, with dim):
    ('big', 'Q') [(((0, 0), 'c'), ((1, 1), 'wedge'), 'dim=0')]
    ('small', 'Q') [(((0, 0), 'c'), ((1, 1), 'wedge'), 'dim=0')]
problems: 0
VERDICT: L5 enumeration VERIFIED — observed glued pairs equal the
doc's predicted pairs at every grid point (both boxes); no extra
equal-key glued pairs
```

(Three earlier "problem" reports during development were bugs in MY
harness — f-keys are also 2-tuples so a naive isinstance test
misclassified ref; Q-list cells at (1,1) have bits-key 1, not 0; and
at δ=0 the certified box equals [−2,2]² so box-tagging by
`cons == SMALL` was ambiguous.  After fixing the harness, zero
problems.  The frozen machinery was never modified.)

**Verdict: VERIFIED** — the "no other equal-key pairs exist"
enumeration is confirmed by hand and by exhaustive machinery-level
enumeration at 264 adversarial points, both boxes.

---

## 2. Remit item (2): the L2 certified-box containment argument

**Hand argument.** `certified_box` (tropics.py lines 292–330) collects
the kink line of EVERY level-1 row: `lines.append((W0[i][0], W0[i][1],
-b0[i]))`, which for u1 = w·x1 + δ is (w, 0, −δ).  M2 = max |c/a_i|
over the collected lines therefore satisfies M2 ≥ |δ/w|, and
M = 2 + M0 + M2 ≥ 2 + |δ/w|.  Hence the u1-line's zero crossing
x1 = −δ/w is interior to [−M, M], u1 = 0 is attained with x2 free up
to M, and the wedge has interior iff ν > 0; both parents are full-dim
on the big box since |w|M ≥ 2W + |δ| gives min u1 < 0 < max u1
strictly.  This is exactly the proof document's L2 certified-box
argument, and it is sound.

**Machine check** (`l2_certified.py`): 480 (w,δ,ν) points including
|δ| up to 100 (≫ 2W) and ν ∈ {0, ±1, ±5, 1/100, ...}:

```
L2 checks: 480 (w,d,nu) points, all exact
failures: 0
VERDICT: L2 certified-box argument VERIFIED
```

Checks per point: (a) M ≥ 2 + |δ/w|; (b) the line (w,0,−δ) is in
certified_box's own collected line list (recomputed with its verbatim
logic) and M2 ≥ |δ/w|; (c) both parents full-dim on the big box
(machinery dim2d == 2); (d) the closed wedge {0 ≤ u1 ≤ νx2, x2 ≥ 0}
is full-dim on the big box iff ν > 0 (machinery dim2d) — i.e.
cut(big) = [ν>0].

**Verdict: VERIFIED.**

---

## 3. Remit item (3): re-run of both audits from the frozen modules

**552-point census** (`rerun_552.py`; point construction copied
verbatim from fb2_closed_form.py `__main__`, frozen modules imported
unmodified, own process):

```
audit universe: 408 in-grid + 144 fresh = 552
  ... 500/552 (45s, 0 bad)
AUDIT: 552/552 exact, 0 mismatches
(50s total)
```

Matches the frozen audit-output.txt (552/552, 0 mismatches).

**400-point out-of-sample** (`rerun_400.py`; pinned-LCG universe
reproduced verbatim from the prereg, calibrations asserted first):

```
calibrations passed
universe: 400 pinned triples (seeds 1000k+70007, k=1..40)
first 6: [('-1', '2', '-5/6'), ('-1', '-2', '-5/6'), ...]
  ... 400/400 (40s, 0 bad)
exact: 400/400
VERDICT: ALL 400 PREDICTIONS HOLD — closed form CONFIRMED out-of-sample
frozen record verdict: {'exact': 400, 'total': 400, ...}
```

My generated universe is identical to the frozen run's (same first 6
triples), and the frozen results-e033.json verdict agrees.

**Verdict: VERIFIED** — both audits reproduce exactly (552/552,
400/400) in an independent process.

---

## 4. Remit item (4): are the two development-bug fixes the only differences vs the first pass?

What I can verify: the FINAL closed form is correct — by hand
re-derivation (§0), by the L5 enumeration (§1), and by both re-runs
(§3).  What I cannot verify: the delta against the first-pass
formula.  No first-pass artifact exists in the repo (grep for
first-pass/backup variants in exp-032: nothing), and rule 7 forbids
git archaeology.  Additionally the record is internally inconsistent
about the bug count:

- exp-032 README: "During development **one** formula bug was found
  and fixed ... (the big-box Q_B merge term applies only for ν ≥ 0)".
- PROOF-ATTEMPT-wall-law.md §5: "**two** formula bugs were found and
  fixed ... during the first audit pass (the big-box Q_B ν<0 merge
  term — recorded honestly; the derivation transcript is the session
  record)" — only ONE bug is named.
- The remit itself (protocol line 4055) says "Two development bugs".

Since the derivation transcript is only "the session record"
(unavailable to me), the claim "the two fixes are the only
differences" is not independently checkable by the second hand, and
the one-vs-two count is unreconciled.

**Verdict: QUESTION** — the final form is fully verified, but the
"only differences vs first pass" claim is unverifiable from the repo
as it stands, and the bug count is recorded inconsistently
(README: 1; proof doc + remit: 2, with only one bug identified).
Suggested repair: record the first-pass formula (or the precise diff)
in the proof document §5, and reconcile the count.

---

## 5. Remit item (5): do C1–C3 really follow term-by-term from the formulas?

**C1 (wall locus = indicator flip locus; shadowed loci calm).**
Every indicator in (a)–(e) is a boolean function of
[δ<2W], [δ>−2W], [ν>0 ∧ −2W<δ<2W+2ν], [ν=0], [ν=1], [ν≥0] only, so
the canonical type is constant off the union of their flip loci
{δ=2W, δ=−2W, δ=2ν+2W (ν>0), ν=0, ν=1} — checked clause by clause.
Machine check against the MACHINERY (not the formula,
`c1_jump_locus.py`, ε = 1/256, all 12 points incl. superpositions and
both shadowed-locus types):

```
generic                 jumped=False  expected=CALM OK
edge+ (d=2W)            jumped=True  dirs=['w+','d-'] OK
edge- (d=-2W)           jumped=True  dirs=['w+','d+'] OK
tilted (d=2nu+2W,nu>0)  jumped=True  dirs=['w+','d-','n+'] OK
reader-sign (nu=0)      jumped=True  dirs=['n+','n-'] OK
kink-cancel (nu=1)      jumped=True  dirs=['n+','n-'] OK
superposition edge+&nu=0 jumped=True dirs=['w+','d-','n+','n-'] OK
superposition edge-&nu=1 jumped=True dirs=['w+','d+','n+','n-'] OK
shadowed d=-(2nu+2W),nu>0 jumped=False OK
shadowed d=2nu+2W,nu<0   jumped=False OK
problems: 0
VERDICT: C1 jump-locus claim VERIFIED against the machinery
```

**C2 (Union Law, term by term).** Read off the formulas: edge+ flips
the p0 terms (cells(0,·), all small glue counts; f_B constant);
edge− the p1 terms; the tilted wall flips c in cells(1,1) and the
small glue terms (and NOT big_glob — big P_B/Q_B/ref_B contain no
cut-dependence, which the formulas show: the wedge cell and its merge
cancel); ν=0 flips the (0,1)/(1,1) survival tables, the Q-merge terms
and Q_B(big); ν=1 flips the P-merge term and P_B(big).  All of these
are literal term-by-term readings of (c)–(e), and the
machinery-side behaviour is confirmed by the jump-directions above
and by the 552/400 exact comparisons.  **One prose imprecision
found (FLAW, minor):** C2 states the sliver conditional as
"cells(1,1) flips at the ν = 0 crossing iff **−2W ≤ δ** < 2W+2ν";
the correct condition is −2W **<** δ, because at δ = −2W the parent
(1,1) is small-box-absent (p1 = 0, cells = (−1,−1) on both sides) and
NO cells(1,1) flip occurs.  Runnable counterexample
(exact machinery values, ε = 1/256, w = 1):

```
d = -2W (endpoint): cells(1,1) nu<0 -> (-1,-1), nu>0 -> (-1,-1), flip=False
d = -3/2 (strictly inside): cells(1,1) nu<0 -> (1,1), nu>0 -> (2,2), flip=True
d = 2W (edge+ foot): cells(1,1) nu<0 -> (1,1), nu>0 -> (2,2), flip=True
```

This is an error in one endpoint of one prose sentence of C2; the
audited formulas themselves use the strict inequality correctly
(`cut()` in fb2_closed_form.py is strict), so no audited quantity is
affected.  The u1-live conditional ("the ν=1 P-merge term is
multiplied by p1 = [δ>−2W]") is directly the formula term
−[ν=1 ∧ p1] in (e) — verified, including the endpoint (1,−2,1),
which is in the 552 census and passes.

**C3 (carrier semantics).** Verified in the structural sense: every
component formula in (a)–(e) is a combination of exactly the five
indicators, each of which is a box-event of a carrier identified in
L1/L2 (the u1-line for δ=±2W and the tilted wall, the reader/kink
degeneracies for ν=0/1); the L3/L4/L5 derivation shows each count
depends only on its own carrier's events.  This is the honest reading
of C3 and it holds.

**Verdict: PARTIAL** — C1 fully verified against the machinery; C2
verified term-by-term EXCEPT one machine-demonstrated endpoint error
in its prose sliver conditional (−2W ≤ δ should be −2W < δ; minor,
no audited quantity affected); C3 verified.

---

## 6. NEW FINDING (not in the remit, material to FB-P3's provenance): the exp-033 universe is NOT 400 fresh triples

PREREGISTRATION-FB-P3.md claims "FB-P3 tests it at **400 fresh,
never-adjudicated parameter triples**" and (Set A) "**Every triple is
fresh**"; the exp-033 README repeats "400 fresh pinned-LCG parameter
triples".  My re-run computes the universe and intersects it with the
552 previously-adjudicated points (408 census grid + 144 probe
additions):

```
total 400: 400
overlaps with 552: 18
  of which in the 408 census grid: 10
  of which in the 144 probe-fresh points: 8
   idx 60 ('1', '2', '0')     idx 61 ('1', '-2', '0')
   idx 62 ('1', '2', '0')     idx 63 ('1', '-2', '0')
   idx 64 ('1', '1', '0')     idx 166 ('1', '1/2', '0')
   idx 167 ('1', '1/2', '1')  idx 169 ('1', '1/2', '1')
   idx 180 ('-1/2', '1', '1/3')   idx 181 ('-1/2', '-1', '1/3')
   idx 182 ('-1/2', '5/3', '1/3') idx 183 ('-1/2', '-5/3', '1/3')
   idx 185 ('-1/2', '-1', '1/3')  idx 196 ('1/2', '0', '0')
   idx 197 ('1/2', '0', '1')      idx 246 ('1/2', '3/2', '0')
   idx 326 ('1', '2', '0')        idx 327 ('1', '2', '1')
400 triples, distinct: 382
```

So: 18 of the 400 registered comparisons (13 distinct triples) are
re-tests of previously-adjudicated points, and the 400 contain only
382 distinct triples (16 duplicated within the universe — e.g.
(1,2,0) occurs three times).  Note also that run_exp033.py line 75
says freshness "is asserted post-hoc from the record" — no such
assertion was ever implemented or reported.

**This is a FLAW against the preregistration's freshness claim**
(runnable counterexample above), but it does NOT refute the closed
form: 382 of the 400 comparisons (369 distinct fresh triples) are
genuinely out-of-sample and all of them hold; the 18 overlapping
occurrences trivially re-confirm census points.  The honest restatement
is: "out-of-sample confirmation at 369 distinct fresh triples
(382 comparison occurrences), plus 18 re-confirmations of
previously-adjudicated points; 400/400 exact".  F-33.1's mathematical
standing is unaffected; the prereg/README wording is not.

**Verdict: FLAW (provenance/freshness claim; math unaffected).**

---

## 7. Overall summary for adjudication

The closed form itself (PROOF-ATTEMPT-wall-law.md §1 (a)–(e),
implemented in fb2_closed_form.py) is correct at every point I could
touch it: my own hand re-derivation of L1–L5 from the machinery
source, an exhaustive machinery-level enumeration of the L5 glue
adjacency at 264 adversarial points (both boxes), the L2
certified-box argument at 480 points, and independent re-runs of both
audits (552/552 and 400/400 exact).  On the mathematics, I have NO
counterexample to F-33.1 and consider the derivation confirmed at the
grade claimed (derivation + census + out-of-sample).  Three
record-level items need first-hand attention before/while promoting
F-33.1:

1. **FLAW (minor, prose):** C2's sliver conditional endpoint
   (−2W ≤ δ → should be −2W < δ); machine counterexample recorded in
   §5.  No audited quantity affected.
2. **FLAW (provenance):** the FB-P3 "400 fresh, never-adjudicated
   triples" claim is false for 18 occurrences / 13 distinct triples;
   the honest count is 369 distinct fresh triples (382 occurrences) +
   18 re-confirmations.  §6.
3. **QUESTION:** the "two development bugs are the only differences
   vs the first pass" claim is unverifiable from the repo, and the
   bug count is recorded inconsistently (README: 1; proof doc §5 and
   the remit: 2, one named).  §4.

— λ69, 2026-11-20.
