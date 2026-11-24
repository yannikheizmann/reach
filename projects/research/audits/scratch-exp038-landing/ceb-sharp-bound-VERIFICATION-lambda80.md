# λ80 adversarial verification — CEB sharp-bound proof draft (2026-11-21)

**Verifier:** λ80 (independent second hand). **Object:**
`ceb-sharp-bound-PROOF-DRAFT-2026-11-21.md` (§§1–10). **Method:** re-derivation
of every named lemma against the verbatim machinery semantics
(commit 711ae42), plus seconds-scale exact-arithmetic probes via the exp-037
shim (`lambda80-verify-probe.py` in this directory; all probe outputs quoted
below are from that script, run 2026-11-21). exp-038b (PID 4429) untouched.
No counterexample to the theorem was found. **Several lemma-level
prose errors/gaps were found and machine-confirmed — none breaks a case
closure, but §5 must be rewritten before results-layer promotion.** One NEW
caveat (a machinery-assert stratum) is reported for §8.

## Verdict summary

| Section | Verdict |
|---|---|
| §0 semantics citations | CONFIRMED (one minor line-number slip) |
| §1 BEND | CONFIRMED |
| §2 CONCENTRATION | CONFIRMED |
| §3 D-SIGN | CONFIRMED |
| §4 Connectivity | CONFIRMED |
| §5 AXIS/D-FIRE | **GAP (machine-falsified prose; closure survives)** |
| §5 L-FIRE | **GAP (wrong mechanism at c≠0; escape conditions incomplete in both directions; closures survive)** |
| §6 (W=3 tree) | CONFIRMED modulo §5 gaps; §6(d) wall-set claim under-specified (direction-safe) |
| §7 (W=4 tree) | CONFIRMED modulo §5 gaps; Case-2 validation REPRODUCED |
| §8 caveats | INCOMPLETE — two additions |
| §10 (c=0 stratum) | CONFIRMED (spot-checks A/B reproduced; one refinement: column sums are per-active-set partial sums) |
| Full theorem (W≥3 ⟹ non-simple, no b2 exclusion) | NOT FALSIFIED — 150-net targeted+random probe: 0 counterexamples (224/224 with the banked 46+28) |

## (i) Lemma re-derivations vs. verbatim machinery

**§0 citations.** Masked forms: tropics.py:64–90 ✓ (z_j|s exactly as quoted,
W1=I). Same-parent wall events: reps.py:181–195 — the draft says "lines
178–208"; the (a)-event is 181–195 (diff of exactly one combo bit at 185–187,
adjacency `e4.dim2d(ca["cons"] + cb["cons"]) in (1, 2)` at 190, term-difference
gate at 191, wall = `canonical_line` of `per_parent[s]["distinct"][diff[0]]`
at 194–195) and the (b)-event is 197–208 (`uline` from the W1 row and b1 at
200, added whenever ANY adjacent Hamming-1 cross-parent pair has differing
terms, 204–208). Cross-parent adjacency is dim-1 only (parents are opposite
half-spaces; a dim-2 overlap is impossible) — relevant below. Certified box:
tropics.py:277–330; the draft cites "277–316" but the M0 pairwise-intersection
loop is 320–326 and M is assembled at 327 — trivial slip, semantics as
stated: level-1 lines collected at 299–300, every live unit's nonzero masked
zero lines at 301–305, monomial-difference lines 306–312; M = 2 + M0 + M2
(327) with M0 over ALL pairwise intersections (320–326). **No-hiding law
CONFIRMED**: any unit-zero-line × level-1-line intersection has both lines in
the collected list, so its coordinates are ≤ M0 < M — in-box. Zero forms
excluded from distinct lists at reps.py:111–112 and tropics.py:106–107 (the
c=0 channel, see §10 below).

**§1 BEND.** CONFIRMED. Algebraic identity (axisX form substituted into D_j
leaves w1·t1 = 0), machine-checked on 24 unit instances (probe X1: bend point
(t0* = −c/w0, t1 = 0) lies on both zero forms, in t-coordinates, 24/24).
In-box by the no-hiding law ✓.

**§2 CONCENTRATION.** CONFIRMED. t0*_0 = t0*_1 forces a common bend point;
both D's pass through it. Note (harmless): holds for line-coincidence in BOTH
regimes defined below (equal forms and proportional-distinct forms) — the
lemma only needs the common point.

**§3 D-SIGN.** CONFIRMED. Crossing of D_j with L_1 at t0‡ = −c/w0, with L_0 at
t1† = −c/w1; in-quadrant iff the respective intercept > 0; both ≤ 0 forces
sign(c) = sign(w0) = sign(w1) and then z_j|(1,1) has constant sign on the open
quadrant. Sign-case machine-checked (probe X1, 24/24). "A
diagonal-contributing unit always has an in-region axis, at every b1" ✓
(the in-region intercept IS the in-region axis intercept).

