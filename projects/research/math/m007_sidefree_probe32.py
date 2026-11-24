#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe32.py — PROBE 32 (REGISTERED 2026-11-19, pre-run;
the static count audit recomputed every loop size from the code at
code-write time; the design draft §5 COUNTS note is date-superseded
by the counts below — P32-2/P32-3 match the plan exactly, P32-1 and
P32-4 register richer decompositions of the same planned faces).
Second hands: E49 launched and returned NO TEXT (the fourth silent
death, recorded); the main-agent fallback e49_recompute v3 ALL PASS
859/859 (the e48 pattern — the fallback IS the second hand).

THE (r2) ALL-LEAVES-KEPT-MIN-≤0 UNIT ((λ31), addendum 22): the LAST
OPEN T1-assembly residue ((r1) CLOSED (λ29); (r3) CLOSED (λ30)):
in the T1-assembly route (iii) — a box-wall-hosted k = 1 child C
with V = t_C(θ₀) = 0, quiet on a demanded side σ — the leaf
trichotomy PRESUMES a leaf with β* > 0 to bite on; if EVERY leaf
had kept-min ≤ 0 no leaf could W-jump and the route would supply
NOTHING ((λ24) Part D, unexamined).

THE ANSWER (the design draft §0, twice-hand + the fallback): the
configuration is UNREALIZABLE (Q1′ cited k≤1 trichotomy: V = 0
alive ⟹ dim R_C(θ₀) = 0 — the single attainer point p*; Q2 cited
β* dichotomy with the dated (V0)-note: kept-at-C entries ≥ 0 at
p* ⟹ β* > 0 for in-region leaves, β* < 0 outside, β* = 0 NEVER;
Q3 NEW: the kept-min attainer entry e_b has nonzero restricted
slope ⟹ the boundary-pin leaf {e_N, e_C, e_b} is automatically
GENUINE with β* > 0 — a β*>0 active-pin leaf ALWAYS EXISTS), and
the route is COMPLETED by the HOSTED EXCLUSION PORT (the (λ26)
Part B step-(4) exclusion ported to hosted parents: the
stay-hosted lemma's matrix-entry extension + the finite-exception
refinement + the pinch-pair squeeze ⟹ route (iii) CLOSED in
scope). The D7-{B,F} c₀=0 all-quiet chain (Specimen A, (λ30)) is
NOT claimed as the (r2) resolution — it is the registered
quiet-flip INSTANCE; the closure is UNREALIZABILITY + that
instance.

THIS PROBE registers the machine faces of the closure:

