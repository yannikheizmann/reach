#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe31.py — PROBE 31 (REGISTERED 2026-11-19, pre-run;
the run began only after the E48 second hand resolved — it returned
LIVE, all six tables + three claims PASS, the first live return after
E45/E46/E47's three consecutive silent deaths — and the main-agent
fallback e48_recompute 268/268 ALL PASS).

THE (r3) PINNED-INERT LEAF UNIT ((λ30), addendum 21): the T1-assembly
residue (r3) — the third case of the leaf trichotomy (Lemma λ/(λ4)):
the leaf whose θ₀-co-vanishing entries' values at the moving leaf
point vanish IDENTICALLY (no re-binding ever opens; the W-jump route
genuinely unavailable). (λ24) Part D: "(r3) the pinned-inert leaf
itself" — no machine specimen; (λ26) Part B: it can sit only on a
NON-flip side, where no firing is demanded.

THE ANSWER (this unit): REALIZED (two flavors) + REDUCED (the
fixed-wall pin law, the fixed-set inheritance, the constant-point
attainer dichotomy — hand-PROVED in addendum 21 Part B) + LOCALIZED
(the (λ26) Part B exclusion's assembly instance machine-confirmed:
both quiet specimens under non-flip parents; every firing
pinned-inert row under a parent that already fired at depth 1).

  SPECIMEN A (the canonical route-(iii) flavor; the all-quiet
  chain): D7-{A,B,F} at c0 = 0 — the FIXED box vertex (−2,−2,−2);
  the θ₀-co-vanishing set {x1+2, x2+2, x3+2} ≡ 0 at the point at
  EVERY t (strict pinned-inert); the only moving kept entry the
  matrix G (m = 2−t, finite slope); the parent {B,F} the FROZEN
  point (m ≡ 0 = V, dims ≡ 0 — stay-hosted, V = 0, quiet). NO
  node fires, NO node needs to. The rows are ALREADY registered
  (probe 30 P30-2/P30-3); this probe adds the pinned-inert
  READING (the co-vanishing census at the solved points + the
  all-quiet chain composite) against the frozen anchors.

  SPECIMEN B (the vacuous-pin flavor; the constant-point attainer
  coincidence): D8-{A,E1,B} at c0 = −1 — a NEW registration (the
  (λ29) scope left the D8 walk beyond {A,E1} untouched). The leaf
  pins the θ₀-slice-vacuous entry B; the pin solve t(w+c0) = 0
  forces w = −c0 T-INDEPENDENTLY: the point (−2,−2,−1) CONSTANT,
  coinciding with the parent's θ₀ attainer (w* = 1); the θ₀-co-
  vanishing set {x1+2, x2+2, B} ≡ 0 at the point on BOTH sides
  (the walls by the (λ29) fixed-set corollary B1; B by the pin);
  m = min(1−t, 1−t, 1, 3, 4, 4): QUIET — with the dim row
  (0,0,1,0,0): the QUIET DIM FLIP (the degenerate-pin signature).
  The parent {A,E1} at c0 = −1: dims (1,1,1,1,1) non-flip, and it
  FIRES its own registered W-jump at depth 1 — the leaf is the
  never-needed backstop.

  THE CONTRAST ROWS (the pinned-inert channel census): the OTHER
  two D8 leaves — L_F = {A,E1,F} (the moving point w = t; the
  θ₀ vertex: BOTH re-binding channels LIVE: x3+2 = t and
  B = t(t+c0)) and L_G = {A,E1,G} (the moving point w = 2−t; the
  B channel LIVE: B = t(2−t+c0)) — fire at every side-cell: the
  ordinary re-binding backstops. Pinned-inertness is NOT generic
  at depth 2: it is the B-pin + the fixed-set edge that produce
  it.

CONVENTIONS (verbatim from probes 26–30): drop iff grad ≡ 0 ∧
const ≡ 0 on the per-t slice (value-based at k=0: dropped iff
the value at the point is 0); walk-node LP domain = slice ∩ box;
constant wall < 0 ⟹ None; lo > hi ⟹ None; k=0: NO domain kill;
region (dims) = LP domain ∩ {matrix ≥ 0}; k=0 dim: any kept entry
< 0 ⟹ None; k=1 margin = max over the REGION of kept-min
(candidates = the region ends + all in-region pairwise
crossings); empty region ⟹ None (the dated (λ29)
clarification); firing verdicts from the exact closed forms
(the (λ27) convention — the ratio grid is corroboration only).

[DATED CONVENTION NOTE (2026-11-19, pre-registration) — the
DEGENERATE-PIN FALLBACK at k=0: when a leaf's third pin is
line-level ≡ 0 on the parent's θ₀ slice (rank 2 at t = 0: the
{A,E1,B} case — B = t(w+c0) ≡ 0 at t = 0 on the whole edge),
the leaf's θ₀ node IS the parent's θ₀ node (the pin is a no-op:
the same slice, the same effective entry list — B dropped from
the parent's list at θ₀, pinned out of the leaf's). The leaf's
θ₀ cells register the PARENT's θ₀ values: dim 1, margin V = 1
(c0-INDEPENDENT — the walls are t-free and B ≡ 0 at t = 0 for
every c0). The fallback cells below are machine-TIED to the
parent's registered θ₀ node (region_dim(AE1(c0,0)) and
margin(AE1(c0,0))), not to the constant 1. This is the first
registration of a leaf with dim 1 at θ₀.]