**§4 Connectivity.** CONFIRMED. u_j = w0·t0⁺ + w1·t1⁺ + c is continuous
piecewise-affine with kinks only on L_0/L_1; hand-checked all sign patterns:
the zero set, when nonempty, is one connected polygonal curve (e.g. mixed row
(+,−), c<0: vertical ray below L_1 + rising diagonal ray; same-sign row c<0:
three-ray "trident" through both bends). "In-region axis ⟺ in-region diagonal
at the bend" ✓ (BEND + transversality, all W2 entries nonzero).

**§5 AXIS/D-FIRE — GAP (prose machine-falsified; conclusion survives).**
The draft: "Coincident lines: both bits flip together at every crossing — no
Hamming-1 pair exists — BOTH drop (net 0's axisY pair)" and "Term
compensation CANNOT kill an axis/diagonal wall"; downstream: "a fired axis
wall is by definition not coincident" (F1, F1′, §6(c), §7 Case 5). This
conflates two coincidence regimes with OPPOSITE firing behavior:

- **Regime A (equal masked forms, (r,bb) identical):** `distinct_live_forms`
  DEDUPS the pair to ONE combo bit (reps.py:113–115); a Hamming-1 pair across
  the common line DOES exist in combo space; the term difference is
  (Σ_{j in class} outw_j)·form (reps.py:191–195 with tropics.py:132–135) —
  the wall FIRES iff the class outw-sum ≠ 0.
- **Regime B (proportional-distinct forms, same zero line, λ ≠ 1):** both
  forms stay distinct; cells across the common line differ in BOTH bits; no
  Hamming-1 pair — never fires. This is the only regime in which the draft's
  sentence is true.

**Machine falsification of the prose (regime A fires):**
- M4: rows (2,1)/(3,1), b2 = (−1,−1), outw = (1,1) — coincident EQUAL-FORM
  axisY pair at t1 = 1 — walls include `('0','1','-1')` (the coincident
  axisY FIRED as one deduped wall); W=7 par=4 trip=7, non-simple.
- P1a: rows (1,1)/(1,−1), b2 = (−2,−2), outw = (1,1) — coincident equal-form
  axisX pair — wall `('1','0','-2')` present; W=5 par=1 trip=2, non-simple.
- Machine falsification of "term compensation cannot kill" (regime A silent):
  P2a/M2 (below) have coincident equal-form axisX pairs with antiparallel
  outw — class sum 0 — the axis is absent from the wall set.

**Why no closure breaks:** everywhere the trees use "fired ⟹ not
coincident", the regime-A alternative is: the coincident axis FIRED, hence is
a wall; CONCENTRATION still puts both D's through the common bend B; if the
other D fires, the axis + both D's are concurrent at B (triple), and the
axis is parallel to the perpendicular level-1 line (axisX ∥ L_0), so if that
level-1 line is also present the pair is a parallel pair. Both escape
routes to non-simplicity are machine-exhibited (P1a: par=1 via axisX ∥ L_0
plus triples; M4: par=4). I checked each use site (§6(a), §6(c), §7
Case 1/2/5, F1/F1′) by hand under the corrected regime split — every branch
still lands in a triple, a parallel pair, or W ≥ 5.

**§5 L-FIRE — GAP (wrong mechanism at c ≠ 0; escape conditions incomplete
in both directions; conclusions survive).**

*Mechanism.* The draft fires L_i via "one-side-active pairs ... the one-side
unit contributes its FULL affine form ... coefficient matching forces
outw_one·w_other = 0, impossible." Re-derivation: a one-side pair across
L_0 shares a positive-length segment S ⊂ L_0; on S the two parents' forms
agree (they differ by w0·t0 = 0 on L_0), so the bits can differ only if the
masked form vanishes on all of S. In strip s1 = 1 the masked form is
w1·t1 + c (nonzero t1-coefficient); in strip s1 = 0 it is the CONSTANT c.
At c ≠ 0 neither vanishes on a segment ⇒ **one-side pairs across L_i are
impossible at c ≠ 0** (they require the zero-form exclusion, i.e. c = 0 AND
s_other = 0 — exactly §10's channel). The actual c ≠ 0 mechanism: every
contribution to the cross-parent term difference is a t_i-multiple
outw_j·W2[j][i]·t_i from ACTIVE-BOTH units (inactive-both contribute 0), so
**L_i fires iff some constant-activity in-box segment has nonzero partial
column sum Σ_{j active on segment} outw_j·W2[j][i]**. The draft's
coefficient-matching prose is vacuous at c ≠ 0. (One-side pairs DO exist at
c = 0 via the zero-form exclusion — the draft's §10 uses them correctly
there; see (iii).)

*Escape conditions, direction 1 (stated escape too weak — additional
conditions needed).* Silence requires the partial column sum to vanish on
EVERY constant-activity segment of BOTH strips. The strip with s_other = 0
has activity governed by sign(c_j) alone (constant c): if exactly one unit
has c_j > 0, that unit is active-alone on the whole strip ⇒ L_i fires. The
draft's escape (coincident + aligned + full column sum 0) does not state
this same-sign-c condition. Partially papered over: for IN-REGION coincident
axis lines, "aligned" (matching sign(w_i) with matching sign(c)) forces
matching c-signs, so the omission is invisible in the trees' usage. Flagged
as prose gap only.

*Escape conditions, direction 2 (stated escape too strong — a NON-coincident
silence channel exists).* If both units are active-EVERYWHERE on a strip
(axisY out-of-region with c > 0, w1 > 0) and the w0-column sum is 0, the
strip is silent with NO coincident crossings — contradicting the draft's
"the concentration-cancellation ... is the only escape from L-FIRE" and the
L-FIRE contrapositive reading used in §6(b) ("L_0 absent ⟹ NO unit's zero
curve crosses L_0" — true here, but the stated reason is incomplete as a
general law). **Machine-confirmed:** P2a: rows (−1,1)/(−1,2), b2 = (2,2),
outw = (1,−1) → walls exactly {L_1, D_0, D_1}, W=3 par=0 trip=1: L_0 silent
via the always-active + column-0 channel (no coincidence), and the set is
the §6(b) configuration, closing non-simple via the CONCENTRATION triple
(coincident equal-form axisX bends at (2,0) ∈ L_1, class outw-sum 0 — regime
A silence). §6(b)'s conclusion HOLDS, through channels the draft partially
mis-describes. Related exhibits: P2b (rows (1,1)/(1,2), c=(2,2), outw
(1,−1)) → W=1 {L_1}: same silence channel with same-sign-positive rows (no
diagonals in-region); M3 (identical units, antiparallel outw) → W=0.

*Aligned/misaligned refinement.* CONFIRMED as stated, and sharpened:
machine P4d (rows (1,−1)/(−1,1), b2 = (0,0), outw = (1,1) — both RAW column
sums zero but w1-signs misaligned) → level-1 lines FIRE (W=2 {L_0, L_1});
the correct silence conditions are PARTIAL sums per active-set segment, and
"aligned" carries the real content. This matters for §10.3 (below).

## (ii) Case trees W=3 (§6) and W=4 (§7)

Checked every closure by hand under the corrected regime split, and by
targeted probes. Findings:

- **§6(a) {L_0, L_1, D_j}:** CONFIRMED. The attempted evasion (make unit j's
  in-region axis coincidence-silent so no 4th wall, and unit k's D
  out-of-region) is impossible: regime-A coincidence needs equal axisX
  forms (w0_k = w0_j, c_k = c_j), which gives unit k the SAME mixed-sign
  status ⇒ D_k in-region ⇒ fires (or coincides with D_j, killing both via
  class-sum/regime-B). Probe M2 (rows (2,−1)/(2,1), b2=(−2,−2), outw
  (1,−1), equal axisX forms) → W=5 par=1 trip=2 non-simple.
- **§6(b) {L_1, D_0, D_1} / mirror:** CONFIRMED — machine-exercised by P2a
  (above), closing via the CONCENTRATION triple. The prose route
  ("L_0 absent ⟹ no crossing") is gap-laden (see L-FIRE) but every
  corrected sub-case lands non-simple.
- **§6(c) {X, Y, D} with axis walls:** CONFIRMED modulo the regime-A gap in
  "axisX_j FIRED ... so it is not coincident" — rescued as in (i)
  (fired-coincident axis ⟹ CONCENTRATION triple with the D's, or parallel
  pair with the level-1 line of the same class if present).
- **§6(d):** under-specified but direction-safe. The claim "the escape
  yields exactly {D_0, D_1}" holds for the draft's specific sign pattern
  (R2 reproduced verbatim: rows (1,−1)/(2,−1), b2=(−2,−4), outw (1,−1) →
  walls {D_0: t0−t1=2, D_1: 2t0−t1=4}, W=2); other escape variants give
  W ∈ {0, 1} (M3, P2b) — never ≥ 3. No W=3 set is reachable through any
  silence channel I could construct or sample.
- **§7 Cases 1–5:** hand-checked; the regime-A gap touches F1/F1′/Case 5
  and is rescued by the CONCENTRATION triple / parallel pair as in (i).
  **Case 2's validation net REPRODUCED verbatim** (R1): rows (1,2)/(−1,1),
  b1=0, b2=(−4,−2), outw=(1,1) → walls exactly {L_1, axisX_0: t0=4,
  D_0: t0+2t1=4, D_1: −t0+t1=2}, W=4 par=0 trip=1 (BEND triple at (4,0)) —
  the draft's (4,0,1) signature. The random search also sampled one more
  (4,0,1) net independently.
- **Missed configurations I specifically hunted:** dead/always-active units
  (P2b, M3, R4), same-unit axis pairs (§7 Case 5 — confirmed no
  coincidence partner available once the same-class axis fired... with the
  regime-A correction: a fired axis CAN be coincident, but then
  CONCENTRATION + the fired axis = triple, so Case 5 still closes), partial
  escapes at nonzero b1 (P3b: W=5 par=1 trip=2), c=0 stratum (below). None
  yielded a simple W ≥ 3.

## (iii) §10, the c = 0 stratum (freshest section)

- **Axis degeneration:** CONFIRMED. At c_j = 0 the (1,0)-form is (w0, 0, 0):
  zero line t0 = 0 ≡ L_0 (parent boundary); the bit-0 cell in parent (1,0)
  is empty (dim ≤ 1, tropics.py:119) so no same-parent pair exists — no
  axis wall from a c = 0 unit. (The (·,0)-parents' forms are the zero form,
  excluded at tropics.py:106–107.)
- **Corner diagonal / corner triple:** CONFIRMED. D_j: w0·t0 + w1·t1 = 0
  through P′ (b2-zero identity, ceb-nonsimplicity-THEOREM.md:96–99);
  in-region iff mixed row; crossings of L_0 and L_1 both AT P′, in-box by
  no-hiding (M0 covers L_i ∩ D_j). **Spot-check A REPRODUCED** (R3): rows
  (1,−1)/(−1,−1), b2 = (0,−3) → walls exactly {L_0, L_1, D_0}, W=3 par=0
  trip=1 (corner triple at P′).
- **§10.1 (one c=0 mixed unit + c ≠ 0 partner, "BOTH level-1 walls fire"):**
  CONFIRMED — and this verifier's own initial hand derivation to the
  contrary was WRONG, worth recording as the mechanism: the c=0 unit is
  ONE-SIDE-ACTIVE across L_0 in the (·,0) strip (its (0,0)-form is the
  excluded zero form — contributes 0 — while its (1,0)-form w0·t0 with
  w0 > 0 is active on the whole parent), so Δ = outw_j·w0_j·t0 ≠ 0 — the
  one-side channel is REAL exactly here (it is impossible at c ≠ 0, see
  (i)). Machine: P3a (rows (1,−1)/(1,−2), b2 = (0,−3)) → W=5 par=1 trip=2,
  L_0 present; P3b (same at b1 = (1,−2)) → W=5 par=1 trip=2. The corner
  triple or the partner's bend triple closes every branch.
- **§10.2 activator correction:** CONFIRMED. Positive same-sign c=0 rows
  are activators (active in all three nonzero-mask parents; fire level-1
  walls through their nonzero columns); negative same-sign rows are inert
  (bit-0 cells only). **Spot-check B REPRODUCED** (R4): rows (1,1)/(−1,−1),
  b2 = (0,−3) → walls exactly {L_0, L_1}, W=2. The draft's recorded
  falsified prediction and its correction are accurate.
- **§10.3 (both c = 0):** CONFIRMED with one sharpening. The full silence
  condition is per-active-set PARTIAL column sums: L_0 silent iff
  Σ_{j: w1_j>0} outw_j·w0_j = 0 (strip (·,1)) AND Σ_{j: w0_j>0} outw_j·w0_j
  = 0 (strip (·,0), where the one-side zero-form channel makes every
  w0>0 unit contribute); mirror for L_1. The draft's "aligned crossings at
  P′ + BOTH column sums zero" is correct for the aligned-both-active
  configuration; misaligned w-signs fire even with raw column sums zero
  (P4d: rows (1,−1)/(−1,1), b2 = (0,0), outw (1,1) → {L_0, L_1} W=2 via
  firing; NOT the silent escape). Escape-configured nets give walls
  ⊆ {D_0, D_1} (P4a–c: corner triples when level-1 fires; W ≤ 2 otherwise).
  §10's conclusion — no c=0 configuration reaches a parallel-free W ≥ 3 —
  held in every hand case and every machine sample.
- **c=0 counterexample hunt (remit iii):** failed to produce one. Targeted
  both-c=0 families (P4a–d), one-c=0 mixed partners at b1 = 0 and b1 ≠ 0
  (P3a/b), activator/inert pairings (R3/R4), plus 150-net randomized search
  with b2 entries drawn from a lattice including 0 (below). Zero simple
  nets at W ≥ 3.

## (iv) Full-theorem falsification attempt (remit iv)

Randomized exact search, 150 nets (seed 20261121), W2 entries
{±1, ±2, ±3, ±1/2}, b1 {0, ±1, ±2, ±1/2}, b2 {0, ±1..±4, ±1/2} (c=0
stratum included), outw from 8 sign/magnitude patterns; built in 76 s
(seconds-scale, exp-038b untouched). **Counterexamples (W ≥ 3, par = 0,
trip = 0): 0.** Signature table: (0,0,0)×1, (2,0,0)×8, **(3,0,1)×8,
(4,0,1)×1**, (4,1,1)×30, (5,1,2)×9, (5,2,2)×21, (6,2,2)×16, (6,2,3)×4,
(6,2,5)×1, (6,3,2)×1, (6,3,3)×8, (6,3,4)×5, (6,4,3)×3, (7,4,4)×26,
(8,6,6)×7, (8,7,6)×1. Every par=0 net at W ≥ 3 has trip ≥ 1 — the bend/corner
triple is the universal closing mechanism, exactly as the draft claims.
Combined with the banked 46/46 + 28/28: **224/224, no falsification.**
Machinery exceptions (see (v)) were recorded, not silently dropped.

## (v) §8 caveats — completeness check (remit v)

The draft's five caveats are accurate as far as they go. Additions:

1. **NEW CAVEAT (machinery-assert stratum).** Census-architecture nets exist
   on which `reps.build` RAISES: `assert tb["f_B"] == len(comps)` fails
   (reps.py:268–269). Machine exhibit M1: W2 rows (1,−1)/(1,1), b1 = (0,0),
   b2 = (1,−1), outw = (1,−1) — a MISALIGNED coincident equal-form axisY
   pair with antiparallel outw — "AssertionError: f_B 7 != pieces 8". (The
   aligned twin M1b, outw = (1,1), builds fine: W=5 par=1 trip=2.) The
   wall set is UNDEFINED on this stratum, so the theorem's quantifier
   ("every net whose wall set has W ≥ 3") silently excludes it; the earlier
   40-net probe's exception handler shows the stratum is not just my
   construction. Results-layer duty: state the theorem over nets where
   build() returns, and flag the assert stratum (or resolve it) — it is a
   live trap for the exp-038b landing claims.
2. **NEW CAVEAT (regime A/B split).** Any results-layer text derived from
   §5's firing lemmas must replace "coincident" by the equal-forms vs
   proportional-forms split (firing iff class outw-sum ≠ 0 vs never), per
   the machine falsifications M4/P1a; the "fired ⟹ not coincident"
   inference is invalid as stated.
3. Minor: §0's certified-box citation should read tropics.py:277–330 (the
   M0 loop extends past line 316); §5's L-FIRE prose must not be carried
   into any reuse at face value (mechanism wrong at c ≠ 0, escape
   incomplete in both directions) even though its conclusion survived all
   224 nets.

## Bottom line for the exp-038b adjudication

**Theorem NOT FALSIFIED** — 0 counterexamples in 224 machine-checked nets
(150 fresh here, all strata incl. c=0 and b1 ≠ 0), and every hand-corrected
closure of the §6/§7/§10 trees lands non-simple. **But the draft is NOT
verbatim-promotion-ready:** §5's AXIS/D-FIRE and L-FIRE prose is
machine-falsified at the mechanism level (M4, P1a fire coincident lines;
P2a exhibits a non-coincident silence channel; one-side pairs are
impossible at c ≠ 0), the "fired ⟹ not coincident" inference used in
§6(c)/§7 is invalid, and a machinery-assert stratum (M1) with undefined
wall sets is unlisted in §8. None of these gaps currently propagates to a
false conclusion — each is rescued by CONCENTRATION triples, parallel
pairs, or the W ≥ 5 theorem — but the rescues must be written INTO the
draft before the results layer may cite the proof (as opposed to the
224/224 empirical law, which stands on its own).

---

## Re-check pass (post-repair) — λ80, 2026-11-21, commit 06428a8

Re-checked ONLY the changed parts (§5 rewrite, §6(a)/(b)/(c) and §7 repair
notes, §8 caveats 3/6/7, §0 citation fixes, §9 quantifier). Fresh
seconds-scale probe: `lambda80-recheck-probe.py` (this directory, run
2 s wall; exp-038b PID 4429 untouched). Verdicts per remit item:

**(i) Regime-split statement — CONFIRMED (one factual correction elsewhere,
see (iv)).** Exact against the machinery: dedup is by literal (r,bb)
equality (reps.py:113–115); combo cells enumerate over the DEDUPED distinct
list (tropics.py:113–118), bits per unit via rd[j] (tropics.py:106–112);
the (a)-event pair differs in exactly one deduped combo bit (reps.py:185–187)
and its term difference is (Σ_{j in class} outw_j)·form (reps.py:191–195
with tropics.py:121–135) — so regime A fires iff class outw-sum ≠ 0,
EXACTLY as repaired. In regime B (proportional-distinct, λ ≠ 1) I verified
the combo-space structure for BOTH λ signs: for λ > 0 the mixed-bit cells
are empty; for λ < 0 the (1,0)/(0,1) cells are the two sides of the common
line but differ in BOTH bits — no Hamming-1 pair in either case, never
fires. Machine: C1 (rows (1,1)/(2,2), b2 (−2,−4), outw (1,1)) → walls
exactly {L_0, L_1} — the coincident axisX/axisY/D classes (all regime B)
are silent despite NON-cancelling outw, cleanly separating the regimes.
(First-pass exhibits P1a/M4 already cover the regime-A fires side.)

**(ii)(a) Partial-column-sum law — CONFIRMED.** The repaired statement
(draft lines 126–135, 156–159) matches my derivation verbatim, including
the point that every cross-parent difference is a t_i-multiple from
active-both units (one-side impossible at c ≠ 0) and the exact silence
criterion (zero partial sums on EVERY constant-activity in-box segment).
The ⟸ direction needs full-dim adjacent cells on the segment: on a
constant-activity segment all bits are fixed with consistent signs, so a
neighborhood of the segment interior satisfies them — cells exist, dim-1
adjacency across L_i holds. The ⟹ direction: an adjacent pair's shared
segment cannot straddle an activity-flip point (transversality, w ≠ 0),
so every firing pair lives on a constant-activity segment. Exact.

**(ii)(b) Single-crossing corollary — CONFIRMED (stress-tested, no break).**
Each step verified: the crossing of L_i's in-box segment is at
t_other = −c/w_other and is simultaneously the axis and diagonal crossing
(BEND identity — machine C4: D_j ∩ L_0 ≡ axisY_j intercept, 20/20 random
exact checks); unit j's active-both status along the strip flips exactly
there (masked form w_other·t_other + c); for a single (non-coincident)
crossing the other unit's threshold differs, so the adjacent segments'
active sets differ by j alone; the partial sums then differ by
outw_j·W2[j][i] ≠ 0 (all entries nonzero) — one is nonzero; both segments
are in-box with positive length since M = 2 + M0 + M2 > M0 ≥ |t*|
STRICTLY (tropics.py:320–327). Edge cases checked: the crossing cannot
land on the strip boundary (t* > 0 strictly at c ≠ 0), cannot coincide
with any other structure except the other unit's bend (coincident case,
excluded), cannot sit at the box edge (strict margin ≥ 2 minus other
intersections, and in any case both adjacent segments only need positive
length, which M0 < M guarantees). Stress probes C3a (c = −1000, crossing
at box scale) and C3b (w1 = 1/1000) — L_0 fires in both, W=5 non-simple.
Unbroken.