P32-1 [112] THE Q1′ θ₀ CENSUS + the D8 contrast arm: every
      registered alive-at-θ₀ V = 0 hosted child, fresh-recomputed
      and tied to the frozen anchors: {B,F} at D4/D6/D7 × 4 c₀:
      margin == anchor [12] ∧ dim == anchor [12] (the trichotomy's
      dim-0 arm) ∧ dropped == {x3+2} [12] ∧ region == (0,0) (the
      single attainer interval) [12] ∧ the Q3-preparation faces at
      p* = 0: the actives {A, x1+2, x2+2} all vanish [12] ∧ G == 2
      [12] ∧ the A-slope == 2 [12]; {B,G} at D4/D6 × 4 c₀: margin
      == anchor [8] ∧ dim == anchor [8]; the D8-{A,E1} CONTRAST:
      V == 1 ∧ dim == 1 at 4 c₀ (the trichotomy's other arm) [8]
      ∧ dropped == {B, x1+2, x2+2} [4].
P32-2 [118] THE THIRD-PIN LEAF CENSUS (the Q2/Q3 evidence): at
      the {B,F} θ₀ node the census is (fam, c₀)-free; the FULL
      census registered at (D4, c₀=0): 8 pin verdicts (A/x1p/x2p
      genuine in-region β* = 2 — the threefold Q3 actives; G/x3m
      no-solve; x3p degenerate — machine-tied to the parent's θ₀
      node; x1m/x2m genuine OUTSIDE β* ∈ {−4, −8} — design-catch
      #24: at the x2m pin point (−6,2,−2) the KEPT entry A = −8
      binds) [8] + 5 genuine × (point [5], in-region [5], kept
      list [5], β* [5], dichotomy [5]) + the active-slope census
      (∇A·d, ∇x1p·d, ∇x2p·d ≠ 0 along the θ₀ slice direction —
      the Q3 slope law) [3] + the x3p machine-tie (margin == 0 [1]
      ∧ dim == 0 [1]); the D8-{A,E1} census at c₀=0: 8 verdicts
      (F/x3p genuine β* = 2; G genuine β* = 2; x3m genuine
      outside β* = −2; B/x2p degenerate — machine-tied; x1m/x2m
      no-solve) [8] + 4 genuine × 5 [20] + slopes (F/G/x3p vs the
      edge direction) [3] + the B/x2p machine-ties (margin == 1 ∧
      dim == 1 each — the (λ30) fallback convention) [4]; the β*
      c₀/family confirmation at 3 fams × c₀ ∈ {2,−1,−2} × 5
      genuine pins [45].
P32-3 [38] THE ALL-≤0 ABSENCE COMPOSITE (Q3): per {B,F} (fam, c₀)
      [12]: no alive genuine leaf with β* ≤ 0 ∧ the dichotomy
      (β* > 0 ⟺ in-region; in ⟺ dim 0; outside ⟺ dim None); the
      β* ≠ 0 law per (fam, c₀) [12]; the D8 composite at 4 c₀ [4]
      + β* ≠ 0 [4]; the outside-dead dims (x1m/x2m at the 3 full
      censuses) [6].
P32-4 [389] THE QUIET-FLIP + DEPTH-2 FIRING COMPOSITE: (a) the
      D4-{B,F} c₀=0 chain in full: parent/leaf margins+dims tied
      to the frozen p22 rows (NFM_TAB/NFDIM via the mirror law L1
      (λ27) — the c₀=0 row is L1-sanctioned; LFM_TAB/LFDIM — the
      leaf is the SAME node, pin-set-determined) [20]; up: m ==
      t²/3 [2] ∧ |m/t| == t/3 (the quiet flag, second-order) [2]
      ∧ dim == 1 (the flip) [2] ∧ m1 == t²/2 [2] ∧ W ratio > 2
      [2]; down: m1 == t < 0 [2] ∧ leaf dim None [2]; the (λ27)
      registered ratio tuple (5, 9, 63/8, 15/4) [4]. (b) the
      D6-{B,F} c₀ ∈ {2,0} chains: ties vs BFM6/BFD6/LFM6/LFD6
      [40]; up: m == (1+c₀)t²/3 [4] ∧ |m/t| == (1+c₀)|t|/3 [4] ∧
      dim == 1 [4] ∧ m1 == (1+c₀)t²/2 [4] ∧ W ratio > 2 [4];
      down: m1 == t < 0 [4] ∧ dim None [4]. (c) the D6-{B,F}
      c₀=−1 chain: parent ties (up FROZEN m ≡ 0; down the box
      exit) [10] + leaf ties [10]; up: m1 == t ∧ dim == 0 ∧ W
      ratio > 2 (the firing-not-demanded W-jump) [2]; down: m1 ==
      t < 0 [2] ∧ dim None [2]. (d) the D6-{B,G} contrast: c₀ ∈
      {2,0}: ties vs BGM6/BGD6/LGM6/LGD6 [40] + the both-sided
      TSNZ chains (m == (1+c₀)t²/3 [8] ∧ dim == 1 [8] ∧ m1 ==
      (1+c₀)t²/2 [8] ∧ W ratio > 2 [8]); c₀=−1: parent FROZEN
      ties [10] + leaf ties [10] + the SMOOTH rows (m1 == 2−2t up
      [2], m1 == 2+t down [2], ratios ∈ [1,2] at TSNZ [4]). (e)
      the D7 c₀-map: parent/leaf ties vs the probe-30 rows at 4
      c₀ [80]; the parent first-order closed forms (c₀=2 up
      m == 2t/3 [2]; c₀=−1 down m == c₀t/3 [2]; c₀=−2 down [2];
      c₀=0 m ≡ 0 [5]); the child closed form m1 == min(2−t,
      c₀t/2, 4−c₀t/2, 4) (the c₀t = 0 terms drop) at the 16 t≠0
      cells [16]; the c₀=0 ALL-QUIET-CHAIN composite (parent
      frozen ∧ leaf smooth swallow-quiet ∧ no node fires — the
      registered quiet-flip instance) [1]. (f) THE P4 CENSUS over
      the 8 (r2) cells × 2 sides: the pre-registered leaf
      verdicts (W / quiet / death, the swallow sense) row-checked
      [16]; the pre-registered parent side-flags (FLIP dim 0→1 /
      EXIT 0→None / FROZEN 0→0) row-checked [16]; the P4
      implication (leaf quiet ⟹ parent non-flip) [16]; the
      census composite (no counterexample; the quiet cells under
      frozen parents) [1].

Total pre-registered checks: 657. [Static audit: every block
count above was recomputed from the written loops at code-write
time — the probe-29/30/31 process observation applied.]

CONVENTIONS (verbatim from probes 26–31): drop iff grad ≡ 0 ∧
const ≡ 0 on the per-t slice (value-based at k=0); walk-node LP
domain = slice ∩ box; constant wall < 0 ⟹ None; lo > hi ⟹ None;
k=0: NO domain kill; region (dims) = LP domain ∩ {matrix ≥ 0};
k=0 dim: any kept entry < 0 ⟹ None; k=1 margin = max over the
REGION of kept-min (candidates = the region ends + all in-region
pairwise crossings — PROVED (λ22)); empty region ⟹ None (the
dated (λ29) clarification); firing verdicts from the exact closed
forms (the (λ27) convention — the ratio grid is corroboration
only); wall labels '4-x*' hold the value 2−x_* (the historic M007
naming, verified against the registered leaf values); the p22
import ties only cells where the probe-22-era and probe-26+-era
margin conventions COINCIDE (the θ₀ cells: both give 0/0; the (a)
c₀=0 rows: the tabulated cells are region-nonempty or
domain-empty for both) — the dated convention note in the design
draft §6.

HONEST SCOPE (the design draft §3.5): this probe machine-registers
the (r2) closure's faces: the θ₀ census (Q1′ cited), the third-pin
census + the β* dichotomy + the β*≠0 law (Q2 cited with the dated
(V0)-note), the all-≤0 absence composite (Q3), the (r2) cell
chains + the P4 census. The laws Q1′/Q2 are CITED; Q3 and the
hosted exclusion port are hand-PROVED in addendum 22 (elementary);
the machine registers their FACES. The D7-{B,F} c₀=0 chain is the
registered quiet-flip INSTANCE, not the (r2) resolution. NO claim
about the rest of the D4/D6/D7/D8 walk trees beyond the studied
nodes; no general claim beyond the registered class.
"""

import os
import sys
import importlib.util
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(2), F(0), F(-1), F(-2))

# the frozen probe-22 tables (cited; keys are Fractions)
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "p22mod", os.path.join(HERE, "m007_sidefree_probe22.py"))
p22 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p22)

# ------------------------------------------------------------------
# engines (the probe-26..31 architecture, verbatim)
# ------------------------------------------------------------------

def ev(coeffs, const, p):
    s = const
    for a, x in zip(coeffs, p):
        s = s + a * x
    return s


def dropped(entry):
    _, coeffs, const = entry
    return all(a == 0 for a in coeffs) and const == 0


def solve3(rows, rhs):
    """Exact Gaussian elimination; unique solution or None."""
    M = [list(r) + [v] for r, v in zip(rows, rhs)]
    for col in range(3):
        piv = next((i for i in range(col, 3) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for i in range(3):
            if i != col and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[col])]
    return (M[0][3], M[1][3], M[2][3])


def domain(node):
    k = node['k']
    if k == 0:
        return None
    lo, hi = node['box'][0]
    for (_, coeffs, const) in node['walls']:
        if all(a == 0 for a in coeffs):
            if const < 0:
                return None
        else:
            a = coeffs[0]
            if a > 0:
                lo = max(lo, -const / a)
            else:
                hi = min(hi, -const / a)
    if lo > hi:
        return None
    return (lo, hi)


def region_interval(node):
    """k=1: the region as an exact interval (lo, hi) or None."""
    dom = domain(node)
    if dom is None:
        return None
    lo, hi = dom
    for (_, coeffs, const) in node['matrix']:
        a = coeffs[0] if coeffs else F(0)
        if a == 0:
            if const < 0:
                return None
        elif a > 0:
            lo = max(lo, -const / a)
        else:
            hi = min(hi, -const / a)
    if lo > hi:
        return None
    return (lo, hi)


def region_dim(node):
    k = node['k']
    if k == 0:
        for (_, coeffs, const) in node['entries']:
            if const < 0:
                return None
        return 0
    iv = region_interval(node)
    if iv is None:
        return None
    return 0 if iv[0] == iv[1] else 1


def margin(node):
    """k=0: the min over kept of the point values; k=1: the max
    over the REGION of kept-min (empty region ⟹ None — the dated
    (λ29) clarification)."""
    k = node['k']
    kept = [e for e in node['entries'] if not dropped(e)]
    if not kept:
        return None
    if k == 0:
        return min(ev(cf, c, ()) for (_, cf, c) in kept)
    reg = region_interval(node)
    if reg is None:
        return None
    lo, hi = reg
    cands = {lo, hi}
    for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
        if cf1[0] != cf2[0]:
            w = (c2 - c1) / (cf1[0] - cf2[0])
            if lo <= w <= hi:
                cands.add(w)
    return max(min(ev(cf, c, (w,)) for (_, cf, c) in kept)
               for w in cands)


# ------------------------------------------------------------------
# node builders (the probe-30/31 dict conventions)
# ------------------------------------------------------------------

def BF4(c0, t):
    """D4 pins {B,F}: slice x3 = t−2, x1+x2 = −4+jf (jf = t²+c₀t);
    param p = x1+2."""
    jf = t * t + c0 * t
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), jf), ('4-x2', (F(1),), 4 - jf),
               ('x3+2', (F(0),), t), ('4-x3', (F(0),), 4 - t)],
        matrix=[('A', (F(2),), -jf),
                ('G', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -jf),
                 ('G', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), jf),
                 ('4-x2', (F(1),), 4 - jf),
                 ('x3+2', (F(0),), t),
                 ('4-x3', (F(0),), 4 - t)])


def BG4(c0, t):
    """D4 pins {B,G}: slice x3 = −t, x1+x2 = −4+j (j = t(2+c₀−t));
    param p = x1+2."""
    j = t * (2 + c0 - t)
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), j), ('4-x2', (F(1),), 4 - j),
               ('x3+2', (F(0),), 2 - t), ('4-x3', (F(0),), 2 + t)],
        matrix=[('A', (F(2),), -j),
                ('F', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -j),
                 ('F', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), j),
                 ('4-x2', (F(1),), 4 - j),
                 ('x3+2', (F(0),), 2 - t),
                 ('4-x3', (F(0),), 2 + t)])


def BF6(c0, t):
    """D6 pins {B,F}: the even driver j6 = (1+c₀)t² (no x3
    coupling — the probe-29 header form); slice x3 = t−2."""
    j6 = (1 + c0) * t * t
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), j6), ('4-x2', (F(1),), 4 - j6),
               ('x3+2', (F(0),), t), ('4-x3', (F(0),), 4 - t)],
        matrix=[('A', (F(2),), -j6),
                ('G', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -j6),
                 ('G', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), j6),
                 ('4-x2', (F(1),), 4 - j6),
                 ('x3+2', (F(0),), t),
                 ('4-x3', (F(0),), 4 - t)])


def BG6(c0, t):
    """D6 pins {B,G}: slice x3 = −t; the same j6 governs both
    D6 slices."""
    j6 = (1 + c0) * t * t
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), j6), ('4-x2', (F(1),), 4 - j6),
               ('x3+2', (F(0),), 2 - t), ('4-x3', (F(0),), 2 + t)],
        matrix=[('A', (F(2),), -j6),
                ('F', (F(0),), 2 - 2 * t)],
        entries=[('A', (F(2),), -j6),
                 ('F', (F(0),), 2 - 2 * t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), j6),
                 ('4-x2', (F(1),), 4 - j6),
                 ('x3+2', (F(0),), 2 - t),
                 ('4-x3', (F(0),), 2 + t)])


def BF7(c0, t):
    """D7 pins {B,F}: slice x3 = −2, x1+x2 = −4+j (j = c₀t);
    param p = x1+2 (copied verbatim from probe 31)."""
    j = c0 * t
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(-1),), j), ('4-x2', (F(1),), 4 - j),
               ('x3+2', (F(0),), F(0)), ('4-x3', (F(0),), F(4))],
        matrix=[('A', (F(2),), -j),
                ('G', (F(0),), 2 - t)],
        entries=[('A', (F(2),), -j),
                 ('G', (F(0),), 2 - t),
                 ('x1+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)),
                 ('x2+2', (F(-1),), j),
                 ('4-x2', (F(1),), 4 - j),
                 ('x3+2', (F(0),), F(0)),
                 ('4-x3', (F(0),), F(4))])


def LEAF7(c0, t):
    """D7 pins {A,B,F}: the point (−2+c0t/2, −2+c0t/2, −2)
    (copied verbatim from probe 31)."""
    a = c0 * t / 2
    pt = (a - 2, a - 2, F(-2))
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[('G', (), 2 - t)],
        entries=[('G', (), 2 - t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), F(0)),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), F(4))])


def AE1(c0, t):
    """D8 pins {A,E1}: slice the FIXED edge x1 = x2 = −2;
    param w (copied verbatim from probe 31)."""
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(0),), F(0)), ('4-x1', (F(0),), F(4)),
               ('x2+2', (F(0),), F(0)), ('4-x2', (F(0),), F(4)),
               ('x3+2', (F(1),), F(0)), ('4-x3', (F(-1),), F(4))],
        matrix=[('B', (t,), c0 * t),
                ('F', (F(1),), -t),
                ('G', (F(-1),), 2 - t)],
        entries=[('B', (t,), c0 * t),
                 ('F', (F(1),), -t),
                 ('G', (F(-1),), 2 - t),
                 ('x1+2', (F(0),), F(0)),
                 ('4-x1', (F(0),), F(4)),
                 ('x2+2', (F(0),), F(0)),
                 ('4-x2', (F(0),), F(4)),
                 ('x3+2', (F(1),), F(0)),
                 ('4-x3', (F(-1),), F(4))])


def ABF4(c0, t):
    """D4 pins {A,B,F}: the leaf point (jf/2−2, jf/2−2, t−2)."""
    jf = t * t + c0 * t
    h = jf / 2
    return dict(
        k=0, box=[], walls=[], point=(h - 2, h - 2, t - 2),
        matrix=[('G', (), 2 - 2 * t)],
        entries=[('G', (), 2 - 2 * t),
                 ('x1+2', (), h), ('x2+2', (), h),
                 ('x3+2', (), t),
                 ('4-x1', (), 4 - h), ('4-x2', (), 4 - h),
                 ('4-x3', (), 4 - t)])


def ABG4(c0, t):
    """D4 pins {A,B,G}: the leaf point (j/2−2, j/2−2, −t)."""
    j = t * (2 + c0 - t)
    h = j / 2
    return dict(
        k=0, box=[], walls=[], point=(h - 2, h - 2, -t),
        matrix=[('F', (), 2 - 2 * t)],
        entries=[('F', (), 2 - 2 * t),
                 ('x1+2', (), h), ('x2+2', (), h),
                 ('x3+2', (), 2 - t),
                 ('4-x1', (), 4 - h), ('4-x2', (), 4 - h),
                 ('4-x3', (), 2 + t)])


def ABF6(c0, t):
    """D6 pins {A,B,F}: the leaf point (j6/2−2, j6/2−2, t−2)."""
    j6 = (1 + c0) * t * t
    h = j6 / 2
    return dict(
        k=0, box=[], walls=[], point=(h - 2, h - 2, t - 2),
        matrix=[('G', (), 2 - 2 * t)],
        entries=[('G', (), 2 - 2 * t),
                 ('x1+2', (), h), ('x2+2', (), h),
                 ('x3+2', (), t),
                 ('4-x1', (), 4 - h), ('4-x2', (), 4 - h),
                 ('4-x3', (), 4 - t)])


def ABG6(c0, t):
    """D6 pins {A,B,G}: the leaf point (j6/2−2, j6/2−2, −t)."""
    j6 = (1 + c0) * t * t
    h = j6 / 2
    return dict(
        k=0, box=[], walls=[], point=(h - 2, h - 2, -t),
        matrix=[('F', (), 2 - 2 * t)],
        entries=[('F', (), 2 - 2 * t),
                 ('x1+2', (), h), ('x2+2', (), h),
                 ('x3+2', (), 2 - t),
                 ('4-x1', (), 4 - h), ('4-x2', (), 4 - h),
                 ('4-x3', (), 2 + t)])


# ------------------------------------------------------------------
# the x-space entry maps + the pin-solve census machinery
# ------------------------------------------------------------------

def xentries(fam, c0, t):
    """name → (grad 3-tuple, const): the M007 x-space entries."""
    e = {
        'A': ((F(1), F(-1), F(0)), F(0)),
        'F': ((F(0), F(0), F(1)), 2 - t),
        'G': ((F(0), F(0), F(-1)), -t),
        'x1p': ((F(1), F(0), F(0)), F(2)),
        'x2p': ((F(0), F(1), F(0)), F(2)),
        'x3p': ((F(0), F(0), F(1)), F(2)),
        'x1m': ((F(-1), F(0), F(0)), F(2)),
        'x2m': ((F(0), F(-1), F(0)), F(2)),
        'x3m': ((F(0), F(0), F(-1)), F(2)),
    }
    if fam in ('D4', 'D8'):
        e['B'] = ((F(-1), F(-1), t), -4 + (2 + c0) * t)
    elif fam == 'D6':
        e['B'] = ((F(-1), F(-1), F(0)), -4 + (1 + c0) * t * t)
    else:  # D7
        e['B'] = ((F(-1), F(-1), F(0)), -4 + c0 * t)
        e['F'] = ((F(0), F(0), F(1)), F(2))
        e['G'] = ((F(0), F(0), F(0)), 2 - t)
    return e


def dot3(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def det3(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return (a * (e * i - f * h) - b * (d * i - f * g)
            + c * (d * h - e * g))


def xval(em, n, x):
    (g, k) = em[n]
    return dot3(g, x) + k


def pin_verdict(em, pins):
    """The 3×3 pin system: ('OK', x) | ('NOSOLVE',) | ('DEGEN',)
    — det ≠ 0 genuine; singular + inconsistent no-solve;
    singular + consistent degenerate (the (λ30) fallback class)."""
    rows = [em[n][0] for n in pins]
    rhs = [-em[n][1] for n in pins]
    if det3(rows) != 0:
        return ('OK', solve3(rows, rhs))
    M = [list(r) + [v] for r, v in zip(rows, rhs)]
    piv = 0
    for col in range(3):
        rr = next((i for i in range(piv, 3) if M[i][col] != 0), None)
        if rr is None:
            continue
        M[piv], M[rr] = M[rr], M[piv]
        pv = M[piv][col]
        M[piv] = [x / pv for x in M[piv]]
        for i in range(3):
            if i != piv and M[i][col] != 0:
                fct = M[i][col]
                M[i] = [a - fct * b
                        for a, b in zip(M[i], M[piv])]
        piv += 1
    if any(M[i][3] != 0 for i in range(piv, 3)):
        return ('NOSOLVE',)
    return ('DEGEN',)


def parent_kept(em, pins, d, q):
    """The entries kept on the parent's θ₀ slice (line-level:
    ∇·d ≠ 0 or the slice value ≠ 0)."""
    return [n for n in em
            if n not in pins
            and not (dot3(em[n][0], d) == 0
                     and xval(em, n, q) == 0)]


def census(em, pins, order, d, q):
    """The 8-pin third-pin census at the parent's θ₀ node."""
    pkept = parent_kept(em, pins, d, q)
    out = {}
    for pin in order:
        v = pin_verdict(em, (pin,) + pins)
        if v[0] != 'OK':
            out[pin] = (v[0], None, None, None, None, None)
            continue
        x = v[1]
        kept = {n: xval(em, n, x) for n in em
                if n not in (pin,) + pins
                and xval(em, n, x) != 0}
        beta = min(kept.values())
        dim = None if any(w < 0 for w in kept.values()) else 0
        inreg = all(xval(em, n, x) >= 0 for n in pkept)
        out[pin] = ('OK', x, kept, beta, dim, inreg)
    return out


