# The W >= 3 sharp non-simplicity theorem — FIRST-HAND PROOF DRAFT

**Date:** 2026-11-21 (grind-window, no compute beyond the 300/300 exact
insurance checks). **Status: PROOF DRAFT.** First-hand derivation against
the VERBATIM machinery semantics. Per the two-hands regime this is
PROVISIONAL until an adversarial second-hand verification pass lands
(queue for post-landing adjudication; do NOT state as proven in the
results layer yet). Upgrades `ceb-sharp-bound-probe-2026-11-21.md`
(CONJECTURE) — the empirical support there (46/46 + 28/28) stands
unchanged; this draft supplies the missing b1 != 0 case analysis.

## 0. Scope and standing assumptions

Census architecture: n1 = n2 = 2, W1 = I, outb = 0, all W2 entries
nonzero, all outw entries nonzero. **Excluded stratum: b2[j] = 0 for some
live j** (the λ76-B zero-parameter pocket; the probe empirically flagged
nets 12/35 there). All statements at ARBITRARY b1 (including b1 = 0).

Verbatim semantics (cited):
- Masked forms, tropics.py lines 64–90: `z_j|s(x) = sum_{s_i=1}
  W2[j][i]*(x_i + b1[i]) + b2[j]` (W1 = I). The raw level-2 input
  `u_j(x) = sum_i W2[j][i]*relu(x_i + b1[i]) + b2[j]` is a single
  continuous piecewise-affine function; on parent region s it equals
  z_j|s. Hence each unit's zero set {u_j = 0} is a continuous polygonal
  curve, bent transversally on the level-1 lines L_i = {x_i + b1[i] = 0}
  (transversal because W2[j][i] != 0).
- Wall events, reps.py lines 181–208 [λ80 fix: (a)-event 181–195,
  (b)-event 197–208]: (a) same-parent cells differing in
  exactly one combo bit, adjacent (`e4.dim2d(ca.cons + cb.cons)` in
  (1,2)), with different terms -> the differing form's zero line is a
  wall; (b) cross-parent Hamming-1 state pairs, adjacent cells with
  different terms -> the level-1 line is a wall. Walls are canonical
  deduped lines (sets).