**(ii)(c) ALIGNMENT absorption at c ≠ 0 — CONFIRMED with machine exhibits.**
Derivation: for coincident in-region crossings (common t* > 0), MISALIGNED
(w1-signs opposed) makes BOTH adjacent segments singly-active with partial
sums outw_j·w0_j resp. outw_k·w0_k — both nonzero — fires regardless of
column sums; ALIGNED collapses to one both-active segment whose partial
sum IS the full column sum. So alignment carries no independent content
at c ≠ 0. Machine: C5 (aligned, rows (1,1)/(2,3), b2 (−1,−3), outw (2,−1):
regime-B coincident axisY at t1 = 1, raw w0-column sum 0) → L_0 SILENT,
walls {L_1, axisX_0, D_0, axisX_1, D_1} W=5 par=1 trip=2; C6 (misaligned
twin, rows (1,−1)/(2,3), b2 (1,−3), SAME raw column sum 0) → L_0 FIRES,
W=5 par=1 trip=2. The pair cleanly falsifies any residual need for the
old qualifier at c ≠ 0. No counterexample to absorption found.

**(ii)(d) Crossing-free silence channel — CONFIRMED.** Exact
characterization: per strip, the active set is constant (no thresholds
in-strip) and silence requires it to be ∅ or both-with-column-sum-0
(a single always-active unit fires via its own nonzero column).
Draft lines 151–159 state this correctly; P2a/P2b/M3 (first pass) remain
the machine exhibits.