PIN_ORDER_BF = ('A', 'G', 'x1p', 'x2p', 'x3p', 'x1m', 'x2m', 'x3m')
PIN_ORDER_AE = ('B', 'F', 'G', 'x3p', 'x2p', 'x1m', 'x2m', 'x3m')
GENUINE_BF = ('A', 'x1p', 'x2p', 'x1m', 'x2m')
GENUINE_AE = ('F', 'G', 'x3p', 'x3m')


def census_BF(fam, c0):
    em = xentries(fam, c0, F(0))
    d = cross3(em['B'][0], em['F'][0])
    return census(em, ('B', 'F'), PIN_ORDER_BF, d,
                  (F(-2), F(-2), F(-2)))


def census_AE(c0):
    em = xentries('D8', c0, F(0))
    d = cross3(em['A'][0], em['x1p'][0])
    return census(em, ('A', 'x1p'), PIN_ORDER_AE, d,
                  (F(-2), F(-2), F(0)))


# ------------------------------------------------------------------
# the pre-registered census expectations (twice-hand + the
# e49_recompute fallback 859/859; the design draft §2 tables T1/T2)
# ------------------------------------------------------------------

CBF_EXP = {
    'A':   ('OK', (F(-2), F(-2), F(-2)),
            {'G': F(2), 'x1m': F(4), 'x2m': F(4), 'x3m': F(4)},
            F(2), 0, True),
    'G':   ('NOSOLVE',),
    'x1p': ('OK', (F(-2), F(-2), F(-2)),
            {'G': F(2), 'x1m': F(4), 'x2m': F(4), 'x3m': F(4)},
            F(2), 0, True),
    'x2p': ('OK', (F(-2), F(-2), F(-2)),
            {'G': F(2), 'x1m': F(4), 'x2m': F(4), 'x3m': F(4)},
            F(2), 0, True),
    'x3p': ('DEGEN',),
    'x1m': ('OK', (F(2), F(-6), F(-2)),
            {'A': F(8), 'G': F(2), 'x1p': F(4), 'x2p': F(-4),
             'x2m': F(8), 'x3m': F(4)}, F(-4), None, False),
    'x2m': ('OK', (F(-6), F(2), F(-2)),
            {'A': F(-8), 'G': F(2), 'x1p': F(-4), 'x2p': F(4),
             'x1m': F(8), 'x3m': F(4)}, F(-8), None, False),
    'x3m': ('NOSOLVE',),
}

