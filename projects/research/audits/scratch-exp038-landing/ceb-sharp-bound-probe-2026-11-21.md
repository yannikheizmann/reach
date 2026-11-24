# CE-B sharp-bound probe: certified-box semantics, W>=3 conjecture, and four degeneracy channels

**Date:** 2026-11-21 (grind-window, while exp-038b runs; seconds-scale, sanctioned)
**Files:** `ceb-sharp-bound-probe-2026-11-21.py` (self-contained, seed 20261121), `ceb-sharp-bound-probe-output.txt` (canonical run)
**Status:** probe evidence + in-session case analysis. Sharpens `ceb-nonsimplicity-THEOREM.md` (W>=5 PROVEN). The new W>=3 claim below is a CONJECTURE with a complete b1=0 case analysis and 46/46+28 empirical support — NOT yet a proof (b1!=0 lemma gaps listed).

## 1. Load-bearing discovery: the certified box admits no zero-line hiding (b1 = 0)

`tropics.certified_box` returns M = 2 + M0 + M2, where M0 covers all pairwise
line intersections and M2 all axis intercepts of the collected lines —
including each unit's own masked-form zero lines. Consequence at b1 = 0:

- A unit's axis-parent zero line at x0* = -b2j/W2j0 with |x0*| = |b2j|/|W2j0|
  is ALWAYS in-box (M >= 2 + |x0*| > |x0*|) and in-region (x0* > 0 exactly
  when it would be a wall). Pushing b2j outward grows M with it: the
  "far-corner window" (diagonal in-box, axis lines out) DOES NOT EXIST.
- The diagonal (1,1)-form zero line ALWAYS crosses the (1,1)-region in-box
  whenever the unit is inactive at P (same-sign rows), and for mixed-sign
  rows whenever c != 0.

This falsified the in-session W=3-simple construction attempt (C1:
activator + "diagonal-only" unit): the machine returned W=5 with par=2,
trip=2 — the same-sign inactive unit's FULL 3-wall bundle {axisX, axisY, D}
plus both level-1 walls. Prediction pinned before the run; machine verdict
recorded; theory updated. Two-hands discipline held.

## 2. Per-unit wall bundles at b1 = 0 (verified: T1–T6)

For a live unit j (nonzero W2 row entries, outw_j != 0), with c = b2j:

| row sign pattern | c > 0 | c < 0 |
|---|---|---|
| same-sign | 0 walls (always-active; activates BOTH level-1 walls) | 3 walls {axisX, axisY, D} (activates both) |
| mixed-sign, axisX-side | — | 2 walls {axisX, D} (activates y only) |
| mixed-sign, axisY-side | 2 walls {axisY, D} (activates both) | — |

NEVER exactly 1 wall at b1 = 0. Level-1 activation lemma (b1 = 0): the
level-1 i-wall fires iff some unit is active on both sides of the line
somewhere in-box. Bend lemma: a unit's axis wall meets its own diagonal ON
the level-1 line (continuity), and that level-1 line is itself a wall by
the activation lemma — giving a concurrent triple at every in-region bend.

## 3. Targeted construction tests (all predictions confirmed)

- **T1** (both units always-active): W=2, walls exactly {x=0, y=0},
  par=trip=0 — **the first exhibited SIMPLE arrangement realized by the
  architecture** (trivially simple: 2 non-parallel lines).
- **T2** (mixed (1,-1)c=-3 + dead (-1,-1)c=-3): W=3 {y, axisX, D}, par=0,
  trip=1 — the bend triple at (3,0). W=3 is REALIZABLE but non-simple.
- **T3** (T2 with b1=(1,-2)): W=3 again, bend triple at (2,2) on the
  shifted y-wall — bundles persist at b1 != 0.
- **T4** (mixed + always-active): W=4 {x, y, axisX, D}, par=1 (x ∥ axisX),
  trip=1. W=4 realizable, non-simple.
- **T5** (mixed+mixed cross): W=6 par=2 trip=2 — EXACTLY the census W=6
  signature {x, y, axisX_A, D_A, axisY_B, D_B}.
- **T6** (same-sign + same-sign): W=8 par=6 trip=6 — the census W=8-type
  wall set {x, y, axisX_A, axisY_A, D_A, axisX_B, axisY_B, D_B}.