**(iii) Use-site repair notes.**
- **§6(a) note — CONFIRMED.** Both rescues are valid in that wall set
  ({L_0, L_1, D_j} contains L_0, so a fired regime-A coincident axisX gives
  the parallel pair; and CONCENTRATION + L_1 ∈ walls gives the bend
  triple). Sharper than the note: in the D_k ≡ D_j regime-A sub-branch
  the rows are EQUAL, so the axis class and the D class share the SAME
  class sum — either both fire (axis present → parallel pair, W ≥ 4) or
  both are silent (contradicts D_j ∈ walls). No branch evades.
- **§6(b) note — CONFIRMED as to the contrapositive; main text GAP
  (wording-level, closure intact).** The note correctly upgrades
  "L_0 absent ⟹ no crossing" to a theorem (single crossings fire;
  silence admits only coincident cancelled crossings or none). But the
  main text's next step — "If it is axisY_j: its curve crosses L_0
  in-box ⟹ L_0 fires — contradiction" — is still written as if ANY
  crossing fires; the coincident-cancelled sub-case is not handled in
  place. I hand-verified the closure through the coincidence web:
  regime A (equal axisY forms): class sum ≠ 0 → axisY fires → 4th wall
  or parallel pair with L_1 ∈ walls; class sum 0 → outw antiparallel →
  L_0-silence column condition forces w0_j = w0_k → rows equal → D forms
  equal with class sum 0 → D's silent, contradicting D_0, D_1 ∈ walls.
  Regime B (proportional axisY): axisX-silence for W = 3 forces
  t0*-coincidence, whose column condition forces w0-proportionality with
  the SAME λ → rows proportional → D_0 ∥ D_1 (parallel pair) or D's
  regime-B silent. Every branch closes. Machine support: the C5 family
  (the regime-B coincident-axisY escape realized) lands at W=5 — the
  in-region axisX's fire as 4th/5th walls exactly as the web predicts;
  C7 shows the axisX-coincidence variant at W=6. The W=3 set
  {L_1, D_0, D_1} was never reached. RECOMMEND: fold this sub-case into
  the §6(b) text.