- Certified box, tropics.py lines 277–330 [λ80 fix: the M0 loop
  extends to 326; M assembled at 327]: M = 2 + M0 + M2 with M0 the
  max |coordinate| over pairwise intersections of ALL collected lines
  (level-1 lines and every live unit's nonzero masked-form zero lines)
  and M2 the max axis intercept. **Consequence used repeatedly: the
  intersection of any unit zero line with any level-1 line is IN-BOX**
  (both lines are collected; M0 covers the intersection coordinates).

Notation: for unit j with (w0, w1) = W2[j], c = b2[j], t_i = x_i + b1[i]:
- axisX_j line: w0*t0 + c = 0 (the (1,0)-form's zero; vertical);
  x0*-position t0* = -c/w0. In-region (in the (1,0)-region t0 > 0) iff
  sign(c) != sign(w0). Same for axisY_j (t1* = -c/w1).
- D_j line: w0*t0 + w1*t1 + c = 0 (the (1,1)-form's zero).
- "In-region segment" of a line: its zero segment inside a parent region
  AND inside the certified box.

## 1. Lemma BEND (proved; 300/300 exact check)

axisX_j and D_j meet at t1 = 0 exactly: substituting the axisX equation
into D_j's leaves w1*t1 = 0. So the bend point B_j = (t0* = -c/w0,
t1 = 0) lies ON L_1, in-box (certified box). Mirror: axisY_j meets D_j on
L_0 at (-t0 = 0-, t1*). [Algebraic identity; the continuity of u_j makes
the zero curve genuinely bend there.]

## 2. Lemma CONCENTRATION (proved; 300/300)

If t0*_0 = t0*_1 (the two units' axisX zero lines coincide as lines:
requires c_0/w0_0 = c_1/w0_1), then B_0 = B_1 =: B and BOTH D_0 and D_1
pass through B ∈ L_1. Mirror for coincident axisY's on L_0. (Net 0's
dropped coincident axisY pair concentrates both diagonals on L_0.)

## 3. Lemma D-SIGN (proved for c != 0; 300/300)

The diagonal D_j crosses the (1,1)-region (t0, t1 > 0, in-box) only if
sign(c) differs from sign(w0) OR from sign(w1) — i.e. at least one of
axisX_j, axisY_j is in-region. Proof: the diagonal's crossings with L_0
and L_1 sit at t1† = -c/w1 and t0‡ = -c/w0; a crossing is in-region iff
the corresponding -c/w_i > 0. If both are <= 0 then sign(c) = sign(w0) =
sign(w1): then z_j|(1,1) = w0 t0 + w1 t1 + c has constant sign > 0 on the
open quadrant (same-sign row, c matching) — no crossing at all. Mixed
rows: exactly one crossing in-region; same-sign rows with c opposite:
both. **So a diagonal-contributing unit always has an in-region axis
zero — at every b1. The far-corner window is empty at every b1.**

## 4. Connectivity (observed from continuity of u_j)

The zero curve is one connected polygonal line: (1,0)-segment — bend on
L_1 — (1,1)-segment — bend on L_0 — (0,1)-segment (whenever the
respective segments are in-region). Hence: axisX_j in-region ⟹ the bend
B_j exists in-box ⟹ D_j has an in-region segment starting at B_j (the
curve continues transversally into t1 > 0 with t0 = t0* > 0). Same for
every adjacent region pair. In-region axis ⟺ in-region diagonal
(LOCAL, at the bend).

## 5. Wall-firing lemmas (machinery event layer) — REPAIRED 2026-11-21
[Second hand λ80 machine-falsified the original prose at the mechanism
level (M4/P1a/P2a; report: ceb-sharp-bound-VERIFICATION-lambda80.md,
commit 7c8fe09) while confirming every case closure (224/224). This is
the regime-corrected rewrite, first-hand; original text in git history.
Re-check by λ80 (same sessionID) pending.]

**Coincidence regime split (NEW — replaces "coincident ⟹ both drop").**
Two wall-line coincidence regimes with OPPOSITE firing behavior:
- **Regime A (EQUAL masked forms — identical (r, bb)):**
  distinct_live_forms DEDUPS the pair to ONE combo bit (reps.py:113–115);
  a Hamming-1 pair across the common line EXISTS in combo space; the
  term difference is (Σ_{j in class} outw_j)·form — the line FIRES iff
  the CLASS OUTW-SUM ≠ 0. Machine: M4 — coincident equal-form axisY
  pair FIRED (W=7 par=4 trip=7); P1a — coincident equal-form axisX
  FIRED (W=5 par=1 trip=2). With class sum 0 the line is SILENT (P2a,
  M2: coincident equal-form axisX, antiparallel outw — axis absent) —
  so TERM COMPENSATION CAN kill a coincident wall (regime A only).
- **Regime B (proportional-DISTINCT forms, λ ≠ 1, same zero line):**
  both forms stay distinct; both bits flip together at every crossing —
  no Hamming-1 pair — NEVER fires. (The original "both drop" sentence
  is true ONLY here. Net 0's axisY pair is regime A with class sum 0.)

**Lemma AXIS/D-FIRE (corrected).** An in-region axis or diagonal zero
segment fires iff (regime A) its class outw-sum ≠ 0, (regime B) never.
A FIRED axis may therefore be COINCIDENT (regime A, sum ≠ 0) — the
inference "fired ⟹ not coincident" (used at F1/F1′/§6(c)/§7 Case 5) is
INVALID as stated. Use-site repair (λ80 hand-checked per site,
machine-backed): a fired coincident axis puts one wall at the common
zero line; CONCENTRATION places both units' D's through the common
bend B; if any D fires, (axis, D_0, D_1) is a TRIPLE at B — non-simple;
the axis is parallel to the same-class level-1 line (axisX ∥ L_0), so
if that level-1 line is also a wall, a PARALLEL PAIR — non-simple; if
neither applies, the case trees proceed with the axis counted once —
no branch evades (regime-A coincidence additionally requires EQUAL
axis forms: same w_i and same c, hence the same mixed-sign status and
in-region D — §6(a)'s closure argument, machine M2).

**Lemma L-FIRE (corrected, c ≠ 0 regime).** At c_j ≠ 0 one-side-active
cross-parent pairs are IMPOSSIBLE — the original mechanism was wrong: a
one-side pair shares a positive-length segment of L_i on which the
masked form must vanish identically; in the s_other = 1 strip the form
has a nonzero t_other-coefficient, in the s_other = 0 strip it is the
CONSTANT c_j ≠ 0 — neither vanishes on a segment. The REAL firing law
(λ80 verbatim re-derivation): every cross-parent term difference on a
constant-activity segment is a t_i-multiple from active-both units, so
**L_i fires ⟺ some constant-activity in-box segment of L_i has nonzero
PARTIAL column sum Σ_{j active on segment} outw_j·W2[j][i].**
Corollaries (first-hand derivations from the law, flagged for re-check):
- **Single crossings have NO escape:** a crossing of L_i's in-box
  segment by unit j's curve is at the bend point t_other = −c/w_other
  (BEND identity — axis and diagonal segments meet L_i at the same
  point); unit j's bit along L_i flips exactly there, so the adjacent
  constant-activity segments' active sets differ by j alone and their
  partial sums differ by the nonzero outw_j·W2[j][i] — one is nonzero —
  L_i FIRES (both segments are in-box by the no-hiding law).
- **The only crossing-escape is CONCENTRATION-CANCELLATION:** crossings
  that COINCIDE (both units flip at the same point) with total column
  sum 0 over the flipping set, AND zero partial sums on every other
  constant-activity segment. Machine: R2 — walls exactly {D_0, D_1},
  W=2. The ALIGNED refinement of the original text is ABSORBED here at
  c ≠ 0 (alignment carries real content only in the c = 0 stratum,
  §10.3 — there the one-side channel is real via zero-form exclusion).
- **A CROSSING-FREE silence channel exists** (the original "only
  escape" was FALSE): both units active-everywhere on a strip with
  column sum 0 — machine P2a: walls exactly {L_1, D_0, D_1}, L_0
  silent with NO coincidence, closing non-simple via the §6(b)
  CONCENTRATION triple. Related: P2b → W=1 {L_1}; M3 → W=0.
Corrected general law: L_i silent ⟺ zero partial sums on EVERY
constant-activity segment — which at c ≠ 0 forces that no single
unit's curve crosses L_i in-box (only coincident crossings with
cancelled column sums, or none at all, are compatible with silence).

## 6. Case analysis: no parallel-free W = 3

Parallel-free W = 3 wall sets: {X, Y, D} or {X, D_0, D_1} or
{Y, D_0, D_1}, X ∈ {L_0, axisX_0, axisX_1}, Y ∈ {L_1, axisY_0, axisY_1},
D ∈ {D_0, D_1}.

(a) **{L_0, L_1, D_j}:** D_j in-region ⟹ (D-SIGN) unit j has an in-region
axis, say axisX_j (mirror for axisY_j). If it fires (AXIS-FIRE, not
coincident): axisX_j ∈ walls — but axisX_j ∥ L_0 — the wall set would
contain a parallel pair, contradicting parallel-freeness; so within a
PARALLEL-FREE wall set, axisX_j did not fire ⟹ coincident with axisX_k
(k = other unit) ⟹ (CONCENTRATION) D_j and D_k both pass through
B ∈ L_1. D_k in-region (Connectivity from in-region axisX_k) ⟹ D_k fires
unless D_k ≡ D_j; if D_k fires the wall set has ≥ 4 elements
(contradiction with W = 3); if D_k ≡ D_j then both (1,1)-forms coincide,
both bits flip together across the common line, and D_j drops too
(D-FIRE coincidence) — contradiction with D_j ∈ walls. **Case impossible.**
[2026-11-21 repair note: "D_k ≡ D_j ⟹ both drop" is correct only in
regime B (proportional-distinct); in regime A (equal forms) the class
sum governs — if it fires, the wall is present and the case is the
regime-A rescue of §5 (triple at the common point with any fired D, or
parallel pair with L_0); if silent, the case closes as written. No
branch evades — λ80 hand-checked.]

(b) **{L_1, D_0, D_1} (L_0 absent):** L_0 absent ⟹ (L-FIRE
contrapositive) NO unit's zero curve crosses L_0's in-box segment.
[2026-11-21 repair note: under the corrected §5 law this contrapositive
is now a THEOREM at c ≠ 0 — single crossings cannot be silent; silence
allows only coincident cancelled crossings or none. The original
one-side mechanism was wrong; the conclusion is unchanged. P2a machine-
confirms the crossing-free silence channel lands exactly here and
closes via the triple below.] D_j
in-region ⟹ in-region axis (D-SIGN). If it is axisY_j: its curve crosses
L_0 in-box at the bend (BEND, certified box) ⟹ L_0 fires UNLESS the
crossing is coincident-cancelled (the only crossing-escape, §5).
[2026-11-21 wording pass, λ80-recheck closure web folded in:] the
coincident-cancelled sub-case closes as follows. Regime A (equal
axisY forms): class sum ≠ 0 ⟹ the coincident axisY FIRES ⟹ 4th wall
or parallel pair with L_1 ∈ walls; class sum 0 ⟹ outw antiparallel ⟹
the L_0-silence column condition forces w0_j = w0_k ⟹ rows equal ⟹
the D forms are equal with class sum 0 ⟹ the D's are SILENT —
contradicting D_0, D_1 ∈ walls. Regime B (proportional axisY): the
axisX-silence (needed for W = 3) forces t0*-coincidence, whose
column condition forces w0-proportionality with the SAME λ ⟹ rows
proportional ⟹ D_0 ∥ D_1 (parallel pair) or the D's are regime-B
silent. Every branch contradicts the wall set — so the in-region axis
is axisX_j: fires ⟹ W ≥ 4 (contradiction); coincident ⟹ CONCENTRATION: D_0, D_1
concurrent with... both through B ∈ L_1 — and L_1 ∈ walls — **TRIPLE
(L_1, D_0, D_1)** — non-simple. **Case closed: non-simple.** Mirror for
{L_0, D_0, D_1}.

(c) **{X, Y, D} with an axis wall, e.g. {axisX_j, L_1, D_j}:** BEND
triple (axisX_j, D_j, L_1) at B_j. {axisX_j, L_1, D_k}, k != j: D_k ⟹
unit k has an in-region axis (D-SIGN); axisX_k fires ⟹ W ≥ 4
(contradiction) or coincident with axisX_j — handled by the repair
note below (fired regime-A coincident axisX pair ⟹ equal forms ⟹
CONCENTRATION triple (axisX, L_1, D_k) at the common bend with
D_k ∈ walls by the case hypothesis). So unit k's in-region
axis is axisY_k: fires ⟹ W ≥ 4; coincident with axisY_j (if in-region)
⟹ [2026-11-21 wording pass, λ80-recheck closure web:] L_0 ∉ walls
(case hypothesis) + axisY_j in-region ⟹ the crossing is
coincident-cancelled; regime A with class sum ≠ 0 ⟹ the coincident
axisY pair FIRES ⟹ 4th wall, or axisY ∥ L_1 with L_1 ∈ walls ⟹
PARALLEL PAIR — non-simple either way; regime A with class sum 0 ⟹ the column condition
forces equal rows ⟹ the D class sum is 0 too ⟹ D_k SILENT —
contradiction with D_k ∈ walls; regime B ⟹ the axisX-silence (needed
for W = 3) forces t0*-coincidence with matching λ ⟹ rows proportional
⟹ D's parallel or regime-B silent — contradiction. If
axisY_j not in-region, axisY_k has no coincidence partner and must fire
⟹ W ≥ 4. Every branch contradicts W = 3.
[2026-11-21 repair note: "axisX_j FIRED ⟹ not coincident" is INVALID —
a fired axis can be coincident (regime A, class sum ≠ 0). The repaired
branch: coincident fired axisX pair ⟹ equal axisX forms ⟹ equal c and
w0 ⟹ unit k has the same mixed-sign status ⟹ D_k in-region ⟹ D_k fires
or coincides with D_j; either way (axisX, D_j[, D_k]) sits concurrent at
the common bend B (CONCENTRATION triple) — or the axisX is parallel to
L_0 which fires by the crossing (L-FIRE) — non-simple regardless.
λ80 hand-checked.] {axisX_j, axisY_k, D_l}: any
axis wall's curve crosses the perpendicular level-1 line in-box
(BEND/certified box) ⟹ that level-1 line fires (L-FIRE; the
concentration-cancellation escape needs the OTHER unit's same-class axis
coincident — a fired coincident axis is handled by the regime-A rescue:
triple at the common bend or parallel pair) ⟹
W ≥ 4. **Impossible.**

(d) **Concentration-cancellation reaches only W = 2:** in the escape
configuration of L-FIRE (coincident axisX bends on L_1 + cancelled
w1-column), the axisX's both drop, L_1 does not fire, and for L_0 to
stay absent both axisY's must be out-of-region (sign analysis: mixed
rows with sign(c) = sign(w1)), which also kills all activity near L_0
— the wall set is exactly {D_0, D_1}: W = 2. No W = 3 set is reachable
through the escape.

**Conclusion: every realizable parallel-free wall set of size 3 carries a
concurrent triple (or is non-realizable). W = 3 ⟹ non-simple.**

## 7. W = 4 (full case tree, first-hand, 2026-11-21 later same day)

A parallel-free 4-element wall set must take exactly one wall from each
class: S = {X, Y, D_0, D_1}, X ∈ {L_0, axisX_0, axisX_1},
Y ∈ {L_1, axisY_0, axisY_1} — 9 assignments. Both diagonals are in S,
and walls only contain fired lines. Forcing facts: (F1) a fired axisX_j
makes L_1 fire (L-FIRE; the concentration-cancellation escape needs
axisX_j coincident — a fired coincident axisX is regime A and is
rescued per §5: CONCENTRATION triple at the common bend with the D's,
or parallel pair axisX ∥ L_0 if L_0 ∈ S — either way non-simple.
[2026-11-21 wording pass: C7 machine-exhibits the sub-case where the
fired regime-A coincident axisX has w1-column sum 0 — L_1 is then
SILENT, falsifying F1's literal wording — but the (axisX, D_0, D_1)
triple at the common bend is present (W=6 par=2 trip=3). The forcing
CONCLUSION (no branch evades non-simplicity) stands]); (F1') fired
axisY_k ⟹ L_0 fires (same caveat, mirrored). (F2) D_j fired ⟹ unit j has an in-region axis
(D-SIGN); that axis either fires (adding a wall beyond S — so the true
wall set has ≥ 5 elements, and W ≥ 5 is PROVEN non-simple: the
configuration is then not a W = 4 counterexample) or is
coincidence-dropped.
[2026-11-21 repair note: "fired ⟹ not coincident" (F1/F1') is INVALID
as stated — a fired axis may be regime-A coincident. λ80 hand-checked
every F1/F1'/Case-5 use under the regime split: each branch lands in a
CONCENTRATION triple, a parallel pair, or W ≥ 5. The regime-A
coincidence forces equal axis forms (same w_i, same c) hence equal
mixed-sign status, so the partner's D is in-region too — Case 1's
closure argument applies.]

**Case 1 — S = {L_0, L_1, D_0, D_1}:** unit 0's in-region axis (F2),
say axisX_0 (mirror: axisY_0): it cannot fire (5th wall), so axisX_0 is
coincident with axisX_1 ⟹ (CONCENTRATION) D_0 and D_1 both pass through
B ∈ L_1, and L_1 ∈ S — TRIPLE (L_1, D_0, D_1). If instead both units
carry BOTH axes in-region with both pairs coincident: axisX-coincidence
gives c_0/w0_0 = c_1/w0_1 and axisY-coincidence c_0/w1_0 = c_1/w1_1;
dividing, w1_0/w0_0 = w1_1/w0_1 — rows proportional — D_0 ∥ D_1 —
PARALLEL PAIR inside S. Unit 1's in-region axis closes symmetrically.
**Non-simple.**

**Case 2 — X = axisX_j fired, Y = L_1:** unit j's diagonal D_j ∈ S, and
BEND puts axisX_j ∩ D_j on L_1 ∈ S — TRIPLE (axisX_j, D_j, L_1), lines
pairwise distinct (nonzero W2 entries). **Non-simple.**

**Case 3 — X = L_0, Y = axisY_k fired:** mirror of Case 2 — BEND triple
(L_0, axisY_k, D_k). **Non-simple.**

**Case 4 — X = axisX_j fired, Y = axisY_k fired, j ≠ k:** (F1) L_1
fires — a 5th wall — the true wall set has ≥ 5 elements: not a W = 4
counterexample (W ≥ 5 ⟹ PROVEN non-simple). (If additionally (F1')
fires L_0 too, same conclusion.)

**Case 5 — X = axisX_j fired, Y = axisY_j fired (same unit j):** the
other unit k's D_k ∈ S ⟹ (F2) unit k has an in-region axis; its
coincidence partner would be unit j's same-class axis — but that one
FIRED (it is in S), so no coincidence is available — the axis fires —
5th wall — not W = 4. (If unit k's in-region axis is the OTHER class,
same argument with (F1).)
[2026-11-21 wording pass: the inline "FIRED ⟹ no coincidence is
available" inference is INVALID — a fired axis can be regime-A
coincident (C7 machine-exhibits exactly this at W=6). The repaired
reading: if unit k's in-region axis is regime-A coincident with unit
j's FIRED same-class axis, the equal-forms condition gives unit k the
same mixed-sign status, D_k ∈ S is in-region, and the (axis, D_j, D_k)
walls sit CONCURRENT at the common bend — a CONCENTRATION TRIPLE,
non-simple; regime-B coincidence gives the same triple via line
coincidence. λ80 hand-verified both sub-branches.]

**Conclusion: no parallel-free 4-element wall set is realizable as the
complete wall set without carrying a triple or a parallel pair;
configurations that evade the 4-element hypothesis force W ≥ 5, which
is PROVEN non-simple. W = 4 ⟹ non-simple.**

VALIDATION (machine, same day): Case 2's set was HAND-CONSTRUCTED and
CONFIRMED verbatim — b1 = 0, W2 rows (1,2)/(-1,1), b2 = (-4,-2),
outw = (1,1): walls exactly {axisX_0: t0=4, L_1: t1=0, D_0: t0+2t1=4,
D_1: -t0+t1=2}, W = 4, par = 0, trip = 1 — the BEND triple
(axisX_0, D_0, L_1) at (4,0), with L_0 absent via the ALIGNED
coincidence escape (unit 1's axisY coincident with unit 0's, both
w1 > 0, w0-column sum 1-1 = 0). This exhibits the (4,0,1) signature the
40-net search never sampled, and validates the tree's realizability
claims for the triple-carrying cases.

## 7bis. Assembly

W ≥ 5: PROVEN (parallelism-class pigeonhole, ceb-nonsimplicity-THEOREM).
W = 4: §7 (full tree). W = 3: §6 (full tree). Together: **every
realizable wall arrangement with W ≥ 3 is non-simple**, at every b1.
Simple realizable types: W ∈ {0, 1, 2}
(§8.5/§9: {L_0, L_1} exhibited T1; {D_0, D_1} exhibited via
concentration-cancellation; W = 1 via column cancellation, net 21).
[The original assembly excluded the c = 0 stratum; §10 (below) closes
it, making the bound stratUM-free for the full census architecture.]

## 8. Honest caveats (for the verification pass)

1. c = 0 stratum: EXCLUDED in §§6–7 as written; CLOSED in §10 (the
   extension below was verified after the main trees — the verifier
   should recheck §10's firing claims with the same care).
2. Cell-adjacency claims use `e4.dim2d(cons-union) in (1,2)`; the
   one-side-pair existence near bends needs the (1,1)-side cells on both
   sides of D_j along L_i to have positive-length L_i-fronts — true when
   D_j's in-region segment has positive length (transversality, w != 0).
3. The L-FIRE one-side coefficient argument assumes the OTHER unit's
   contribution on the pair is either absent (inactive-both), a t_i
   multiple (active-both), or its full form (one-side) — the three-cell
   adjacency patterns near a bend should be double-checked against
   subset_cells' exact cell/chirotope conventions.
   [2026-11-21: SUPERSEDED by the §5 repair — the one-side mechanism is
   impossible at c ≠ 0 (λ80 machine-falsified); the corrected law is the
   partial-column-sum criterion. Retained for the record.]
4. The (0,0)-parent constant forms (r = (0,0), bb = c) add no walls and
   no combo bits when c != 0 (excluded from distinct forms only when
   bb = 0 — the c = 0 stratum again).
5. Empirical anchor: all 46 probe nets + 28 census nets agree with the
   lemma predictions (signature table in the sharp-bound probe output).
   RESOLVED same day (was: "one of the three search (2,0,0) nets should
   be the concentration-cancellation configuration" — WRONG: all three
   are {L_0, L_1}-type, two in the c = 0 stratum, one clean
   antiparallel-cancellation). The concentration-cancellation W = 2
   configuration was then HAND-CONSTRUCTED and CONFIRMED against the
   machinery verbatim: b1 = 0, W2 rows (1,-1)/(2,-1), b2 = (-2,-4),
   outw = (1,-1) — walls exactly {D_0: t0-t1=2, D_1: 2t0-t1=4}, both
   through the common bend (2,0), 3 pieces. L-FIRE's escape channel and
   CONCENTRATION are both machine-validated. This also shows the
   coincidence channel exists at b1 = 0 (the 40-net search simply never
   sampled the codimension-2 coincidence).
6. NEW (λ80, 2026-11-21): MACHINERY-ASSERT STRATUM. Census-architecture
   nets exist on which `reps.build` RAISES: `assert tb["f_B"] ==
   len(comps)` (reps.py:268–269). Machine exhibit M1: W2 rows
   (1,−1)/(1,1), b1 = (0,0), b2 = (1,−1), outw = (1,−1) — a MISALIGNED
   coincident REGIME-B axisY pair (antiparallel proportional forms,
   λ = −1; NOT equal-form — the "equal-form" label in λ80's first-pass
   report and copied here initially was WRONG, corrected in the λ80
   re-check pass via C2 form-dump: forms (0,−1,1)/(0,1,−1), both in the
   (0,1)-parent distinct list, no dedup) —
   "AssertionError: f_B 7 != pieces 8" (the aligned twin M1b, outw
   (1,1), builds fine: W=5 par=1 trip=2). λ80's bonus characterization:
   at λ < 0 the two regime-B cells are the two sides of the common line
   with EQUAL weighted terms exactly when outw_0 = λ·outw_1 (M1:
   1 = (−1)·(−1) ✓), so reps.build GLUES them (reps.py:205–206) while
   the machinery's own cell count does not — the assert stratum is (at
   least) the regime-B-λ<0 term-equal gluing divergence. The wall set
   is UNDEFINED on this stratum: the theorem's quantifier is over nets
   where build() RETURNS, and the results layer MUST flag this (live
   trap for the exp-038b landing claims — the census's 28 nets all
   build, but the stratum is nonempty in the architecture).
7. NEW (λ80, 2026-11-21): REGIME-SPLIT CARRY RULE. Any results-layer
   text derived from §5 must use the equal-forms vs proportional-forms
   split (fires iff class outw-sum ≠ 0 vs never) — "fired ⟹ not
   coincident" is invalid as stated. The pre-repair §5 mechanism (one-
   side pairs at c ≠ 0) must not be reused at face value; the c ≠ 0
   firing law is the PARTIAL-COLUMN-SUM criterion. Citation fixes:
   certified_box is tropics.py:277–330 (M0 loop 320–326, M assembled
   327); the (a)-event is reps.py:181–195, the (b)-event 197–208.

## 9. Statement (as it would enter the results layer AFTER verification)

**THEOREM (draft).** In the census architecture (FULL scope — no b2
exclusion, per §10; quantified over nets on which `reps.build` returns
— the nonempty machinery-assert stratum of §8 caveat 6 has undefined
wall sets), every net whose wall set has W >= 3 walls has a
non-simple arrangement.
Realizable simple types are exactly W ∈ {0, 1, 2} (W = 2: {L_0, L_1} —
exhibited; W = 2: {D_0, D_1} via concentration-cancellation; W = 1 via
column cancellation — net 21). The architecture realizes NO simple
arrangement type on >= 3 elements.

## 10. The c = 0 stratum (b2[j] = 0) — extension, 2026-11-21 same day

The sharp bound extends to the excluded stratum, making it STRATUM-FREE
for the full census architecture. Structure of a c_j = 0 unit:

- **Axis degeneration:** axisX_j's equation w0*t0 + c = 0 becomes t0 = 0
  — the axis zero COINCIDES with the level-1 line L_0 (mirror: axisY_j
  ≡ L_1). These are boundary-degenerate: within the open (1,0)-region the
  form has constant sign, so NO axis walls ever fire from a c = 0 unit.
- **Corner diagonal:** D_j is w0*t0 + w1*t1 = 0 — through the corner
  P' = (-b10, -b11) (the b2-zero identity). In-region in the (1,1)-
  quadrant iff the row is MIXED-sign; then the zero curve crosses BOTH
  L_0 and L_1 transversally AT P' (in-box: M0 covers P').

Firing analysis:
1. **One c = 0 unit (mixed row) + any c != 0 partner:** the curve
   crosses L_0 and L_1 at P'; the escape partner would need its own
   curve through P', impossible at c != 0 (D_k misses P'; axes sit at
   t* != 0). One-side pairs near P' are uncancelable (the partner's
   bits are constant there). So BOTH level-1 walls fire, and the
   in-region D_j gives the CORNER TRIPLE (L_0, L_1, D_j) at P'.
   Machine-confirmed verbatim (spot-check A): rows (1,-1)/(-1,-1),
   b2 = (0,-3) -> walls exactly {L_0, L_1, D_0}, W=3, par=0, trip=1.
2. **Same-sign c = 0 unit:** no in-region D (constant sign in the
   quadrant). POSITIVE rows: the masked forms are positive in the three
   nonzero-mask regions — the unit is an ACTIVATOR (fires both level-1
   walls; columns outw_j*W2[j][i] != 0 generically) — my "structurally
   inert" prediction was WRONG here and the machine said so (spot-check
   B: rows (1,1)/(-1,-1), b2 = (0,-3) -> walls {L_0, L_1}, W=2 —
   recorded as a falsified prediction; the correction: only NEGATIVE
   same-sign rows are inert/dead). Either way the unit itself
   contributes no walls beyond the level-1 pair: with an inert or
   activator c = 0 unit, W >= 3 requires the partner's walls, which
   close by the §6/§7 trees (BEND triples on the partner's bends — its
   forced level-1 walls are present).
3. **Both c = 0:** both diagonals pass through P'. If any level-1 wall
   fires (escape needs aligned crossings at P' + BOTH column sums zero
   — configurable but then, as in §6(d), the only remaining walls are
   the D's): with a fired level-1 wall and >= 1 in-region fired D, the
   CONCENTRATION triple (L_i, D_0, D_1) sits at P'. If no level-1 wall
   fires, the wall set is a subset of {D_0, D_1}: W <= 2. No c = 0
   stratum configuration reaches a parallel-free W >= 3.

**CONCLUSION (§10): the c = 0 stratum obeys W >= 3 ⟹ non-simple. The
sharp bound now covers the FULL census architecture with no b2
exclusion.** One falsified prediction (spot-check B) recorded; the
theorem statement is unaffected — the correction only refines which
W = 2 sets are realizable ({L_0, L_1} also via positive same-sign c = 0
activators).