PRE-REGISTERED LAWS (P31-1 … P31-4; tables TS-ordered
(−1/2,−1/4,0,1/4,1/2); the D7 grid c0 = 0 only; the D8 grid
c0 ∈ {2,0,−1,−2}):

P31-1 SPECIMEN A [86]: the D7-{A,B,F} c0=0 pinned-inert reading:
      the 3×3 solves == (−2,−2,−2) at 5 t [5]; the co-vanishing
      census at the SOLVED points (x1+2 = x2+2 = x3+2 = 0) [15];
      the kept values (G == 2−t [5]; 4−x1 == 4−x2 == 4 [10];
      4−x3 == 4 [5]); m == 2−t [5] ∧ dims == 0 [5]; the frozen
      registered-row anchors (margins == (5/2,9/4,2,7/4,3/2)
      [5]; dims == (0,0,0,0,0) [5]); the parent {B,F} c0=0
      chain (m ≡ 0 [5]; dims ≡ 0 [5]; dom == (0,0) [5]; the
      hosting wall x3+2 dropped [5]; V == 0 [1]); the firing
      flags (parent quiet up/down [2]; leaf quiet up/down [2];
      the ALL-QUIET-CHAIN composite: no node fires [1]).
P31-2 THE L_B CENSUS [149]: the 3×3 solves == (−2,−2,−2−c0) at
      4c0 × 2t [8] ∧ the t=0 SINGULARITY (the degenerate pin)
      at 4c0 [4]; dims == table [20] ∧ margins == table [20]
      (the θ₀ cells = the fallback, machine-tied to the
      parent); the pinned-inert census at the solved points
      (x1+2 == 0 [16] ∧ x2+2 == 0 [16]; at c0=0 also x3+2 == 0
      [4]); the B-pin values == 0 at 16 cells [16]; the
      fallback law (B line-level dropped on the parent's θ₀
      slice at 4c0 [4]; V == 1 at 4c0 [4]); the MIRROR LAW
      (the c0=0 rows == the c0=−2 rows: dims [5] + margins
      [5]); the attainer coincidence (w == 1 == w* at c0=−1)
      [2]; the closed forms at the 16 t≠0 cells [16]; the
      verdict flags at the 8 side-cells (quiet only c0=−1
      both sides; W down / death up at c0 ∈ {0,−2}; death both
      at c0=2) [8]; the QUIET DIM FLIP registration (the dim
      row (0,0,1,0,0) with the continuous margin at c0=−1) [1].
P31-3 THE L_F/L_G CONTRAST ROWS [158]: L_F dims [20] + margins
      [20]; L_G dims [20] + margins [20]; the genuine θ₀ nodes
      (β* == 2 at both leaves × 4c0 [8]); the B re-binding
      contrast (B ≢ 0 at the leaf points at 2t × 4c0, both
      leaves [16]); the solves (L_F == (−2,−2,t−2) [2]; L_G ==
      (−2,−2,−t) [2]; the t=0 non-singularity [2]); the unified
      closed forms at the 16 t≠0 cells per leaf (L_F: m ==
      min(t(t+c0), t) [16]; L_G: m == min(t(2−t+c0), 2−2t)
      [16]); the verdict flags at the 16 side-cells (every
      side-cell departs: L_F down the box-exit death at all
      c0, up the W-jump at c0 ∈ {2,0} / the B-sign death at
      c0 ∈ {−1,−2}; L_G down the B-sign death at all c0, up
      the W-jump at c0 ∈ {2,0,−1} / the B-sign death at
      c0 = −2) [16].
P31-4 THE LOCALIZATION COMPOSITE [75]: the parent {A,E1} anchors
      (dims == the frozen registered rows [20]; margins == the
      frozen rows [20] — the c0=0-up 7/20 cell included); the
      parent flip flags at the 8 (c0, side) cells [8]; the
      IMPLICATION CENSUS at the 24 leaf side-cells: quiet ⟹
      parent non-flip [24]; the load-bearing composites
      (Specimen A: the all-quiet chain under the frozen parent
      [1]; Specimen B: the quiet leaf under the non-flip parent
      THAT FIRES at depth 1 — the side margins < V — so the
      quiet leaf hides nothing [1]; the census verdict: (r3)
      REALIZED + REDUCED + LOCALIZED [1]).

Total pre-registered checks: 468. [Static audit: every block
count above was recomputed from the written loops at code-write
time — the probe-29/30 process observation applied.]