CAE_EXP = {
    'B':   ('DEGEN',),
    'F':   ('OK', (F(-2), F(-2), F(-2)),
            {'G': F(2), 'x1m': F(4), 'x2m': F(4), 'x3m': F(4)},
            F(2), 0, True),
    'G':   ('OK', (F(-2), F(-2), F(0)),
            {'F': F(2), 'x3p': F(2), 'x3m': F(2), 'x1m': F(4),
             'x2m': F(4)}, F(2), 0, True),
    'x3p': ('OK', (F(-2), F(-2), F(-2)),
            {'G': F(2), 'x1m': F(4), 'x2m': F(4), 'x3m': F(4)},
            F(2), 0, True),
    'x2p': ('DEGEN',),
    'x1m': ('NOSOLVE',),
    'x2m': ('NOSOLVE',),
    'x3m': ('OK', (F(-2), F(-2), F(2)),
            {'F': F(4), 'G': F(-2), 'x3p': F(4), 'x1m': F(4),
             'x2m': F(4)}, F(-2), None, False),
}

# ------------------------------------------------------------------
# the frozen anchor tables (cited constants — probe 29 D6,
# probe 30 D7, probe 31 D8; each verified first-hand this unit
# and machine-cross-validated by the e49 fallback 859/859)
# TS-ordered (−1/2, −1/4, 0, 1/4, 1/2)
# ------------------------------------------------------------------