## 4. Construction search (40 nets, W2 entries ±{1,2}, b1 ∈ {0,±1,±2}, b2 ∈ [-4,4] incl. 0, outw (1,1)/(1,-1))

**Aggregate law held 40/40: no simple arrangement at W >= 3.**
Signature table (see output file): W ∈ {1,2,3,4,5,6,7} all realized;
W=3 always (3,0,1); W=4 always (4,1,1); W=7 (7,4,4).

### FALSIFIED sub-laws (recorded as prominently as the tallies)

1. **"W=1 is not realizable" — FALSIFIED (net 21).** W=1 via **outw-column
   cancellation**: outw=(1,-1), both W2 x0-columns equal 2. Level-1 i-wall
   gradient change is the outw-weighted column sum
   Σ_j outw_j·W2[j][i]; net 21: x-column sum 0 (x-wall never fires), y-column
   sum (0,1) (y-wall fires). W=1 is trivially simple — does not affect the
   W>=3 claim, but the activation lemma must carry the column-sum condition.
2. **"per-unit counts ∈ {0,2,3} for b2j≠0" — FALSIFIED at b1≠0 (net 0,
   count 1).** Two channels, both characterized:
   - **Region-gap hiding:** the axisX zero x0=-3 sits left of the shifted
     region boundary x0=1 (level-1 line moved by b1) — in-box, out-of-region.
   - **Coincident-line drop-out:** unit 0's axisY zero x1=2 coincides
     exactly with unit 1's axisY zero (b2 proportional to the y-column);
     the combo flips two bits at once, the Hamming-1 (a)-event never fires,
     and the coincident line never enters the wall set. Pieces still split;
     the pattern-table injectivity assert holds, so the region rep stays
     self-consistent — but W undercounts geometric kink lines in this
     codimension-2 degenerate case. (Generic nets — and all 28 census nets —
     avoid it.)
   - b2=0 degenerate nets (12, 35) also show count-1: the known λ76-B
     stratum (diagonal through P); flagged, excluded from the generic law.

## 5. Sharp bound — statement and status

**CONJECTURE (sharp bound):** every census-architecture net realizing
W >= 3 walls has a non-simple arrangement. Equivalently: the architecture
realizes NO simple arrangement type on >= 3 elements. Realizable simple
types: W=0 (f constant/affine), W=2 ({x,y}; T1), W=1 (single level-1 wall;
net 21). W=3 is realizable only with the bend triple (T2/T3 + 5/5 search).

Evidence: 46/46 probe nets (incl. all four degeneracy channels) + 28/28
census nets (banked: all non-simple, W ∈ {4,5,6,8}).

Proof status:
- W >= 5: **PROVEN** (`ceb-nonsimplicity-THEOREM.md`), unaffected by all
  four channels (wall set dedupes coincident lines, so same-class walls
  are parallel-distinct).
- W = 4, b1 = 0: complete case analysis (bundle table + activation/bend
  lemmas kill every parallel-free case; all realizable W=4 sets carry
  x ∥ axisX).
- W = 3, b1 = 0: complete ({y, axisX, D} bend triple / symmetric; {x,y,D}
  needs a diagonal-only unit — impossible at b1=0).
- OPEN proof gap (b1 ≠ 0): the activation lemma needs the column-sum
  condition; the bundle table needs the region-gap and coincident-line
  channels; each channel is now identified and empirically characterized,
  but the combined case analysis is not written. No counterexample found.

## 6. Instrument-design note

The probe validated the two-hands design again: two pinned predictions
(far-corner window, W=1 impossibility) were falsified by the machinery and
resolved by two new semantics discoveries (certified-box growth;
column cancellation). The chirotope counter stayed exact-arithmetic
throughout; no port bugs (verbatim import chain, no reimplementation).

## 7. Nearest-works check (per GOAL §29, for the eventual promotion decision)

No new literature search was run for the sharp-bound conjecture itself
(b1≠0 proof incomplete); the CE-B nearest-works table in
`creative-embryos-2026-11-21.md` (oriented matroid realization literature)
remains the comparand set for the W>=5 theorem. A fresh scan is REQUIRED
before any H01x promotion of the sharp bound — queued for the landing
window alongside the other CE-B first-hand §29 spot-checks.