HONEST SCOPE (the design draft §3.5 + addendum 21 Part D): this
probe machine-registers the (r3) specimen tables (the D7 c0=0
pinned-inert reading against the frozen probe-30 anchors; the
NEW D8 depth-2 leaf census L_B/L_F/L_G), the pinned-inert
channel census, and the localization composites. The laws P1–P4
are hand-PROVED in addendum 21 (elementary); the machine
registers their FACES. NO claim about the rest of the D7/D8
walk trees beyond the studied nodes; the D7 specimen remains
the (r1)∩(r2) overlap (noted, NOT claimed as an (r2)
resolution — (r2) stays QUEUED); the ACTIVE-pin exclusion is
cited from (λ26) Part B, not re-proved; the vacuous-pin
coverage is the (λ29) route corollary's (every stay-hosted
flip side fires at depth 1) — no general claim beyond the
registered class.
"""

import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(2), F(0), F(-1), F(-2))

# ------------------------------------------------------------------
# node builders (the probe-30 dict conventions, verbatim engines)
# ------------------------------------------------------------------

def BF7(c0, t):
    """D7 pins {B,F}: slice x3 = −2, x1+x2 = −4+J; param p = x1+2."""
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
    """D7 pins {A,B,F}: the point (−2+c0t/2, −2+c0t/2, −2)."""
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
    """D8 pins {A,E1}: slice the FIXED edge x1 = x2 = −2; param w."""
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


def LB8(c0, t):
    """D8 pins {A,E1,B}: the CONSTANT point (−2,−2,−2−c0) (t ≠ 0);
    DEGENERATE at t = 0 (rank 2 — the fallback convention; the
    builder's t=0 point is NOT a solve and is never evaluated)."""
    w = -c0
    pt = (F(-2), F(-2), w - 2)
    return dict(
        k=0, box=[], walls=[], point=pt, degenerate=(t == 0),
        matrix=[('F', (), w - t), ('G', (), 2 - w - t)],
        entries=[('F', (), w - t), ('G', (), 2 - w - t),
                 ('x1+2', (), F(0)), ('x2+2', (), F(0)),
                 ('x3+2', (), w),
                 ('4-x1', (), F(4)), ('4-x2', (), F(4)),
                 ('4-x3', (), 4 - w)])


def LF8(c0, t):
    """D8 pins {A,E1,F}: the moving point (−2,−2,t−2), w = t
    (genuine at θ₀: the vertex (−2,−2,−2))."""
    return dict(
        k=0, box=[], walls=[], point=(F(-2), F(-2), t - 2),
        matrix=[('B', (), t * (t + c0)), ('G', (), 2 - 2 * t)],
        entries=[('B', (), t * (t + c0)), ('G', (), 2 - 2 * t),
                 ('x1+2', (), F(0)), ('x2+2', (), F(0)),
                 ('x3+2', (), t),
                 ('4-x1', (), F(4)), ('4-x2', (), F(4)),
                 ('4-x3', (), 4 - t)])


def LG8(c0, t):
    """D8 pins {A,E1,G}: the moving point (−2,−2,−t), w = 2−t
    (genuine at θ₀: the edge end (−2,−2,0))."""
    return dict(
        k=0, box=[], walls=[], point=(F(-2), F(-2), -t),
        matrix=[('B', (), t * (2 - t + c0)), ('F', (), 2 - 2 * t)],
        entries=[('B', (), t * (2 - t + c0)), ('F', (), 2 - 2 * t),
                 ('x1+2', (), F(0)), ('x2+2', (), F(0)),
                 ('x3+2', (), 2 - t),
                 ('4-x1', (), F(4)), ('4-x2', (), F(4)),
                 ('4-x3', (), 2 + t)])


# ------------------------------------------------------------------
# engines (the probe-26..30 architecture, verbatim conventions)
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


# the D8 pin system (fresh solve machinery for the pin checks)
def d8_pin_rows(names, c0, t, d7=False):
    """(rows, rhs) for solve3 on the named pins at (c0, t).

    d7=True uses the D7 family (F = x3+2 t-free — the driver
    removed); the default is D8/D4 (F = x3+2−t)."""
    grads = {'A': (F(1), F(-1), F(0)),
             'E1': (F(1), F(0), F(0)),
             'B': (F(-1), F(-1), t),
             'F': (F(0), F(0), F(1)),
             'G': (F(0), F(0), F(-1))}
    consts = {'A': F(0), 'E1': F(2),
              'B': F(-4) + (2 + c0) * t,
              'F': 2 if d7 else 2 - t, 'G': -t}
    return ([grads[n] for n in names], [-consts[n] for n in names])


# ------------------------------------------------------------------
# the pre-registered tables (DERIVED-HAND twice + E48 live +
# the e48 fallback 268/268; addendum 21 / the design draft §2)
# ------------------------------------------------------------------

# the frozen probe-30 anchors (cited, not re-derived here)
MAR7_0 = (0, 0, 0, 0, 0)                       # D7-{B,F} c0=0 margins
DIM7_0 = (0, 0, 0, 0, 0)                       # D7-{B,F} c0=0 dims
L7M_0 = (F(5, 2), F(9, 4), 2, F(7, 4), F(3, 2))  # leaf c0=0 margins
L7D_0 = (0, 0, 0, 0, 0)                        # leaf c0=0 dims
DIM8 = {F(2): (None, None, 1, 1, 1), F(0): (0, 0, 1, 1, 1),
        F(-1): (1, 1, 1, 1, 1), F(-2): (1, 1, 1, None, None)}
MAR8 = {F(2): (None, None, 1, F(3, 4), F(1, 2)),
        F(0): (0, 0, 1, F(7, 20), F(1, 2)),
        F(-1): (F(1, 3), F(1, 5), 1, F(3, 20), F(1, 6)),
        F(-2): (F(2, 3), F(2, 5), 1, None, None)}

# the NEW leaf tables (the design draft §2.2–§2.4)
LBD = {F(2): (None, None, 1, None, None), F(0): (0, 0, 1, None, None),
       F(-1): (0, 0, 1, 0, 0), F(-2): (0, 0, 1, None, None)}
LBM = {F(2): (F(-2), F(-2), 1, F(-9, 4), F(-5, 2)),
       F(0): (F(1, 2), F(1, 4), 1, F(-1, 4), F(-1, 2)),
       F(-1): (1, 1, 1, F(3, 4), F(1, 2)),
       F(-2): (F(1, 2), F(1, 4), 1, F(-1, 4), F(-1, 2))}
LFD = {F(2): (None, None, 0, 0, 0), F(0): (None, None, 0, 0, 0),
       F(-1): (None, None, 0, None, None),
       F(-2): (None, None, 0, None, None)}
LFM = {F(2): (F(-3, 4), F(-7, 16), 2, F(1, 4), F(1, 2)),
       F(0): (F(-1, 2), F(-1, 4), 2, F(1, 16), F(1, 4)),
       F(-1): (F(-1, 2), F(-1, 4), 2, F(-3, 16), F(-1, 4)),
       F(-2): (F(-1, 2), F(-1, 4), 2, F(-7, 16), F(-3, 4))}
LGD = {F(2): (None, None, 0, 0, 0), F(0): (None, None, 0, 0, 0),
       F(-1): (None, None, 0, 0, 0),
       F(-2): (None, None, 0, None, None)}
LGM = {F(2): (F(-9, 4), F(-17, 16), 2, F(15, 16), 1),
       F(0): (F(-5, 4), F(-9, 16), 2, F(7, 16), F(3, 4)),
       F(-1): (F(-3, 4), F(-5, 16), 2, F(3, 16), F(1, 4)),
       F(-2): (F(-1, 4), F(-1, 16), 2, F(-1, 16), F(-1, 4))}


def closedLB(c0, t):
    """The L_B closed forms (the design draft §2.2)."""
    if c0 == 2:
        return -2 - t if t > 0 else F(-2)
    if c0 == 0:
        return -t if t > 0 else abs(t)
    if c0 == -1:
        return 1 - t if t > 0 else F(1)
    return -t if t > 0 else abs(t)             # c0 = −2


# the pre-registered firing verdicts (from the exact closed forms,
# the (λ27) convention): (leaf, c0, side) → verdict
VERDICT = {
    ('LB', F(2), 1): 'death', ('LB', F(2), -1): 'death',
    ('LB', F(0), 1): 'death', ('LB', F(0), -1): 'W',
    ('LB', F(-1), 1): 'quiet', ('LB', F(-1), -1): 'quiet',
    ('LB', F(-2), 1): 'death', ('LB', F(-2), -1): 'W',
    ('LF', F(2), 1): 'W', ('LF', F(0), 1): 'W',
    ('LF', F(-1), 1): 'death', ('LF', F(-2), 1): 'death',
    ('LF', F(2), -1): 'death', ('LF', F(0), -1): 'death',
    ('LF', F(-1), -1): 'death', ('LF', F(-2), -1): 'death',
    ('LG', F(2), 1): 'W', ('LG', F(0), 1): 'W', ('LG', F(-1), 1): 'W',
    ('LG', F(-2), 1): 'death',
    ('LG', F(2), -1): 'death', ('LG', F(0), -1): 'death',
    ('LG', F(-1), -1): 'death', ('LG', F(-2), -1): 'death',
}

# the pre-registered parent flip flags: (c0, side) → flips?
PAR_FLIP = {(F(2), 1): False, (F(2), -1): True,
            (F(0), 1): False, (F(0), -1): True,
            (F(-1), 1): False, (F(-1), -1): False,
            (F(-2), 1): True, (F(-2), -1): False}


def verdict_ok(verdict, margs, dims, side, m0):
    """The row-consistency of a pre-registered verdict (the
    closed-form verdicts checked against the machine rows)."""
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


PASS = 0
FAIL = 0
EXPECTED = 468


def check(law, desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s %s" % (law, desc))
    else:
        FAIL += 1
        print("FAIL %s %s: expected %s got %s"
              % (law, desc, expected, got))


def main():
    print("m007_sidefree_probe31 — the (r3) pinned-inert leaf unit "
          "(Specimen A: the D7 c0=0 all-quiet chain; Specimen B: the "
          "D8-{A,E1,B} vacuous-pin leaf; the L_F/L_G contrast census; "
          "the localization composite) — run 1 (registered 2026-11-19 "
          "pre-run; the run began only after E48 returned LIVE and the "
          "e48 fallback passed 268/268)")

    c0z = F(0)
    dim_BF0 = {t: region_dim(BF7(c0z, t)) for t in TS}
    mar_BF0 = {t: margin(BF7(c0z, t)) for t in TS}
    dom_BF0 = {t: domain(BF7(c0z, t)) for t in TS}
    dim_L7 = {t: region_dim(LEAF7(c0z, t)) for t in TS}
    mar_L7 = {t: margin(LEAF7(c0z, t)) for t in TS}
    dim_AE = {(c0, t): region_dim(AE1(c0, t)) for c0 in C0S for t in TS}
    mar_AE = {(c0, t): margin(AE1(c0, t)) for c0 in C0S for t in TS}
    dim_LB = {(c0, t): region_dim(LB8(c0, t)) for c0 in C0S for t in TSNZ}
    mar_LB = {(c0, t): margin(LB8(c0, t)) for c0 in C0S for t in TSNZ}
    dim_LF = {(c0, t): region_dim(LF8(c0, t)) for c0 in C0S for t in TS}
    mar_LF = {(c0, t): margin(LF8(c0, t)) for c0 in C0S for t in TS}
    dim_LG = {(c0, t): region_dim(LG8(c0, t)) for c0 in C0S for t in TS}
    mar_LG = {(c0, t): margin(LG8(c0, t)) for c0 in C0S for t in TS}

    # ======== P31-1: SPECIMEN A — the D7 c0=0 pinned-inert reading [86]
    for t in TS:
        rows, rhs = d8_pin_rows(('A', 'B', 'F'), c0z, t, d7=True)
        p = solve3(rows, rhs)
        check('P31-1', 'D7-{A,B,F} c0=0 solve == (−2,−2,−2) t=%s' % t,
              p == (F(-2), F(-2), F(-2)), (F(-2), F(-2), F(-2)), p)
    for t in TS:
        rows, rhs = d8_pin_rows(('A', 'B', 'F'), c0z, t, d7=True)
        p = solve3(rows, rhs)
        for j, nm in ((0, 'x1+2'), (1, 'x2+2'), (2, 'x3+2')):
            check('P31-1', 'co-vanishing census: %s == 0 at the solved '
                  'point t=%s' % (nm, t), p[j] + 2 == 0, 0, p[j] + 2)
    for t in TS:
        node = LEAF7(c0z, t)
        em = dict((n, c) for (n, _, c) in node['entries'])
        check('P31-1', 'kept G == 2−t t=%s' % t, em['G'] == 2 - t,
              2 - t, em['G'])
        check('P31-1', 'kept 4−x1 == 4 t=%s' % t, em['4-x1'] == 4, 4,
              em['4-x1'])
        check('P31-1', 'kept 4−x2 == 4 t=%s' % t, em['4-x2'] == 4, 4,
              em['4-x2'])
        check('P31-1', 'kept 4−x3 == 4 t=%s' % t, em['4-x3'] == 4, 4,
              em['4-x3'])
        check('P31-1', 'm_leaf == 2−t t=%s' % t, mar_L7[t] == 2 - t,
              2 - t, mar_L7[t])
        check('P31-1', 'dim_leaf == 0 t=%s' % t, dim_L7[t] == 0, 0,
              dim_L7[t])
        check('P31-1', 'frozen anchor margin row t=%s' % t,
              mar_L7[t] == L7M_0[TS.index(t)], L7M_0[TS.index(t)],
              mar_L7[t])
        check('P31-1', 'frozen anchor dims row t=%s' % t,
              dim_L7[t] == L7D_0[TS.index(t)], L7D_0[TS.index(t)],
              dim_L7[t])
    for t in TS:
        check('P31-1', 'parent {B,F} m ≡ 0 t=%s' % t,
              mar_BF0[t] == 0, 0, mar_BF0[t])
        check('P31-1', 'parent {B,F} dims ≡ 0 t=%s' % t,
              dim_BF0[t] == 0, 0, dim_BF0[t])
        check('P31-1', 'parent {B,F} dom == (0,0) t=%s' % t,
              dom_BF0[t] == (F(0), F(0)), (0, 0), dom_BF0[t])
        node = BF7(c0z, t)
        e = dict((n, (cf, c)) for (n, cf, c) in node['entries'])['x3+2']
        check('P31-1', 'parent {B,F} hosting wall x3+2 dropped t=%s' % t,
              dropped(('x3+2', e[0], e[1])), True, False)
    check('P31-1', 'parent {B,F} V == m(0) == 0', mar_BF0[F(0)] == 0,
          0, mar_BF0[F(0)])
    for side in (1, -1):
        idx = (3, 4) if side > 0 else (0, 1)
        ok = all(dim_BF0[TS[i]] == 0 and mar_BF0[TS[i]] == 0
                 for i in idx)
        check('P31-1', 'parent {B,F} QUIET side %+d (m ≡ 0 = V, no '
              'flip, no death)' % side, ok, True, False)
    for side in (1, -1):
        idx = (3, 4) if side > 0 else (0, 1)
        ok = verdict_ok('quiet', [mar_L7[t] for t in TS],
                        [dim_L7[t] for t in TS], side, mar_L7[F(0)])
        check('P31-1', 'leaf QUIET side %+d (m = 2−t, slope 1, no '
              'death)' % side, ok, True, False)
    check('P31-1', 'THE ALL-QUIET CHAIN: no node fires at c0=0 '
          '(the canonical (r3) realization)',
          all(verdict_ok('quiet', [mar_L7[t] for t in TS],
                         [dim_L7[t] for t in TS], s, mar_L7[F(0)])
              for s in (1, -1))
          and all(dim_BF0[t] == 0 and mar_BF0[t] == 0 for t in TS),
          True, False)

    # ======== P31-2: the L_B census [149] ========
    for c0 in C0S:
        for t in (F(1, 4), F(-1, 4)):
            rows, rhs = d8_pin_rows(('A', 'E1', 'B'), c0, t)
            p = solve3(rows, rhs)
            check('P31-2', 'L_B solve == (−2,−2,−2−c0) (c0=%s,t=%s)'
                  % (c0, t), p == (F(-2), F(-2), -2 - c0),
                  (F(-2), F(-2), -2 - c0), p)
    for c0 in C0S:
        rows, rhs = d8_pin_rows(('A', 'E1', 'B'), c0, F(0))
        check('P31-2', 'L_B pin system SINGULAR at θ₀ (the degenerate '
              'pin; the fallback applies) c0=%s' % c0,
              solve3(rows, rhs) is None, None, solve3(rows, rhs))
    for c0 in C0S:
        for i, t in enumerate(TS):
            if t == 0:
                # the FALLBACK cell: machine-tied to the parent's θ₀
                check('P31-2', 'L_B θ₀ fallback dim == parent θ₀ dim '
                      '== 1 (c0=%s)' % c0,
                      dim_AE[(c0, F(0))] == LBD[c0][2] == 1, 1,
                      (dim_AE[(c0, F(0))], LBD[c0][2]))
                check('P31-2', 'L_B θ₀ fallback margin == parent V '
                      '== 1 (c0=%s)' % c0,
                      mar_AE[(c0, F(0))] == LBM[c0][2] == 1, 1,
                      (mar_AE[(c0, F(0))], LBM[c0][2]))
            else:
                check('P31-2', 'L_B dim == table (c0=%s,t=%s)'
                      % (c0, t), dim_LB[(c0, t)] == LBD[c0][i],
                      LBD[c0][i], dim_LB[(c0, t)])
                check('P31-2', 'L_B margin == table (c0=%s,t=%s)'
                      % (c0, t), mar_LB[(c0, t)] == LBM[c0][i],
                      LBM[c0][i], mar_LB[(c0, t)])
    for c0 in C0S:
        for t in TSNZ:
            rows, rhs = d8_pin_rows(('A', 'E1', 'B'), c0, t)
            p = solve3(rows, rhs)
            check('P31-2', 'pinned-inert census: x1+2 == 0 at the '
                  'solved point (c0=%s,t=%s)' % (c0, t),
                  p[0] == -2, -2, p[0])
            check('P31-2', 'pinned-inert census: x2+2 == 0 at the '
                  'solved point (c0=%s,t=%s)' % (c0, t),
                  p[1] == -2, -2, p[1])
            # the B-pin value at the solved point == 0 (the pin)
            grads = {'A': (F(1), F(-1), F(0)), 'E1': (F(1), F(0), F(0)),
                    'B': (F(-1), F(-1), t)}
            bconst = F(-4) + (2 + c0) * t
            check('P31-2', 'the B-pin value == 0 at the solved point '
                  '(c0=%s,t=%s)' % (c0, t),
                  ev(grads['B'], bconst, p) == 0, 0,
                  ev(grads['B'], bconst, p))
    for t in TSNZ:
        rows, rhs = d8_pin_rows(('A', 'E1', 'B'), F(0), t)
        p = solve3(rows, rhs)
        check('P31-2', 'STRICT census at c0=0: x3+2 == 0 at the '
              'solved point (the vertex) t=%s' % t,
              p[2] == -2, -2, p[2])
    for c0 in C0S:
        node = AE1(c0, F(0))
        e = dict((n, (cf, c)) for (n, cf, c) in node['entries'])['B']
        check('P31-2', 'the fallback law: B line-level ≡ 0 on the '
              'parent θ₀ slice (c0=%s)' % c0,
              dropped(('B', e[0], e[1])), True, False)
        check('P31-2', 'the parent θ₀ V == 1 (c0=%s)' % c0,
              mar_AE[(c0, F(0))] == 1, 1, mar_AE[(c0, F(0))])
    for i in range(5):
        check('P31-2', 'MIRROR LAW dims: c0=0 row == c0=−2 row '
              '(cell %d)' % i, LBD[F(0)][i] == LBD[F(-2)][i],
              LBD[F(-2)][i], LBD[F(0)][i])
        check('P31-2', 'MIRROR LAW margins: c0=0 row == c0=−2 row '
              '(cell %d)' % i, LBM[F(0)][i] == LBM[F(-2)][i],
              LBM[F(-2)][i], LBM[F(0)][i])
    check('P31-2', 'THE ATTAINER COINCIDENCE at c0=−1: the leaf point '
          'w == 1 == the parent θ₀ attainer w*',
          LB8(F(-1), F(1, 4))['point'][2] == -1 and
          margin(AE1(F(-1), F(0))) == 1 and
          region_interval(AE1(F(-1), F(0)))[0] <= 1 <=
          region_interval(AE1(F(-1), F(0)))[1],
          True, False)
    check('P31-2', 'the attainer value: the closed form min(1−t, 1) '
          '== 3/4 == the machine margin at t=1/4 (the point evaluation '
          'meets V continuously)',
          min(1 - F(1, 4), 1) == F(3, 4)
          and mar_LB[(F(-1), F(1, 4))] == F(3, 4), True, False)
    for c0 in C0S:
        for t in TSNZ:
            check('P31-2', 'L_B closed form (c0=%s,t=%s)' % (c0, t),
                  mar_LB[(c0, t)] == closedLB(c0, t),
                  closedLB(c0, t), mar_LB[(c0, t)])
    for c0 in C0S:
        for side in (1, -1):
            v = VERDICT[('LB', c0, side)]
            check('P31-2', 'L_B verdict %+d == %r (c0=%s)'
                  % (side, v, c0),
                  verdict_ok(v, list(LBM[c0]), list(LBD[c0]), side,
                             LBM[c0][2]), True, False)
    check('P31-2', 'THE QUIET DIM FLIP: the c0=−1 dim row '
          '(0,0,1,0,0) with the CONTINUOUS margin (no firing)',
          LBD[F(-1)] == (0, 0, 1, 0, 0)
          and all(abs(LBM[F(-1)][i] - 1) / abs(TS[i]) <= 2
                  for i in (0, 1, 3, 4)),
          True, False)

    # ======== P31-3: the L_F/L_G contrast rows [158] ========
    for c0 in C0S:
        for i, t in enumerate(TS):
            check('P31-3', 'L_F dim == table (c0=%s,t=%s)' % (c0, t),
                  dim_LF[(c0, t)] == LFD[c0][i], LFD[c0][i],
                  dim_LF[(c0, t)])
            check('P31-3', 'L_F margin == table (c0=%s,t=%s)' % (c0, t),
                  mar_LF[(c0, t)] == LFM[c0][i], LFM[c0][i],
                  mar_LF[(c0, t)])
            check('P31-3', 'L_G dim == table (c0=%s,t=%s)' % (c0, t),
                  dim_LG[(c0, t)] == LGD[c0][i], LGD[c0][i],
                  dim_LG[(c0, t)])
            check('P31-3', 'L_G margin == table (c0=%s,t=%s)' % (c0, t),
                  mar_LG[(c0, t)] == LGM[c0][i], LGM[c0][i],
                  mar_LG[(c0, t)])
    for c0 in C0S:
        check('P31-3', 'L_F genuine θ₀ node: β* == 2 (c0=%s)' % c0,
              mar_LF[(c0, F(0))] == 2, 2, mar_LF[(c0, F(0))])
        check('P31-3', 'L_G genuine θ₀ node: β* == 2 (c0=%s)' % c0,
              mar_LG[(c0, F(0))] == 2, 2, mar_LG[(c0, F(0))])
    for c0 in C0S:
        for t in (F(1, 4), F(-1, 4)):
            check('P31-3', 'the B re-binding contrast: B ≢ 0 at the '
                  'L_F point (c0=%s,t=%s)' % (c0, t),
                  t * (t + c0) != 0, True, t * (t + c0))
            check('P31-3', 'the B re-binding contrast: B ≢ 0 at the '
                  'L_G point (c0=%s,t=%s)' % (c0, t),
                  t * (2 - t + c0) != 0, True, t * (2 - t + c0))
    for t in (F(1, 4), F(-1, 4)):
        rows, rhs = d8_pin_rows(('A', 'E1', 'F'), F(0), t)
        p = solve3(rows, rhs)
        check('P31-3', 'L_F solve == (−2,−2,t−2) t=%s' % t,
              p == (F(-2), F(-2), t - 2), (F(-2), F(-2), t - 2), p)
        rows, rhs = d8_pin_rows(('A', 'E1', 'G'), F(0), t)
        p = solve3(rows, rhs)
        check('P31-3', 'L_G solve == (−2,−2,−t) t=%s' % t,
              p == (F(-2), F(-2), -t), (F(-2), F(-2), -t), p)
    for pins, nm in ((('A', 'E1', 'F'), 'L_F'), (('A', 'E1', 'G'), 'L_G')):
        rows, rhs = d8_pin_rows(pins, F(0), F(0))
        check('P31-3', '%s pin system NON-singular at θ₀ (the genuine '
              'point)' % nm, solve3(rows, rhs) is not None, True, False)
    for c0 in C0S:
        for t in TSNZ:
            check('P31-3', 'L_F unified closed form m == '
                  'min(t(t+c0), t) (c0=%s,t=%s)' % (c0, t),
                  mar_LF[(c0, t)] == min(t * (t + c0), t),
                  min(t * (t + c0), t), mar_LF[(c0, t)])
            check('P31-3', 'L_G unified closed form m == '
                  'min(t(2−t+c0), 2−2t) (c0=%s,t=%s)' % (c0, t),
                  mar_LG[(c0, t)] == min(t * (2 - t + c0), 2 - 2 * t),
                  min(t * (2 - t + c0), 2 - 2 * t), mar_LG[(c0, t)])
    for tag, DM, MM in (('LF', LFD, LFM), ('LG', LGD, LGM)):
        for c0 in C0S:
            for side in (1, -1):
                v = VERDICT[(tag, c0, side)]
                check('P31-3', '%s verdict %+d == %r (c0=%s)'
                      % (tag, side, v, c0),
                      verdict_ok(v, list(MM[c0]), list(DM[c0]), side,
                                 MM[c0][2]), True, False)

    # ======== P31-4: the localization composite [75] ========
    for c0 in C0S:
        for i, t in enumerate(TS):
            check('P31-4', 'parent {A,E1} dim == the frozen registered '
                  'row (c0=%s,t=%s)' % (c0, t),
                  dim_AE[(c0, t)] == DIM8[c0][i], DIM8[c0][i],
                  dim_AE[(c0, t)])
            check('P31-4', 'parent {A,E1} margin == the frozen '
                  'registered row (c0=%s,t=%s)' % (c0, t),
                  mar_AE[(c0, t)] == MAR8[c0][i], MAR8[c0][i],
                  mar_AE[(c0, t)])
    for c0 in C0S:
        for side in (1, -1):
            idx = (3, 4) if side > 0 else (0, 1)
            flip = any(dim_AE[(c0, TS[i])] != dim_AE[(c0, F(0))]
                        for i in idx)
            check('P31-4', 'parent flip flag %+d == %r (c0=%s)'
                  % (side, PAR_FLIP[(c0, side)], c0),
                  flip == PAR_FLIP[(c0, side)],
                  PAR_FLIP[(c0, side)], flip)
    for tag, DM, MM in (('LB', LBD, LBM), ('LF', LFD, LFM),
                        ('LG', LGD, LGM)):
        for c0 in C0S:
            for side in (1, -1):
                quiet = VERDICT[(tag, c0, side)] == 'quiet'
                nonflip = not PAR_FLIP[(c0, side)]
                check('P31-4', 'IMPLICATION %s (c0=%s, side %+d): '
                      'quiet ⟹ parent non-flip' % (tag, c0, side),
                      (not quiet) or nonflip, True, False)
    check('P31-4', 'LOAD-BEARING INSTANCE A: the all-quiet chain under '
          'the FROZEN non-flip parent (D7 c0=0)',
          all(dim_BF0[t] == 0 for t in TS)
          and all(verdict_ok('quiet', [mar_L7[t] for t in TS],
                             [dim_L7[t] for t in TS], s, mar_L7[F(0)])
                  for s in (1, -1)),
          True, False)
    check('P31-4', 'LOAD-BEARING INSTANCE B: the quiet leaf under the '
          'non-flip parent THAT FIRES at depth 1 (the c0=−1 side '
          'margins < V: the leaf hides nothing)',
          all(mar_AE[(F(-1), TS[i])] < mar_AE[(F(-1), F(0))]
              for i in (0, 1, 3, 4))
          and not PAR_FLIP[(F(-1), 1)] and not PAR_FLIP[(F(-1), -1)]
          and VERDICT[('LB', F(-1), 1)] == 'quiet'
          and VERDICT[('LB', F(-1), -1)] == 'quiet',
          True, False)
    ok_impl = all((VERDICT[(tag, c0, s)] != 'quiet')
                  or (not PAR_FLIP[(c0, s)])
                  for tag in ('LB', 'LF', 'LG')
                  for c0 in C0S for s in (1, -1))
    ok_spec = (VERDICT[('LB', F(-1), 1)] == 'quiet'
               and VERDICT[('LB', F(-1), -1)] == 'quiet'
               and not PAR_FLIP[(F(-1), 1)]
               and not PAR_FLIP[(F(-1), -1)])
    check('P31-4', 'THE (r3) CENSUS VERDICT: REALIZED (both flavors, '
          'machine-registered) + REDUCED (the P1–P3 laws) + LOCALIZED '
          '(P4: the full implication census holds; both quiet '
          'specimens under non-flip parents; every firing '
          'pinned-inert row under an already-fired parent)',
          ok_impl and ok_spec, True, False)

    print("\nprobe 31: %d PASS, %d FAIL (expected %d)"
          % (PASS, FAIL, EXPECTED))
    if FAIL == 0 and PASS == EXPECTED:
        print("ALL PASS %d" % PASS)
    else:
        print("VERDICT: FAIL (count contract: PASS == %d)" % EXPECTED)
        sys.exit(1)


if __name__ == '__main__':
    main()