BFM6 = {F(2): (None, None, 0, F(1, 16), F(1, 4)),
        F(0): (None, None, 0, F(1, 48), F(1, 12)),
        F(-1): (None, None, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
BFD6 = {F(2): (None, None, 0, 1, 1),
        F(0): (None, None, 0, 1, 1),
        F(-1): (None, None, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
LFM6 = {F(2): (F(-1, 2), F(-1, 4), 2, F(3, 32), F(3, 8)),
        F(0): (F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
        F(-1): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
        F(-2): (F(-1, 2), F(-1, 4), 2, F(-1, 32), F(-1, 8))}
LFD6 = {F(2): (None, None, 0, 0, 0),
        F(0): (None, None, 0, 0, 0),
        F(-1): (None, None, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
BGM6 = {F(2): (F(1, 4), F(1, 16), 0, F(1, 16), F(1, 4)),
        F(0): (F(1, 12), F(1, 48), 0, F(1, 48), F(1, 12)),
        F(-1): (0, 0, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
BGD6 = {F(2): (1, 1, 0, 1, 1),
        F(0): (1, 1, 0, 1, 1),
        F(-1): (0, 0, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}
LGM6 = {F(2): (F(3, 8), F(3, 32), 2, F(3, 32), F(3, 8)),
        F(0): (F(1, 8), F(1, 32), 2, F(1, 32), F(1, 8)),
        F(-1): (F(3, 2), F(7, 4), 2, F(3, 2), 1),
        F(-2): (F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))}
LGD6 = {F(2): (0, 0, 0, 0, 0),
        F(0): (0, 0, 0, 0, 0),
        F(-1): (0, 0, 0, 0, 0),
        F(-2): (None, None, 0, None, None)}

D7M = {F(2): (None, None, 0, F(1, 6), F(1, 3)),
       F(0): (0, 0, 0, 0, 0),
       F(-1): (F(1, 6), F(1, 12), 0, None, None),
       F(-2): (F(1, 3), F(1, 6), 0, None, None)}
D7D = {F(2): (None, None, 0, 1, 1),
       F(0): (0, 0, 0, 0, 0),
       F(-1): (1, 1, 0, None, None),
       F(-2): (1, 1, 0, None, None)}
D7LM = {F(2): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
        F(0): (F(5, 2), F(9, 4), 2, F(7, 4), F(3, 2)),
        F(-1): (F(1, 4), F(1, 8), 2, F(-1, 8), F(-1, 4)),
        F(-2): (F(1, 2), F(1, 4), 2, F(-1, 4), F(-1, 2))}
D7LD = {F(2): (None, None, 0, 0, 0),
        F(0): (0, 0, 0, 0, 0),
        F(-1): (0, 0, 0, None, None),
        F(-2): (0, 0, 0, None, None)}

MAR8 = {F(2): (None, None, 1, F(3, 4), F(1, 2)),
        F(0): (0, 0, 1, F(7, 20), F(1, 2)),
        F(-1): (F(1, 3), F(1, 5), 1, F(3, 20), F(1, 6)),
        F(-2): (F(2, 3), F(2, 5), 1, None, None)}
DIM8 = {F(2): (None, None, 1, 1, 1),
        F(0): (0, 0, 1, 1, 1),
        F(-1): (1, 1, 1, 1, 1),
        F(-2): (1, 1, 1, None, None)}

# the (λ27) registered leaf ratio tuple (D4-{B,F} c₀=0)
LFR_EXP = (F(5), F(9), F(63, 8), F(15, 4))

# ------------------------------------------------------------------
# the P4 census registrations (pre-registered; the swallow-sense
# leaf verdicts + the dim-based parent side-flags; derived from
# the closed forms + the frozen rows, the (λ27) convention)
# ------------------------------------------------------------------

P4_CELLS = (('D4', F(0)), ('D6', F(2)), ('D6', F(0)),
            ('D6', F(-1)), ('D7', F(2)), ('D7', F(0)),
            ('D7', F(-1)), ('D7', F(-2)))

LEAF_V = {
    ('D4', F(0), 1): 'W', ('D4', F(0), -1): 'death',
    ('D6', F(2), 1): 'W', ('D6', F(2), -1): 'death',
    ('D6', F(0), 1): 'W', ('D6', F(0), -1): 'death',
    ('D6', F(-1), 1): 'W', ('D6', F(-1), -1): 'death',
    ('D7', F(2), 1): 'W', ('D7', F(2), -1): 'death',
    ('D7', F(0), 1): 'quiet', ('D7', F(0), -1): 'quiet',
    ('D7', F(-1), 1): 'death', ('D7', F(-1), -1): 'W',
    ('D7', F(-2), 1): 'death', ('D7', F(-2), -1): 'W',
}

PAR_V = {
    ('D4', F(0), 1): 'flip', ('D4', F(0), -1): 'exit',
    ('D6', F(2), 1): 'flip', ('D6', F(2), -1): 'exit',
    ('D6', F(0), 1): 'flip', ('D6', F(0), -1): 'exit',
    ('D6', F(-1), 1): 'frozen', ('D6', F(-1), -1): 'exit',
    ('D7', F(2), 1): 'flip', ('D7', F(2), -1): 'exit',
    ('D7', F(0), 1): 'frozen', ('D7', F(0), -1): 'frozen',
    ('D7', F(-1), 1): 'exit', ('D7', F(-1), -1): 'flip',
    ('D7', F(-2), 1): 'exit', ('D7', F(-2), -1): 'flip',
}


def verdict_ok(verdict, margs, dims, side, m0):
    """The row-consistency of a pre-registered verdict (the
    closed-form verdicts checked against the machine rows —
    copied verbatim from probe 31)."""
    idx = (3, 4) if side > 0 else (0, 1)
    sd = [dims[i] for i in idx]
    sv = [margs[i] for i in idx]
    if verdict == 'death':
        return (any(d is None for d in sd)
                or any(v < 0 for v in sv))
    if verdict == 'W':
        return (m0 != 0 and None not in sd
                and all(v != m0 for v in sv)
                and max(abs(v) for v in sv) <= abs(m0))
    if verdict == 'quiet':
        return (None not in sd and all(v >= 0 for v in sv)
                and max(abs(v - m0) / abs(TS[i])
                        for i, v in zip(idx, sv)) <= 2)
    return False


def par_side_flag(pd_row, side):
    """The parent dim-based side flag: flip (dim 0→1) / exit
    (dim 0→None) / frozen (dim 0→0)."""
    idx = (3, 4) if side > 0 else (0, 1)
    sd = [pd_row[i] for i in idx]
    if any(d == 1 for d in sd):
        return 'flip'
    if all(d is None for d in sd):
        return 'exit'
    if all(d == 0 for d in sd):
        return 'frozen'
    return None


BF_BUILDERS = {'D4': BF4, 'D6': BF6, 'D7': BF7}
BG_BUILDERS = {'D4': BG4, 'D6': BG6}
LEAF_BUILDERS = {'D4': ABF4, 'D6': ABF6, 'D7': LEAF7}


def d7_leaf_closed(c0, t):
    """The D7 child closed form: m1 = min(2−t, c₀t/2, 4−c₀t/2, 4)
    — the c₀t = 0 terms drop (the x1+2/x2+2 entries vanish)."""
    cand = [2 - t, F(4)]
    if c0 * t != 0:
        cand += [c0 * t / 2, 4 - c0 * t / 2]
    return min(cand)


PASS = 0
FAIL = 0
EXPECTED = 657


def check(law, desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s %s" % (law, desc))
    else:
        FAIL += 1
        print("FAIL %s %s: expected %s got %s"
              % (law, desc, expected, got))


def entry_val(node, name, p):
    for (n, cf, c) in node['entries']:
        if n == name:
            return ev(cf, c, (p,))
    return None


def main():
    print("m007_sidefree_probe32 — the (r2) all-leaves-kept-min-≤0 "
          "unit ((λ31)): the Q1′ θ₀ census + the D8 contrast; the "
          "third-pin leaf census (the β* dichotomy + the Q3 "
          "actives); the all-≤0 absence composite; the quiet-flip + "
          "depth-2 firing chains + the P4 census — run 1 "
          "(registered 2026-11-19; second hands: E49 silent, the "
          "e49_recompute fallback 859/859)")

    # ------------------------------------------------------------
    # P32-1: the Q1′ θ₀ census + the D8 contrast [100]
    # ------------------------------------------------------------
    for fam in ('D4', 'D6', 'D7'):
        for c0 in C0S:
            node = BF_BUILDERS[fam](c0, F(0))
            if fam == 'D4':
                am = p22.NFM_TAB[c0][F(0)]
                ad = p22.NFDIM[c0][F(0)]
            elif fam == 'D6':
                am, ad = BFM6[c0][2], BFD6[c0][2]
            else:
                am, ad = D7M[c0][2], D7D[c0][2]
            m = margin(node)
            d = region_dim(node)
            check('P32-1', '{B,F} %s c0=%s θ₀ margin == anchor'
                  % (fam, c0), m == am, am, m)
            check('P32-1', '{B,F} %s c0=%s θ₀ dim == anchor (V=0 '
                  '⟹ dim 0 — Q1′)' % (fam, c0), d == ad, ad, d)
            dnames = {n for (n, cf, c) in node['entries']
                      if dropped((n, cf, c))}
            check('P32-1', '{B,F} %s c0=%s θ₀ dropped == {x3+2}'
                  % (fam, c0), dnames == {'x3+2'},
                  {'x3+2'}, dnames)
            iv = region_interval(node)
            check('P32-1', '{B,F} %s c0=%s θ₀ region == (0,0) (the '
                  'single attainer p*)' % (fam, c0),
                  iv == (F(0), F(0)), (F(0), F(0)), iv)
            vanish = all(entry_val(node, n, F(0)) == 0
                         for n in ('A', 'x1+2', 'x2+2'))
            check('P32-1', '{B,F} %s c0=%s θ₀ actives {A, x1+2, '
                  'x2+2} vanish at p* (the Q3 candidates)'
                  % (fam, c0), vanish, True, False)
            g2 = entry_val(node, 'G', F(0)) == 2
            check('P32-1', '{B,F} %s c0=%s θ₀ G == 2 at p*'
                  % (fam, c0), g2, 2, entry_val(node, 'G', F(0)))
            ac = next(cf for (n, cf, c) in node['entries']
                      if n == 'A')
            check('P32-1', '{B,F} %s c0=%s θ₀ A-slope == 2 (the Q3 '
                  'nonzero restricted slope)' % (fam, c0),
                  ac == (F(2),), (F(2),), ac)
    for fam in ('D4', 'D6'):
        for c0 in C0S:
            node = BG_BUILDERS[fam](c0, F(0))
            if fam == 'D4':
                am = p22.NGM_TAB[c0][F(0)]
                ad = p22.NGDIM[c0][F(0)]
            else:
                am, ad = BGM6[c0][2], BGD6[c0][2]
            m = margin(node)
            d = region_dim(node)
            check('P32-1', '{B,G} %s c0=%s θ₀ margin == anchor'
                  % (fam, c0), m == am, am, m)
            check('P32-1', '{B,G} %s c0=%s θ₀ dim == anchor'
                  % (fam, c0), d == ad, ad, d)
    for c0 in C0S:
        node = AE1(c0, F(0))
        m = margin(node)
        d = region_dim(node)
        check('P32-1', 'D8-{A,E1} c0=%s θ₀ V == 1 (the trichotomy '
              'contrast arm)' % c0, m == MAR8[c0][2] == 1,
              1, m)
        check('P32-1', 'D8-{A,E1} c0=%s θ₀ dim == 1' % c0,
              d == DIM8[c0][2] == 1, 1, d)
        dnames = {n for (n, cf, c) in node['entries']
                  if dropped((n, cf, c))}
        check('P32-1', 'D8-{A,E1} c0=%s θ₀ dropped == {B, x1+2, '
              'x2+2}' % c0,
              dnames == {'B', 'x1+2', 'x2+2'},
              {'B', 'x1+2', 'x2+2'}, dnames)

    # ------------------------------------------------------------
    # P32-2: the third-pin leaf census [118]
    # ------------------------------------------------------------
    # the {B,F} full census at (D4, c0=0) [38]
    cen = census_BF('D4', F(0))
    for pin in PIN_ORDER_BF:
        check('P32-2', '{B,F} (D4,0) pin %s verdict == %s'
              % (pin, CBF_EXP[pin][0]),
              cen[pin][0] == CBF_EXP[pin][0],
              CBF_EXP[pin][0], cen[pin][0])
    for pin in GENUINE_BF:
        v = cen[pin]
        e = CBF_EXP[pin]
        check('P32-2', '{B,F} (D4,0) pin %s point' % pin,
              v[1] == e[1], e[1], v[1])
        check('P32-2', '{B,F} (D4,0) pin %s in-region' % pin,
              v[5] == e[5], e[5], v[5])
        check('P32-2', '{B,F} (D4,0) pin %s kept list' % pin,
              v[2] == e[2], e[2], v[2])
        check('P32-2', '{B,F} (D4,0) pin %s β* == %s' % (pin, e[3]),
              v[3] == e[3], e[3], v[3])
        check('P32-2', '{B,F} (D4,0) pin %s dichotomy (β*>0 ⟺ '
              'in-region; β*≠0; dim 0 ⟺ in; dim None ⟺ outside)'
              % pin,
              (v[3] > 0) == v[5] and v[3] != 0
              and (v[4] == 0) == v[5]
              and (v[4] is None) == (not v[5]),
              True, False)
    em = xentries('D4', F(0), F(0))
    dbf = cross3(em['B'][0], em['F'][0])
    for pin in ('A', 'x1p', 'x2p'):
        check('P32-2', '{B,F} (D4,0) pin %s active slope ≠ 0 along '
              'the θ₀ slice (Q3)' % pin,
              dot3(em[pin][0], dbf) != 0, True, False)
    check('P32-2', '{B,F} (D4,0) pin x3p machine-tie: parent θ₀ '
          'margin == 0', margin(BF4(F(0), F(0))) == 0, 0,
          margin(BF4(F(0), F(0))))
    check('P32-2', '{B,F} (D4,0) pin x3p machine-tie: parent θ₀ '
          'dim == 0', region_dim(BF4(F(0), F(0))) == 0, 0,
          region_dim(BF4(F(0), F(0))))

    # the D8-{A,E1} census at c0=0 [35]
    cen = census_AE(F(0))
    for pin in PIN_ORDER_AE:
        check('P32-2', '{A,E1} (D8,0) pin %s verdict == %s'
              % (pin, CAE_EXP[pin][0]),
              cen[pin][0] == CAE_EXP[pin][0],
              CAE_EXP[pin][0], cen[pin][0])
    for pin in GENUINE_AE:
        v = cen[pin]
        e = CAE_EXP[pin]
        check('P32-2', '{A,E1} (D8,0) pin %s point' % pin,
              v[1] == e[1], e[1], v[1])
        check('P32-2', '{A,E1} (D8,0) pin %s in-region' % pin,
              v[5] == e[5], e[5], v[5])
        check('P32-2', '{A,E1} (D8,0) pin %s kept list' % pin,
              v[2] == e[2], e[2], v[2])
        check('P32-2', '{A,E1} (D8,0) pin %s β* == %s' % (pin, e[3]),
              v[3] == e[3], e[3], v[3])
        check('P32-2', '{A,E1} (D8,0) pin %s dichotomy' % pin,
              (v[3] > 0) == v[5] and v[3] != 0
              and (v[4] == 0) == v[5]
              and (v[4] is None) == (not v[5]),
              True, False)
    em = xentries('D8', F(0), F(0))
    dae = cross3(em['A'][0], em['x1p'][0])
    for pin in ('F', 'G', 'x3p'):
        check('P32-2', '{A,E1} (D8,0) pin %s active slope ≠ 0 along '
              'the edge' % pin, dot3(em[pin][0], dae) != 0,
              True, False)
    for pin in ('B', 'x2p'):
        check('P32-2', '{A,E1} (D8,0) pin %s machine-tie: parent '
              'θ₀ margin == 1' % pin,
              margin(AE1(F(0), F(0))) == MAR8[F(0)][2] == 1, 1,
              margin(AE1(F(0), F(0))))
        check('P32-2', '{A,E1} (D8,0) pin %s machine-tie: parent '
              'θ₀ dim == 1' % pin,
              region_dim(AE1(F(0), F(0))) == DIM8[F(0)][2] == 1,
              1, region_dim(AE1(F(0), F(0))))

    # the β* c0/family confirmation [45]
    for fam in ('D4', 'D6', 'D7'):
        for c0 in (F(2), F(-1), F(-2)):
            cen = census_BF(fam, c0)
            for pin in GENUINE_BF:
                e = CBF_EXP[pin][3]
                check('P32-2', '{B,F} (%s,%s) pin %s β* == %s '
                      '(c0/family-free census)'
                      % (fam, c0, pin, e),
                      cen[pin][3] == e, e, cen[pin][3])

    # ------------------------------------------------------------
    # P32-3: the all-≤0 absence composite [38]
    # ------------------------------------------------------------
    for fam in ('D4', 'D6', 'D7'):
        for c0 in C0S:
            cen = census_BF(fam, c0)
            ok = all((cen[p][3] > 0) == cen[p][5]
                     and cen[p][3] != 0
                     and (cen[p][4] == 0) == cen[p][5]
                     and (cen[p][4] is None) == (not cen[p][5])
                     for p in GENUINE_BF)
            check('P32-3', '{B,F} (%s,%s) composite: NO alive '
                  'genuine leaf with β* ≤ 0 (Q3) ∧ the dichotomy '
                  '∧ dim consistency' % (fam, c0), ok, True, False)
            ok = all(cen[p][3] != 0 for p in GENUINE_BF)
            check('P32-3', '{B,F} (%s,%s) β* ≠ 0 over every '
                  'censused leaf' % (fam, c0), ok, True, False)
    for c0 in C0S:
        cen = census_AE(c0)
        ok = all((cen[p][3] > 0) == cen[p][5]
                 and cen[p][3] != 0
                 and (cen[p][4] == 0) == cen[p][5]
                 and (cen[p][4] is None) == (not cen[p][5])
                 for p in GENUINE_AE)
        check('P32-3', '{A,E1} (D8,%s) composite: NO alive genuine '
              'leaf with β* ≤ 0 ∧ the dichotomy ∧ dim consistency'
              % c0, ok, True, False)
        ok = all(cen[p][3] != 0 for p in GENUINE_AE)
        check('P32-3', '{A,E1} (D8,%s) β* ≠ 0 over every censused '
              'leaf' % c0, ok, True, False)
    for fam in ('D4', 'D6', 'D7'):
        cen = census_BF(fam, F(0))
        for pin in ('x1m', 'x2m'):
            check('P32-3', '{B,F} (%s,0) outside leaf %s DEAD at θ₀ '
                  '(dim None — the k=0 kept-negative rule)'
                  % (fam, pin), cen[pin][4] is None, None,
                  cen[pin][4])

    # ------------------------------------------------------------
    # P32-4: the quiet-flip + depth-2 firing composite [389]
    # ------------------------------------------------------------
    # (a) the D4-{B,F} c0=0 chain [38]
    for i, t in enumerate(TS):
        check('P32-4a', 'D4-{B,F} (0) parent margin == NFM_TAB[0]'
              ' (t=%s, L1-sanctioned)' % t,
              margin(BF4(F(0), t)) == p22.NFM_TAB[F(0)][t],
              p22.NFM_TAB[F(0)][t], margin(BF4(F(0), t)))
        check('P32-4a', 'D4-{B,F} (0) parent dim == NFDIM[0] (t=%s)'
              % t, region_dim(BF4(F(0), t)) == p22.NFDIM[F(0)][t],
              p22.NFDIM[F(0)][t], region_dim(BF4(F(0), t)))
        check('P32-4a', 'D4-{B,F} (0) leaf margin == LFM_TAB[0] '
              '(t=%s)' % t,
              margin(ABF4(F(0), t)) == p22.LFM_TAB[F(0)][t],
              p22.LFM_TAB[F(0)][t], margin(ABF4(F(0), t)))
        check('P32-4a', 'D4-{B,F} (0) leaf dim == LFDIM[0] (t=%s)'
              % t, region_dim(ABF4(F(0), t)) == p22.LFDIM[F(0)][t],
              p22.LFDIM[F(0)][t], region_dim(ABF4(F(0), t)))
    for t in (F(1, 4), F(1, 2)):
        m = margin(BF4(F(0), t))
        m1 = margin(ABF4(F(0), t))
        check('P32-4a', 'D4-{B,F} (0) up parent m == t²/3 (t=%s)'
              % t, m == t * t / 3, t * t / 3, m)
        check('P32-4a', 'D4-{B,F} (0) up quiet flag |m/t| == t/3 '
              '(the second-order law, t=%s)' % t,
              abs(m / t) == t / 3 and t / 3 < 1, t / 3, abs(m / t))
        check('P32-4a', 'D4-{B,F} (0) up flip dim == 1 (t=%s)' % t,
              region_dim(BF4(F(0), t)) == 1, 1,
              region_dim(BF4(F(0), t)))
        check('P32-4a', 'D4-{B,F} (0) up leaf m1 == t²/2 (t=%s)'
              % t, m1 == t * t / 2, t * t / 2, m1)
        check('P32-4a', 'D4-{B,F} (0) up leaf W ratio > 2 (t=%s)'
              % t, (2 - m1) / t > 2, True, False)
    for t in (F(-1, 4), F(-1, 2)):
        m1 = margin(ABF4(F(0), t))
        check('P32-4a', 'D4-{B,F} (0) down leaf m1 == t < 0 (t=%s)'
              % t, m1 == t and t < 0, t, m1)
        check('P32-4a', 'D4-{B,F} (0) down leaf dim None (t=%s)'
              % t, region_dim(ABF4(F(0), t)) is None, None,
              region_dim(ABF4(F(0), t)))
    for i, t in enumerate(TSNZ):
        m1 = margin(ABF4(F(0), t))
        r = (2 - m1) / abs(t)
        check('P32-4a', 'D4-{B,F} (0) leaf ratio (t=%s) == the (λ27)'
              ' registered tuple' % t, r == LFR_EXP[i], LFR_EXP[i], r)

    # (b) the D6-{B,F} c0 ∈ {2, 0} chains [68]
    for c0 in (F(2), F(0)):
        for i, t in enumerate(TS):
            check('P32-4b', 'D6-{B,F} (%s) parent margin == BFM6 '
                  '(t=%s)' % (c0, t),
                  margin(BF6(c0, t)) == BFM6[c0][i],
                  BFM6[c0][i], margin(BF6(c0, t)))
            check('P32-4b', 'D6-{B,F} (%s) parent dim == BFD6 '
                  '(t=%s)' % (c0, t),
                  region_dim(BF6(c0, t)) == BFD6[c0][i],
                  BFD6[c0][i], region_dim(BF6(c0, t)))
            check('P32-4b', 'D6-{B,F} (%s) leaf margin == LFM6 '
                  '(t=%s)' % (c0, t),
                  margin(ABF6(c0, t)) == LFM6[c0][i],
                  LFM6[c0][i], margin(ABF6(c0, t)))
            check('P32-4b', 'D6-{B,F} (%s) leaf dim == LFD6 '
                  '(t=%s)' % (c0, t),
                  region_dim(ABF6(c0, t)) == LFD6[c0][i],
                  LFD6[c0][i], region_dim(ABF6(c0, t)))
        for t in (F(1, 4), F(1, 2)):
            m = margin(BF6(c0, t))
            m1 = margin(ABF6(c0, t))
            check('P32-4b', 'D6-{B,F} (%s) up parent m == '
                  '(1+c0)t²/3 (t=%s)' % (c0, t),
                  m == (1 + c0) * t * t / 3,
                  (1 + c0) * t * t / 3, m)
            check('P32-4b', 'D6-{B,F} (%s) up quiet flag |m/t| == '
                  '(1+c0)|t|/3 (t=%s)' % (c0, t),
                  abs(m / t) == (1 + c0) * abs(t) / 3
                  and (1 + c0) * abs(t) / 3 < 1,
                  (1 + c0) * abs(t) / 3, abs(m / t))
            check('P32-4b', 'D6-{B,F} (%s) up flip dim == 1 (t=%s)'
                  % (c0, t), region_dim(BF6(c0, t)) == 1, 1,
                  region_dim(BF6(c0, t)))
            check('P32-4b', 'D6-{B,F} (%s) up leaf m1 == '
                  '(1+c0)t²/2 (t=%s)' % (c0, t),
                  m1 == (1 + c0) * t * t / 2,
                  (1 + c0) * t * t / 2, m1)
            check('P32-4b', 'D6-{B,F} (%s) up leaf W ratio > 2 '
                  '(t=%s)' % (c0, t), (2 - m1) / t > 2, True, False)
        for t in (F(-1, 4), F(-1, 2)):
            m1 = margin(ABF6(c0, t))
            check('P32-4b', 'D6-{B,F} (%s) down leaf m1 == t < 0 '
                  '(t=%s)' % (c0, t), m1 == t and t < 0, t, m1)
            check('P32-4b', 'D6-{B,F} (%s) down leaf dim None '
                  '(t=%s)' % (c0, t),
                  region_dim(ABF6(c0, t)) is None, None,
                  region_dim(ABF6(c0, t)))

    # (c) the D6-{B,F} c0=−1 chain [26]
    c0 = F(-1)
    for i, t in enumerate(TS):
        check('P32-4c', 'D6-{B,F} (−1) parent margin == BFM6 (t=%s; '
              'up FROZEN m ≡ 0, down the box exit)' % t,
              margin(BF6(c0, t)) == BFM6[c0][i],
              BFM6[c0][i], margin(BF6(c0, t)))
        check('P32-4c', 'D6-{B,F} (−1) parent dim == BFD6 (t=%s)'
              % t, region_dim(BF6(c0, t)) == BFD6[c0][i],
              BFD6[c0][i], region_dim(BF6(c0, t)))
        check('P32-4c', 'D6-{B,F} (−1) leaf margin == LFM6 (t=%s)'
              % t, margin(ABF6(c0, t)) == LFM6[c0][i],
              LFM6[c0][i], margin(ABF6(c0, t)))
        check('P32-4c', 'D6-{B,F} (−1) leaf dim == LFD6 (t=%s)'
              % t, region_dim(ABF6(c0, t)) == LFD6[c0][i],
              LFD6[c0][i], region_dim(ABF6(c0, t)))
    for t in (F(1, 4), F(1, 2)):
        m1 = margin(ABF6(c0, t))
        check('P32-4c', 'D6-{B,F} (−1) up leaf W-jump '
              'firing-not-demanded (m1 == t ∧ dim 0 ∧ ratio > 2, '
              't=%s)' % t,
              m1 == t and region_dim(ABF6(c0, t)) == 0
              and (2 - m1) / t > 2, True, False)
    for t in (F(-1, 4), F(-1, 2)):
        m1 = margin(ABF6(c0, t))
        check('P32-4c', 'D6-{B,F} (−1) down leaf m1 == t < 0 '
              '(t=%s)' % t, m1 == t and t < 0, t, m1)
        check('P32-4c', 'D6-{B,F} (−1) down leaf dim None (t=%s)'
              % t, region_dim(ABF6(c0, t)) is None, None,
              region_dim(ABF6(c0, t)))

    # (d) the D6-{B,G} contrast [100]
    for c0 in (F(2), F(0)):
        for i, t in enumerate(TS):
            check('P32-4d', 'D6-{B,G} (%s) parent margin == BGM6 '
                  '(t=%s)' % (c0, t),
                  margin(BG6(c0, t)) == BGM6[c0][i],
                  BGM6[c0][i], margin(BG6(c0, t)))
            check('P32-4d', 'D6-{B,G} (%s) parent dim == BGD6 '
                  '(t=%s)' % (c0, t),
                  region_dim(BG6(c0, t)) == BGD6[c0][i],
                  BGD6[c0][i], region_dim(BG6(c0, t)))
            check('P32-4d', 'D6-{B,G} (%s) leaf margin == LGM6 '
                  '(t=%s)' % (c0, t),
                  margin(ABG6(c0, t)) == LGM6[c0][i],
                  LGM6[c0][i], margin(ABG6(c0, t)))
            check('P32-4d', 'D6-{B,G} (%s) leaf dim == LGD6 '
                  '(t=%s)' % (c0, t),
                  region_dim(ABG6(c0, t)) == LGD6[c0][i],
                  LGD6[c0][i], region_dim(ABG6(c0, t)))
        for t in TSNZ:
            m = margin(BG6(c0, t))
            m1 = margin(ABG6(c0, t))
            check('P32-4d', 'D6-{B,G} (%s) m == (1+c0)t²/3 BOTH '
                  'sides (t=%s)' % (c0, t),
                  m == (1 + c0) * t * t / 3,
                  (1 + c0) * t * t / 3, m)
            check('P32-4d', 'D6-{B,G} (%s) dim == 1 (t=%s)'
                  % (c0, t), region_dim(BG6(c0, t)) == 1, 1,
                  region_dim(BG6(c0, t)))
            check('P32-4d', 'D6-{B,G} (%s) leaf m1 == (1+c0)t²/2 '
                  '(t=%s)' % (c0, t),
                  m1 == (1 + c0) * t * t / 2,
                  (1 + c0) * t * t / 2, m1)
            check('P32-4d', 'D6-{B,G} (%s) leaf W ratio > 2 (t=%s)'
                  % (c0, t), (2 - m1) / abs(t) > 2, True, False)
    c0 = F(-1)
    for i, t in enumerate(TS):
        check('P32-4d', 'D6-{B,G} (−1) parent margin == BGM6 FROZEN '
              '≡ 0 (t=%s)' % t,
              margin(BG6(c0, t)) == BGM6[c0][i],
              BGM6[c0][i], margin(BG6(c0, t)))
        check('P32-4d', 'D6-{B,G} (−1) parent dim == BGD6 (t=%s)'
              % t, region_dim(BG6(c0, t)) == BGD6[c0][i],
              BGD6[c0][i], region_dim(BG6(c0, t)))
        check('P32-4d', 'D6-{B,G} (−1) leaf margin == LGM6 (t=%s)'
              % t, margin(ABG6(c0, t)) == LGM6[c0][i],
              LGM6[c0][i], margin(ABG6(c0, t)))
        check('P32-4d', 'D6-{B,G} (−1) leaf dim == LGD6 (t=%s)'
              % t, region_dim(ABG6(c0, t)) == LGD6[c0][i],
              LGD6[c0][i], region_dim(ABG6(c0, t)))
    for t in (F(1, 4), F(1, 2)):
        m1 = margin(ABG6(c0, t))
        check('P32-4d', 'D6-{B,G} (−1) up leaf m1 == 2−2t (t=%s)'
              % t, m1 == 2 - 2 * t, 2 - 2 * t, m1)
    for t in (F(-1, 4), F(-1, 2)):
        m1 = margin(ABG6(c0, t))
        check('P32-4d', 'D6-{B,G} (−1) down leaf m1 == 2+t (t=%s)'
              % t, m1 == 2 + t, 2 + t, m1)
    for t in TSNZ:
        m1 = margin(ABG6(c0, t))
        r = (2 - m1) / abs(t)
        check('P32-4d', 'D6-{B,G} (−1) SMOOTH ratio ∈ [1,2] (t=%s)'
              % t, 1 <= r <= 2, True, r)

    # (e) the D7 c0-map [108]
    for c0 in C0S:
        for i, t in enumerate(TS):
            check('P32-4e', 'D7-{B,F} (%s) parent margin == D7M '
                  '(t=%s)' % (c0, t),
                  margin(BF7(c0, t)) == D7M[c0][i],
                  D7M[c0][i], margin(BF7(c0, t)))
            check('P32-4e', 'D7-{B,F} (%s) parent dim == D7D '
                  '(t=%s)' % (c0, t),
                  region_dim(BF7(c0, t)) == D7D[c0][i],
                  D7D[c0][i], region_dim(BF7(c0, t)))
            check('P32-4e', 'D7-{B,F} (%s) leaf margin == D7LM '
                  '(t=%s)' % (c0, t),
                  margin(LEAF7(c0, t)) == D7LM[c0][i],
                  D7LM[c0][i], margin(LEAF7(c0, t)))
            check('P32-4e', 'D7-{B,F} (%s) leaf dim == D7LD '
                  '(t=%s)' % (c0, t),
                  region_dim(LEAF7(c0, t)) == D7LD[c0][i],
                  D7LD[c0][i], region_dim(LEAF7(c0, t)))
    for t in (F(1, 4), F(1, 2)):
        m = margin(BF7(F(2), t))
        check('P32-4e', 'D7-{B,F} (2) up parent m == 2t/3 '
              '(first-order, t=%s)' % t, m == 2 * t / 3,
              2 * t / 3, m)
    for c0 in (F(-1), F(-2)):
        for t in (F(-1, 4), F(-1, 2)):
            m = margin(BF7(c0, t))
            check('P32-4e', 'D7-{B,F} (%s) down parent m == c0t/3 '
                  '(first-order, t=%s)' % (c0, t),
                  m == c0 * t / 3, c0 * t / 3, m)
    for t in TS:
        m = margin(BF7(F(0), t))
        check('P32-4e', 'D7-{B,F} (0) parent m ≡ 0 FROZEN (t=%s)'
              % t, m == 0, 0, m)
    for c0 in C0S:
        for t in TSNZ:
            m1 = margin(LEAF7(c0, t))
            cf = d7_leaf_closed(c0, t)
            check('P32-4e', 'D7-{B,F} (%s) child closed form '
                  'm1 == min(2−t, c0t/2, 4−c0t/2, 4) (t=%s)'
                  % (c0, t), m1 == cf, cf, m1)
    ok = (all(margin(BF7(F(0), t)) == 0 for t in TS)
          and all(region_dim(BF7(F(0), t)) == 0 for t in TS)
          and all(margin(LEAF7(F(0), t)) == 2 - t for t in TS)
          and all(region_dim(LEAF7(F(0), t)) == 0 for t in TS)
          and all(abs((margin(LEAF7(F(0), t)) - 2) / t) == 1
                  for t in TSNZ))
    check('P32-4e', 'D7 c0=0 ALL-QUIET-CHAIN composite: parent '
          'FROZEN (m ≡ 0, dims ≡ 0) ∧ leaf SMOOTH swallow-quiet '
          '(m1 == 2−t, ratio == 1) ∧ NO node fires — the registered '
          'quiet-flip instance', ok, True, False)

    # (f) the P4 census [49]
    for (fam, c0) in P4_CELLS:
        pb = BF_BUILDERS[fam]
        lb = LEAF_BUILDERS[fam]
        pm = tuple(margin(pb(c0, t)) for t in TS)
        pd = tuple(region_dim(pb(c0, t)) for t in TS)
        lm = tuple(margin(lb(c0, t)) for t in TS)
        ld = tuple(region_dim(lb(c0, t)) for t in TS)
        m0 = lm[2]
        for side in (1, -1):
            v = LEAF_V[(fam, c0, side)]
            check('P32-4f', '(%s,%s) side %+d leaf verdict == %r '
                  '(swallow sense, row-checked)'
                  % (fam, c0, side, v),
                  verdict_ok(v, lm, ld, side, m0), True, False)
            fl = par_side_flag(pd, side)
            check('P32-4f', '(%s,%s) side %+d parent flag == %r'
                  % (fam, c0, side, PAR_V[(fam, c0, side)]),
                  fl == PAR_V[(fam, c0, side)],
                  PAR_V[(fam, c0, side)], fl)
            check('P32-4f', '(%s,%s) side %+d P4 IMPLICATION: leaf '
                  'quiet ⟹ parent non-flip'
                  % (fam, c0, side),
                  not (v == 'quiet'
                       and PAR_V[(fam, c0, side)] == 'flip'),
                  True, False)
    ok = all(not (LEAF_V[(fam, c0, s)] == 'quiet'
                  and PAR_V[(fam, c0, s)] == 'flip')
             for (fam, c0) in P4_CELLS for s in (1, -1))
    ok = ok and LEAF_V[('D7', F(0), 1)] == 'quiet'
    ok = ok and PAR_V[('D7', F(0), 1)] == 'frozen'
    ok = ok and LEAF_V[('D7', F(0), -1)] == 'quiet'
    ok = ok and PAR_V[('D7', F(0), -1)] == 'frozen'
    check('P32-4f', 'THE P4 CENSUS COMPOSITE: no counterexample '
          'over the 16 (r2) side-cells; the quiet cells (D7,0) '
          'both sides under FROZEN parents', ok, True, False)

    print("\nprobe 32: %d PASS, %d FAIL (expected %d)"
          % (PASS, FAIL, EXPECTED))
    if FAIL == 0 and PASS == EXPECTED:
        print("ALL PASS %d" % PASS)
    else:
        print("VERDICT: FAIL (count contract: PASS == %d)" % EXPECTED)
        sys.exit(1)


if __name__ == '__main__':
    main()