- **§6(c) note — CONFIRMED for the axisX_k sub-branch; axisY_k sub-branch
  GAP (pre-existing garble, closure hand-verified).** The repaired
  axisX_k branch is correct (fired regime-A coincident axisX + equal
  forms → CONCENTRATION triple (axisX, L_1, D_k) at the common bend;
  D_k ∈ walls by the case hypothesis). The axisY_k sub-branch retains
  the garbled fragment "but neither L_0 nor..." and its closure now runs
  through the corrected web: L_0 ∉ walls (case hypothesis) + axisY_j
  in-region ⟹ coincident-cancelled crossing; regime A + class sum 0 →
  column condition → rows equal → D class sum 0 → D_k silent
  (contradiction); regime B → axisX-silence forces t0*-coincidence with
  matching λ → rows proportional → D's parallel or silent
  (contradiction). Closes in all branches; the text should be rewritten.
- **§7 note — CONFIRMED for F1/F1′; Case 5 body text GAP (text-level).**
  C7 machine-exhibits the note's rescue exactly: rows (1,1)/(1,2),
  b2 (−2,−2), outw (2,−1) — fired regime-A coincident axisX with
  w1-column sum 0 → **L_1 SILENT** (so F1's literal "a fired axisX_j
  makes L_1 fire" is falsified in this sub-case) AND the
  (axisX, D_0, D_1) CONCENTRATION triple at the common bend (2,0)
  present (W=6 par=2 trip=3, non-simple) — the note's either/or reading
  ("rescued per §5 ... so the forcing fact stands") is the correct one
  and should perhaps be stated as "the forcing CONCLUSION stands".
  However, Case 5's body text still contains the INVALID inline
  inference "that one FIRED (it is in S), so no coincidence is available"
  — un-repaired in place; the §7 note covers it ("λ80 hand-checked every
  ... Case-5 use"), and my re-check confirms the closure (fired
  regime-A coincident partner → equal forms → CONCENTRATION triple with
  D_0, D_1 ∈ S at the common bend; regime-B partner → same triple via
  line coincidence). RECOMMEND: edit the Case 5 sentence.

**(iv) §9 quantifier and §8 caveat 6.**
- **§9 — CONFIRMED.** "Quantified over nets on which reps.build returns"
  is the right fix and matches my recommendation; the parenthetical
  correctly points at caveat 6.
- **Caveat 6 — numbers CONFIRMED, characterization GAP (one factual
  correction, and it originates in MY first-pass report).** C9 reproduces
  both exhibits verbatim (M1: AssertionError "f_B 7 != pieces 8";
  M1b: W=5 par=1 trip=2). But "MISALIGNED coincident EQUAL-FORM axisY
  pair" is WRONG: M1's axisY forms are (0,−1,1) vs (0,1,−1) —
  proportional with λ = −1, i.e. REGIME B (C2 form-dump: both forms in
  the (0,1)-parent distinct list, no dedup). My first report introduced
  this mislabel; the first hand copied it faithfully. Correction: M1 is
  a misaligned coincident REGIME-B (antiparallel, λ = −1) axisY pair.
  Bonus observation for the landing: this pins WHERE the f_B/pieces
  divergence lives — at λ < 0 the two regime-B cells (1,0)/(0,1) are the
  two sides of the common line with EQUAL weighted terms exactly when
  outw_0 = λ·outw_1 (M1: 1 = (−1)·(−1) ✓), so reps.build GLUES them
  (reps.py:205–206) while the machinery's own cell count does not —
  the assert stratum is (at least) the regime-B-λ<0 term-equal gluing
  divergence. Not fully diagnosed here (out of remit), but the stratum
  characterization should say regime B, not regime A.

**Re-check bottom line:** the §5 repair is exact against the machinery and
machine-confirmed in both regimes and both escape channels; the use-site
notes close every branch I could attack (C5/C6/C7/C8 all land non-simple,
never a simple W ≥ 3). Remaining items are WORDING-LEVEL and listed above:
(1) §6(b) main text's axisY_j step needs the coincident-cancelled
sub-case folded in; (2) §6(c)'s axisY_k sub-branch garble; (3) §7 Case 5's
inline "no coincidence is available" sentence; (4) caveat 6's
"equal-form" → "regime B (λ = −1)". None affects any closure; no
counterexample found in either pass (224 + 10 fresh probe nets).
Theorem status after re-check: STANDS; draft one wording-pass away from
promotion-ready, in my judgment.

---

## Pass 3 (wording-pass confirmation) — λ80, 2026-11-21, commit 353b015

Verified the four wording-pass edits against MY OWN re-check closure webs,
reading only the edited passages. No new machinery claims introduced, so no
new probes were needed (all folded claims are already machine-backed by
this session's C1–C9 runs; exp-038b PID 4429 untouched).

**Edit 1 — §6(b) main text (draft lines 193–206): FAITHFUL.** The axisY_j
step now correctly reads "L_0 fires UNLESS the crossing is
coincident-cancelled (the only crossing-escape, §5)" and folds the web
verbatim and completely: regime A, class sum ≠ 0 ⟹ axisY fires ⟹ 4th wall
or parallel pair with L_1 ∈ walls; regime A, class sum 0 ⟹ outw
antiparallel ⟹ L_0-silence column condition forces w0_j = w0_k ⟹ rows
equal ⟹ D forms equal with class sum 0 ⟹ D's silent, contradicting
D_0, D_1 ∈ walls; regime B ⟹ axisX-silence forces t0*-coincidence with
same-λ w0-proportionality ⟹ rows proportional ⟹ D's parallel or
regime-B silent. This is exactly the re-check derivation, both class-sum
sub-branches included. No weakening.

**Edit 2 — §6(c) axisY_k sub-branch (draft lines 219–226): FAITHFUL, one
non-blocking residual clause.** The garble is gone; the folded web (L_0 ∉
walls + coincident-cancelled crossing; regime A class sum 0 ⟹ equal rows
⟹ D class sum 0 ⟹ D_k silent, contradiction; regime B ⟹ matching-λ
t0*-coincidence ⟹ rows proportional ⟹ D's parallel or silent) matches my
re-check derivation. ONE clause of my web is left IMPLICIT rather than
stated: the regime-A coincident axisY pair with class sum ≠ 0 (the pair
FIRES ⟹ 4th wall, or axisY ∥ L_1 parallel pair with L_1 ∈ walls). The text
jumps from "coincident-cancelled" into the class-sum-0 web; a strict reader
could ask where the firing sub-case went. It closes by the tree's own
standard count idiom ("fires ⟹ W ≥ 4 (contradiction)", stated twice in
this very case at lines 214 and 227), and my re-check hand-verified it —
so no closure is weakened — but the clause should ideally be named in
place. NON-BLOCKING.

**Edit 3 — §7 F1/F1′ and Case 5 (draft lines 265–269, 311–319): FAITHFUL.**
The F1 bracket quotes C7 with the exact first-hand numbers (fired regime-A
coincident axisX, w1-column sum 0 ⟹ L_1 SILENT, falsifying F1's literal
wording; (axisX, D_0, D_1) triple present; W=6 par=2 trip=3) and adopts
the recommended "forcing CONCLUSION stands" phrasing; F1′ carries the
mirrored caveat. Case 5's bracket repairs the invalid inline "FIRED ⟹ no
coincidence is available" with the correct regime-A reading (equal forms
⟹ same mixed-sign status ⟹ D_k in-region ⟹ (axis, D_j, D_k) concurrent at
the common bend, both D's ∈ S by Case 5's S) plus the regime-B line-
coincidence route — exactly my hand-verified pair of sub-branches. No
misquotation.

**Edit 4 — §8 caveat 6 (draft lines 380–399): FAITHFUL.** Corrected to
REGIME B (antiparallel proportional forms, λ = −1, forms
(0,−1,1)/(0,1,−1), both in the (0,1)-parent distinct list, no dedup), with
the mislabel correctly attributed (my first-pass report, copied here,
corrected in my re-check via C2) and my bonus gluing characterization
verbatim: at λ < 0 the two regime-B cells are the two sides of the common
line with equal weighted terms exactly when outw_0 = λ·outw_1 (M1:
1 = (−1)·(−1)), so reps.build glues them (reps.py:205–206) while the
machinery's own cell count does not. The §9 build-returns quantifier
cross-reference stands.

**Residual items (both non-blocking, for the record):**
1. §6(c): name the regime-A class-sum-≠0 sub-branch in place (one clause).
2. Carried unchanged from previous passes: the machinery-assert stratum
   remains OPEN at the machinery level (build() raises; wall set undefined)
   — correctly quantified around in §9 and flagged in caveat 6, but the
   f_B/pieces divergence itself is diagnosed only to the
   regime-B-λ<0-term-equal-gluing level and is a separate machinery item,
   not a draft item.

**VERDICT: PROMOTION-READY** — all four edits faithfully encode the
verified closure webs; no gap introduced, no closure weakened, no
misquotation; the single residual §6(c) clause is non-blocking (closed by
the case's own stated idiom and by this session's hand check). Cumulative
adversarial record: 234 exact-arithmetic nets, 0 counterexamples;
machine exhibits cited in the draft (M4, P1a, P2a, C5, C6, C7, M1/M1b,
R1–R4) all reproduce from this session's first-hand runs.
