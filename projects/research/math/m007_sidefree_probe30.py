#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe30.py — PROBE 30 (REGISTERED 2026-11-19, pre-run;
the run waits for the E47 second hand).

THE (r1) STAY-HOSTED UNIT ((λ29), addendum 20): the T1-assembly
residue (r1) — a k = 1 child, box-wall-hosted at θ₀, with a FLIP
side on which the hosting slack(s) STAY hosted (no window ever
opens: the (c1′) peel route genuinely unavailable). The unit's
answer: REALIZED (two minimal class extensions) + REDUCED (the
STAY-HOSTED LEMMA + the FIXED-SET corollary, hand-PROVED in
addendum 20 Part B).

    D7 := D4 with F's driver removed:
        A  = x1 − x2
        B  = −x1 − x2 − 4 + t·(x3+2) + c0·t
        F  = x3 + 2                 (t-free)
        G  = −x3 − t
    D8 := D4 + the t-free wall-aligned entry:
        A, B, F, G as in D4;  E1 = x1 + 2

box [−2,2]³; grid c0 ∈ {0, 2, −1, −2} × t ∈ {−1/2,−1/4,0,
1/4,1/2}; exact Fractions; no randomness. θ₀-forms of BOTH
families == the frozen D4 forms on {A, B, F, G} (D7's F₀ =
x3+2 either way; D8 adds only the t-free E1) — the (λ27)
six-pair θ₀ census carries over.

THE SPECIMENS (DERIVED-HAND twice + the E47-fallback machine
audit; the tally's TWENTY-THIRD catch = the D8 c0=0-up closed
form — see the DATED note below):

  D7-{B,F}   the FACE case: slice {x3 = −2} ∩ {x1+x2 = −4+J},
              J := c0·t — a MOVING line in the FIXED face
              plane {x3 = −2}, hosted by x3+2 at ALL t (both
              signs). V = 0 (the (r1)∩(r2) overlap, noted).
              Margins m = J/3 = c0t/3 (the uncapped (A,
              x2+2)-tent at p* = 2J/3): FIRST-ORDER firing
              from V = 0 at all six alive cells.
  D7-{A,B,F} the depth-2 backstop leaf: point (−2+c0t/2,
              −2+c0t/2, −2); m_leaf = min(2−t, c0t/2,
              4−c0t/2, 4) (c0t/2 value-dropped at c0 = 0);
              c0 ∈ {2,−1,−2}: the W-jump 2 → O(t); c0 = 0:
              SMOOTH first-order m = 2−t.
  D8-{A,E1}  the EDGE case (the PURE (r1)): slice = the FIXED
              box edge {x1 = x2 = −2}, param w := x3+2 ∈
              [0,4]; hosted by x1+2 AND x2+2 at ALL t (the
              fixed-set corollary machine face). θ₀: B ≡ 0
              (the MATRIX VACUITY), region [0,2], V = 1 > 0
              with no window. The dim flip 1 → 0 down at
              c0 = 0; margins m = O(t) at every alive cell
              (the μ2p d = 1 candidate audit: c0 = 2 up the
              μ3 triple tie / min(3t, 1−t); c0 = 0 up the
              B×G tie t(2−t)/(1+t) [the dated catch below];
              c0 = −1 up the B×G tie t(1−t)/(1+t); down the
              B×x3+2 ties |t|/(1+|t|), 2|t|/(1+|t|); c0 = 0
              down the collapse m = 0); the μ3 TRIPLE TIE
              B(1) = F(1) = G(1) = 3/4 at (c0, t) = (2, 1/4).
              FIRING: the W-JUMP from V = 1 at every alive
              cell, via the (λ22) vacuity stratum.

[DATED CORRECTION (2026-11-19, pre-run — THE E47-FALLBACK
DESIGN-CATCH; the tally advances TWENTY-TWO → TWENTY-THREE).
The D8 c0=0-up closed form passed through THREE wrong-or-
partial hand states: pass 1 had t²/(1−t) (G dropped from
the min at the candidate audit); the pass-2 "catch" then had
m = t (the F×G tent) — but pass 2 mis-evaluated G at the
B×G tie candidate (3/20 written where G(7/5) = 2−7/5−1/4 =
7/20) and wrongly discarded that candidate. The E47 second
hand returned SILENT; the main-agent fallback (fresh x-space
Cramer code, math/e47_recompute.py) computed the true value
m(0, 1/4) = 7/20 at the B×G tie w = (2−t)/(1+t) = 7/5 and
so exposed the slip BEFORE the registered run: the correct
closed form is m = t(2−t)/(1+t) (dominating t and t²/(1−t)
for t ≤ 1/2; coinciding with the w = 1 triple tie at t = 1/2
where all three candidate values = 1/2). The registered
tables and closed forms here are the CORRECTED ones; the
design draft §2.3/§3 and addendum 20 Part C/E carry dated
corrections. Honesty note: BOTH hand passes missed this —
the machine (the fallback recompute) caught it, which is
precisely what the second-hand discipline exists for.]

CONVENTIONS (E39/E41-pinned, verbatim from probes 26–29,
with ONE dated clarification):
drop iff grad ≡ 0 ∧ const ≡ 0 on the per-t slice (value-based
at k=0); walk-node LP domain = slice ∩ box; constant wall < 0
⟹ None; lo > hi ⟹ None; k=0: NO domain kill; region (dims) =
LP domain ∩ {matrix ≥ 0}; k=0 dim: any entry const < 0 ⟹
None; k=1 margin = max over the REGION of kept-min (candidates
= the region ends + all in-region pairwise crossings); empty
region ⟹ None; firing verdicts from the exact closed forms
(the (λ27) dated convention note: ratio tables are
corroboration, not the verdict). [DATED CONVENTION
CLARIFICATION (2026-11-19, pre-run): the probe-29 header's
"max over domain" was shorthand — on every previously
registered cell the domain-window and region-window engines
coincide (the prior all-PASS runs were against hand tables
derived as region maxima, so equality is machine-verified
cell-by-cell); the D8-{A,E1} dead-side cells (the FIXED
domain [0,4] alive, the region empty) are the first
registrations where only the region-window yields the
table's None — caught by the E47 fallback computing −1,
−1/2, −1/20, −1/6 there under the domain-window. The
margin() below implements the region-window.]

PRE-REGISTERED LAWS (P30-1 … P30-5; tables TS-ordered
(−1/2,−1/4,0,1/4,1/2); J := c0·t):

P30-1 THE STAY-HOSTED/PEEL MACHINE FACES [69]: the D7-{B,F}
      hosting wall x3+2 DROPPED at all 20 cells [20]; the
      D8-{A,E1} hosting walls x1+2 ∧ x2+2 dropped at all 20
      cells [20]; the PEEL contrast — the D4-{B,F} x3+2 NOT
      dropped at the 16 t≠0 cells (x3+2 = t: the (c1′)
      window) [16]; the D7 θ₀ carry-over (cross3 == the
      frozen six vectors [6]; the {B,F} θ₀ box-collapse to
      the touch point (−2,−2,−2) [2]); the D8 θ₀-forms
      (A, B, F, G == the frozen GRAD0/CONST0 [4]; E1 ==
      ((1,0,0), 2) [1]).
P30-2 THE D7-{B,F} FACE CHILD [89]: domains == [0, J] iff
      J ≥ 0 [20]; dims == table [20]; margins == table [20];
      the tent at the 6 alive cells (p* = 2J/3 ∈ region [6]
      ∧ min-at-p* == J/3 == m [6]); m == c0t/3 at the 6
      alive [6]; V == 0 [1]; the frozen row (dom == (0,0)
      [4] ∧ m ≡ 0 [4] at the 4 t≠0); the θ₀ dropped-set ==
      {x3+2} [1]; the alive census (dim None ⟺ J < 0;
      dim 1 ⟺ J > 0; dim 0 ⟺ J = 0) [1].
P30-3 THE D7-{A,B,F} LEAF [78]: the 3×3 solves == the points
      [20]; margins == table [20]; dims == table [20]; the θ₀
      drops {x1+2, x2+2, x3+2} [1] ∧ kept-min == 2 [1]; the
      closed forms at the 16 t≠0 cells (c0=2: m == t; c0=0:
      m == 2−t; c0=−1: m == −t/2; c0=−2: m == −t) [16].
P30-4 THE D8-{A,E1} EDGE CHILD [100]: the fixed-slice domain
      == [0, 4] at all 20 cells [20]; dims == table [20];
      margins == table [20]; V == 1 [1] ∧ the θ₀ tie tent
      (min-at-w* = 1 == V, F(1) = G(1) = x3+2(1) = 1) [1];
      the θ₀ drop census == {x1+2, x2+2, B} [1]; the
      B-vacuity (B dropped iff t == 0) [20]; the closed
      forms at the 12 alive t≠0 cells [12]; the W-jump flags
      per c0 (m(σt) == the O(t) closed form vs V == 1) [4];
      the μ3 TRIPLE TIE at (c0, t) = (2, 1/4): B(1) == F(1)
      == G(1) == 3/4 == m [1].
P30-5 THE (r1) VERDICT COMPOSITES [11]: D7 realized
      (stay-hosted) + flip at c0 ∈ {2, −1, −2} [3]; D8
      realized + V > 0 + flip at c0 ∈ {0, 2, −2} [3]; both
      specimens FIRE at every alive t≠0 cell (D7 first-order
      m == c0t/3 ≠ 0 = V; D8 the jump m == closed8 < 1 = V)
      [2]; the two-sided stay-hosted machine face (the
      hosting slack(s) dropped at BOTH signs, both specimens)
      [2]; the census verdict: (r1) REALIZED + REDUCED [1].

Total pre-registered checks: 347.

[COUNT RECONCILIATION (2026-11-19, pre-run, at code-write
time — the probe-29 process note APPLIED): the design draft
§4 provisional list said "the closed forms at the 14 alive
TSNZ cells [14]" with P30-4 [102], total 349. Recomputing
the loop shape from the code: the alive t≠0 cells of
D8-{A,E1} are 12 (c0=2: 2 up; c0=0: 4 both sides; c0=−1: 4
both sides; c0=−2: 2 down) — the "14" was an arithmetic
mis-sum (2+2+2+2+2+2 = 12). Corrected BEFORE any run:
P30-4 [100], total 347. The design draft §4 carries the
dated correction. Static audit trail: every block count
below was recomputed from the written loops, not from the
design arithmetic.]

HONEST SCOPE (the design draft §5 + addendum 20 Part D):
this probe machine-registers the two (r1) specimen node
tables (D7-{B,F}, the D7-{A,B,F} leaf, D8-{A,E1}), the
stay-hosted/peel machine faces, and the (r1) verdict
composites; the STAY-HOSTED LEMMA + the FIXED-SET corollary
are hand-PROVED in addendum 20 (elementary; the μ1p degree
bound is the only class hypothesis) — the machine registers
their FACES, not their proofs. NO claim about the rest of
the D7/D8 walk trees (the D8 pairs {E1,B}, {E1,F}, {E1,G}
untouched); the D7 specimen's V = 0 is the (r1)∩(r2)
overlap (noted, NOT claimed as an (r2) resolution); the
general d = 1 firing dichotomy is cited from (λ22), not
re-proved; the frozen D4 θ₀ census is the carry-over anchor
via the identical θ₀-forms; (r3) and (r2) stay QUEUED.
"""

import sys
from fractions import Fraction as F
from itertools import combinations

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))
C0S = (F(0), F(2), F(-1), F(-2))


def J7(c0, t):
    return c0 * t


# ------------------------------------------------------------------
# node builders (D7 / D8; the probe-26..29 dict conventions)
# ------------------------------------------------------------------

def BF7(c0, t):
    """D7 pins {B,F}: slice x3 = −2, x1+x2 = −4+J; param p = x1+2."""
    j = J7(c0, t)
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
    """D8 pins {A,E1}: slice the FIXED edge x1 = x2 = −2; param w = x3+2."""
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


# ------------------------------------------------------------------
# engines (the probe-26..29 architecture, verbatim conventions)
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


def margin(node):
    """[DATED CONVENTION CLARIFICATION (2026-11-19, pre-run):
    the k=1 margin is the max over the REGION (dom ∩ matrix ≥
    0) of the kept-min; empty region ⟹ None; candidates = the
    region ends + the in-region pairwise crossings. The
    probe-29 header's 'max over domain' was shorthand — on
    every previously registered cell the two windows coincide
    (the prior all-PASS runs against hand region-maxima prove
    it); the D8-{A,E1} dead-side cells (live fixed domain,
    empty region) are the first registrations where only the
    region-window gives the table's None.]"""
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


# ------------------------------------------------------------------
# the θ₀ machinery (t=0 forms == the frozen D4 census vectors)
# ------------------------------------------------------------------

GRAD0 = {'A': (F(1), F(-1), F(0)), 'B': (F(-1), F(-1), F(0)),
         'F': (F(0), F(0), F(1)), 'G': (F(0), F(0), F(-1))}
CONST0 = {'A': F(0), 'B': F(-4), 'F': F(2), 'G': F(0)}


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def slice_line(n1, n2):
    """(p0, d) for the θ₀ slice; None if degenerate."""
    d = cross3(GRAD0[n1], GRAD0[n2])
    if d == (F(0), F(0), F(0)):
        return None
    for j in range(3):
        o = [i for i in range(3) if i != j]
        a1, b1 = GRAD0[n1][o[0]], GRAD0[n1][o[1]]
        a2, b2 = GRAD0[n2][o[0]], GRAD0[n2][o[1]]
        det = a1 * b2 - b1 * a2
        if det != 0:
            r1, r2 = -CONST0[n1], -CONST0[n2]
            p0 = [F(0), F(0), F(0)]
            p0[o[0]] = (r1 * b2 - b1 * r2) / det
            p0[o[1]] = (a1 * r2 - r1 * a2) / det
            return (tuple(p0), d)
    return None


def box_interval(p0, d):
    lo, hi = None, None
    for i in range(3):
        if d[i] == 0:
            if not (F(-2) <= p0[i] <= F(2)):
                return 'EMPTY'
        else:
            a = (F(-2) - p0[i]) / d[i]
            b = (F(2) - p0[i]) / d[i]
            l, h = (a, b) if a <= b else (b, a)
            lo = l if lo is None else max(lo, l)
            hi = h if hi is None else min(hi, h)
    if lo is None:
        return 'LINE'
    if lo > hi:
        return 'EMPTY'
    return (lo, hi)


# the D8 family θ₀-forms (t-functions, evaluated at 0 for the
# carry-over; E1 the new t-free entry)
D8_GRAD = {'A': (F(1), F(-1), F(0)), 'B': (F(-1), F(-1), None),
           'F': (F(0), F(0), F(1)), 'G': (F(0), F(0), F(-1)),
           'E1': (F(1), F(0), F(0))}


def d8_grad(name, t):
    g = list(D8_GRAD[name])
    return tuple(t if x is None else x for x in g)


def d8_const(name, t, c0):
    if name == 'A':
        return F(0)
    if name == 'B':
        return F(-4) + (2 + c0) * t
    if name == 'F':
        return 2 - t
    if name == 'G':
        return -t
    return F(2)          # E1


# ------------------------------------------------------------------
# the pre-registered tables (DERIVED-HAND twice; addendum 20)
# ------------------------------------------------------------------

# D7-{B,F}
DIM7 = {F(2): (None, None, 0, 1, 1), F(0): (0, 0, 0, 0, 0),
        F(-1): (1, 1, 0, None, None), F(-2): (1, 1, 0, None, None)}
MAR7 = {F(2): (None, None, 0, F(1, 6), F(1, 3)),
        F(0): (0, 0, 0, 0, 0),
        F(-1): (F(1, 6), F(1, 12), 0, None, None),
        F(-2): (F(1, 3), F(1, 6), 0, None, None)}
# D7-{A,B,F} leaf
L7M = {F(2): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
       F(0): (F(5, 2), F(9, 4), 2, F(7, 4), F(3, 2)),
       F(-1): (F(1, 4), F(1, 8), 2, F(-1, 8), F(-1, 4)),
       F(-2): (F(1, 2), F(1, 4), 2, F(-1, 4), F(-1, 2))}
L7D = {F(2): (None, None, 0, 0, 0), F(0): (0, 0, 0, 0, 0),
       F(-1): (0, 0, 0, None, None), F(-2): (0, 0, 0, None, None)}
# D8-{A,E1}
DIM8 = {F(2): (None, None, 1, 1, 1), F(0): (0, 0, 1, 1, 1),
        F(-1): (1, 1, 1, 1, 1), F(-2): (1, 1, 1, None, None)}
MAR8 = {F(2): (None, None, 1, F(3, 4), F(1, 2)),
        F(0): (0, 0, 1, F(7, 20), F(1, 2)),
        F(-1): (F(1, 3), F(1, 5), 1, F(3, 20), F(1, 6)),
        F(-2): (F(2, 3), F(2, 5), 1, None, None)}


def closed8(c0, t):
    """The D8-{A,E1} closed forms (the μ2p d=1 candidate audit).
    [DATED CORRECTION (2026-11-19, pre-run — THE E47-FALLBACK
    DESIGN-CATCH, the tally's TWENTY-THIRD): the twice-hand
    passes first had t²/(1−t) (pass 1: G dropped from the min)
    and then t (pass 2: G mis-evaluated at the B×G candidate,
    3/20 vs the true 7/20 — the candidate wrongly discarded).
    The TRUE c0=0 up form is the B×G tie value t(2−t)/(1+t),
    which dominates t and t²/(1−t) for t ≤ 1/2 and coincides
    with the w = 1 triple tie at t = 1/2. All other rows
    confirmed by the fallback 323/323.]"""
    if c0 == 2:
        return min(3 * t, 1 - t)                 # t > 0 (up)
    if c0 == 0:
        if t > 0:
            return t * (2 - t) / (1 + t)         # the B×G tie
        return F(0)                              # down: collapse
    if c0 == -1:
        if t > 0:
            return t * (1 - t) / (1 + t)         # the B×G tie
        return abs(t) / (1 + abs(t))             # the B×x3+2 tie
    return 2 * abs(t) / (1 + abs(t))             # c0 = −2, t < 0


def closed7leaf(c0, t):
    """The D7-{A,B,F} leaf closed forms."""
    if c0 == 2:
        return t
    if c0 == 0:
        return 2 - t
    if c0 == -1:
        return -t / 2
    return -t                                   # c0 = −2


ALIVE7 = [(c0, t) for c0 in C0S for t in TSNZ if c0 * t > 0]   # 6

PAIRS = [('A', 'B'), ('A', 'F'), ('A', 'G'),
         ('B', 'F'), ('B', 'G'), ('F', 'G')]
X3_EXP = {('A', 'B'): (0, 0, -2), ('A', 'F'): (-1, -1, 0),
          ('A', 'G'): (1, 1, 0), ('B', 'F'): (-1, 1, 0),
          ('B', 'G'): (1, -1, 0), ('F', 'G'): (0, 0, 0)}

PASS = 0
FAIL = 0
EXPECTED = 347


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
    print("m007_sidefree_probe30 — the (r1) stay-hosted unit (D7 face "
          "+ D8 edge) — run 1 (registered 2026-11-19, pre-run laws; "
          "the run began only after the E47 second hand resolved)")

    mach_BF = {(c0, t): margin(BF7(c0, t)) for c0 in C0S for t in TS}
    dim_BF = {(c0, t): region_dim(BF7(c0, t)) for c0 in C0S for t in TS}
    dom_BF = {(c0, t): domain(BF7(c0, t)) for c0 in C0S for t in TS}
    mach_L7 = {(c0, t): margin(LEAF7(c0, t)) for c0 in C0S for t in TS}
    dim_L7 = {(c0, t): region_dim(LEAF7(c0, t)) for c0 in C0S for t in TS}
    mach_AE = {(c0, t): margin(AE1(c0, t)) for c0 in C0S for t in TS}
    dim_AE = {(c0, t): region_dim(AE1(c0, t)) for c0 in C0S for t in TS}
    dom_AE = {(c0, t): domain(AE1(c0, t)) for c0 in C0S for t in TS}

    # ======== P30-1: the stay-hosted/peel machine faces [69] ========
    for c0 in C0S:
        for t in TS:
            node = BF7(c0, t)
            e = dict((n, (cf, c)) for (n, cf, c) in
                     node['entries'])['x3+2']
            check('P30-1', 'D7-{B,F} hosting wall x3+2 DROPPED '
                  '(c0=%s,t=%s)' % (c0, t),
                  dropped(('x3+2', e[0], e[1])), True, False)
    for c0 in C0S:
        for t in TS:
            node = AE1(c0, t)
            em = dict((n, (cf, c)) for (n, cf, c) in
                      node['entries'])
            e1 = em['x1+2']
            e2 = em['x2+2']
            check('P30-1', 'D8-{A,E1} hosting walls x1+2 ∧ x2+2 '
                  'DROPPED (c0=%s,t=%s)' % (c0, t),
                  dropped(('x1+2', e1[0], e1[1])) and
                  dropped(('x2+2', e2[0], e2[1])), True, False)
    for c0 in C0S:
        for t in TSNZ:
            # the D4-{B,F} machine face: F = x3+2−t pins x3 = t−2,
            # so the wall x3+2 restricted to the slice is the
            # CONSTANT t — the (c1′) window (peel).
            check('P30-1', 'D4-{B,F} contrast: x3+2 NOT dropped '
                  '(c0=%s,t=%s)' % (c0, t),
                  not dropped(('x3+2', (F(0),), t)), True, False)
    for pr in PAIRS:
        got = cross3(GRAD0[pr[0]], GRAD0[pr[1]])
        check('P30-1', 'D7 θ₀ carry-over cross3{%s,%s} == %s'
              % (pr[0], pr[1], X3_EXP[pr]),
              got == X3_EXP[pr], X3_EXP[pr], got)
    p0, d = slice_line('B', 'F')
    iv = box_interval(p0, d)
    check('P30-1', 'D7 {B,F} θ₀ box-collapse (single point)',
          isinstance(iv, tuple) and iv[0] == iv[1], 'collapse', iv)
    p = tuple(p0[i] + iv[0] * d[i] for i in range(3))
    check('P30-1', 'D7 {B,F} θ₀ touch point == (−2,−2,−2)',
          p == (F(-2), F(-2), F(-2)), (F(-2), F(-2), F(-2)), p)
    for name in ('A', 'B', 'F', 'G'):
        check('P30-1', 'D8 θ₀-form %s == the frozen GRAD0/CONST0'
              % name,
              d8_grad(name, F(0)) == GRAD0[name] and
              d8_const(name, F(0), F(0)) == CONST0[name],
              (GRAD0[name], CONST0[name]),
              (d8_grad(name, F(0)), d8_const(name, F(0), F(0))))
    check('P30-1', 'D8 E1 == ((1,0,0), 2) (t-free, wall-aligned)',
          d8_grad('E1', F(1, 4)) == (F(1), F(0), F(0)) and
          d8_const('E1', F(1, 4), F(2)) == F(2),
          ((1, 0, 0), 2),
          (d8_grad('E1', F(1, 4)), d8_const('E1', F(1, 4), F(2))))

    # ======== P30-2: the D7-{B,F} FACE child [89] ========
    for c0 in C0S:
        for t in TS:
            j = J7(c0, t)
            exp = (F(0), j) if j >= 0 else None
            check('P30-2', 'dom{B,F} == [0,J] iff J ≥ 0 '
                  '(c0=%s,t=%s)' % (c0, t), dom_BF[(c0, t)] == exp,
                  exp, dom_BF[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P30-2', 'dim{B,F}(c0=%s,t=%s) == table'
                  % (c0, t),
                  dim_BF[(c0, t)] == DIM7[c0][TS.index(t)],
                  DIM7[c0][TS.index(t)], dim_BF[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P30-2', 'm{B,F}(c0=%s,t=%s) == table' % (c0, t),
                  mach_BF[(c0, t)] == MAR7[c0][TS.index(t)],
                  MAR7[c0][TS.index(t)], mach_BF[(c0, t)])
    for (c0, t) in ALIVE7:
        node = BF7(c0, t)
        pstar = F(2) * J7(c0, t) / F(3)
        reg = region_interval(node)
        check('P30-2', 'p* == 2J/3 ∈ region (c0=%s,t=%s)' % (c0, t),
              reg is not None and reg[0] <= pstar <= reg[1],
              True, (pstar, reg))
        kept = [e for e in node['entries'] if not dropped(e)]
        mv = min(ev(cf, c, (pstar,)) for (_, cf, c) in kept)
        check('P30-2', 'min at p* == J/3 == m (c0=%s,t=%s)'
              % (c0, t),
              mv == J7(c0, t) / 3 == margin(node),
              J7(c0, t) / 3, mv)
    for (c0, t) in ALIVE7:
        check('P30-2', 'm == c0t/3 (c0=%s,t=%s)' % (c0, t),
              mach_BF[(c0, t)] == c0 * t / 3, c0 * t / 3,
              mach_BF[(c0, t)])
    check('P30-2', 'V == 0 (m(θ₀) == 0 at every c0)',
          all(mach_BF[(c0, F(0))] == 0 for c0 in C0S), 0,
          [mach_BF[(c0, F(0))] for c0 in C0S])
    for t in TSNZ:
        check('P30-2', 'FROZEN dom == (0,0) (c0=0, t=%s)' % t,
              dom_BF[(F(0), t)] == (F(0), F(0)), (F(0), F(0)),
              dom_BF[(F(0), t)])
        check('P30-2', 'FROZEN m ≡ 0 == m(θ₀) (c0=0, t=%s)' % t,
              mach_BF[(F(0), t)] == 0 == mach_BF[(F(0), F(0))],
              0, mach_BF[(F(0), t)])
    node = BF7(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P30-2', 'D7-{B,F} θ₀ dropped-set == {x3+2}',
          drp == frozenset(('x3+2',)), ['x3+2'], sorted(drp))
    ok = True
    for c0 in C0S:
        for t in TS:
            j = J7(c0, t)
            expd = None if j < 0 else (0 if j == 0 else 1)
            if dim_BF[(c0, t)] != expd:
                ok = False
    check('P30-2', 'the alive census: dim None ⟺ J<0, 1 ⟺ J>0, '
          '0 ⟺ J=0 (all 20 cells)', ok, True, False)

    # ======== P30-3: the D7-{A,B,F} leaf [78] ========
    for c0 in C0S:
        for t in TS:
            # D7 pins {A,B,F}: A: x1−x2 = 0; B: (−1,−1,t)·x =
            # 4−(2+c0)t (the t(x3+2) term folded in); F: x3 = −2.
            rows = [[F(1), F(-1), F(0)],
                    [F(-1), F(-1), t],
                    [F(0), F(0), F(1)]]
            rhs = [F(0), 4 - (2 + c0) * t, F(-2)]
            got = solve3(rows, rhs)
            exp = LEAF7(c0, t)['point']
            check('P30-3', '{A,B,F} solve == point (c0=%s,t=%s)'
                  % (c0, t), got == exp, exp, got)
    for c0 in C0S:
        for t in TS:
            check('P30-3', 'm leaf(c0=%s,t=%s) == table' % (c0, t),
                  mach_L7[(c0, t)] == L7M[c0][TS.index(t)],
                  L7M[c0][TS.index(t)], mach_L7[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P30-3', 'dim leaf(c0=%s,t=%s) == table'
                  % (c0, t),
                  dim_L7[(c0, t)] == L7D[c0][TS.index(t)],
                  L7D[c0][TS.index(t)], dim_L7[(c0, t)])
    node = LEAF7(F(0), F(0))
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P30-3', 'leaf θ₀ drops == {x1+2, x2+2, x3+2}',
          drp == frozenset(('x1+2', 'x2+2', 'x3+2')),
          ['x1+2', 'x2+2', 'x3+2'], sorted(drp))
    km = min(ev(cf, c, ()) for (n, cf, c) in node['entries']
             if not dropped((n, cf, c)))
    check('P30-3', 'leaf θ₀ kept-min == 2', km == 2, 2, km)
    for c0 in C0S:
        for t in TSNZ:
            check('P30-3', 'leaf closed form m == f(c0,t) '
                  '(c0=%s,t=%s)' % (c0, t),
                  mach_L7[(c0, t)] == closed7leaf(c0, t),
                  closed7leaf(c0, t), mach_L7[(c0, t)])

    # ======== P30-4: the D8-{A,E1} EDGE child [100] ========
    for c0 in C0S:
        for t in TS:
            check('P30-4', 'the FIXED-SLICE dom == [0,4] '
                  '(c0=%s,t=%s)' % (c0, t),
                  dom_AE[(c0, t)] == (F(0), F(4)), (F(0), F(4)),
                  dom_AE[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P30-4', 'dim{A,E1}(c0=%s,t=%s) == table'
                  % (c0, t),
                  dim_AE[(c0, t)] == DIM8[c0][TS.index(t)],
                  DIM8[c0][TS.index(t)], dim_AE[(c0, t)])
    for c0 in C0S:
        for t in TS:
            check('P30-4', 'm{A,E1}(c0=%s,t=%s) == table'
                  % (c0, t),
                  mach_AE[(c0, t)] == MAR8[c0][TS.index(t)],
                  MAR8[c0][TS.index(t)], mach_AE[(c0, t)])
    check('P30-4', 'V == 1 (m(θ₀) == 1 at every c0)',
          all(mach_AE[(c0, F(0))] == 1 for c0 in C0S), 1,
          [mach_AE[(c0, F(0))] for c0 in C0S])
    node = AE1(F(0), F(0))
    em = dict((n, (cf, c)) for (n, cf, c) in node['entries'])
    wstar = F(1)
    vals = {n: ev(cf, c, (wstar,)) for n, (cf, c) in em.items()
            if not dropped((n,) + em[n])}
    check('P30-4', 'θ₀ tie tent: F(1) == G(1) == x3+2(1) == 1 '
          '== V', vals['F'] == vals['G'] == vals['x3+2'] == 1
          == margin(node), 1, vals)
    drp = frozenset(n for (n, cf, c) in node['entries']
                    if dropped((n, cf, c)))
    check('P30-4', 'θ₀ drop census == {x1+2, x2+2, B}',
          drp == frozenset(('x1+2', 'x2+2', 'B')),
          ['x1+2', 'x2+2', 'B'], sorted(drp))
    for c0 in C0S:
        for t in TS:
            node = AE1(c0, t)
            e = dict((n, (cf, c)) for (n, cf, c) in
                     node['entries'])['B']
            check('P30-4', 'the B-vacuity: B dropped iff t == 0 '
                  '(c0=%s,t=%s)' % (c0, t),
                  dropped(('B', e[0], e[1])) == (t == 0),
                  (t == 0), dropped(('B', e[0], e[1])))
    ALIVE8 = [(c0, t) for c0 in C0S for t in TSNZ
              if dim_AE[(c0, t)] is not None]             # 12
    for (c0, t) in ALIVE8:
        check('P30-4', 'closed form m == closed8 (c0=%s,t=%s)'
              % (c0, t), mach_AE[(c0, t)] == closed8(c0, t),
              closed8(c0, t), mach_AE[(c0, t)])
    for c0 in C0S:
        cells = [(cc, tt) for (cc, tt) in ALIVE8 if cc == c0]
        ok = (len(cells) > 0 and
              all(mach_AE[(cc, tt)] == closed8(cc, tt)
                  for (cc, tt) in cells) and
              mach_AE[(c0, F(0))] == 1 and
              all(mach_AE[(cc, tt)] < 1 for (cc, tt) in cells))
        check('P30-4', 'the W-jump flag (c0=%s): every alive '
              'cell m == the O(t) closed form < V == 1' % c0,
              ok, True, False)
    node = AE1(F(2), F(1, 4))
    em = dict((n, (cf, c)) for (n, cf, c) in node['entries'])
    b1 = ev(em['B'][0], em['B'][1], (F(1),))
    f1 = ev(em['F'][0], em['F'][1], (F(1),))
    g1 = ev(em['G'][0], em['G'][1], (F(1),))
    check('P30-4', 'the μ3 TRIPLE TIE at (2, 1/4): B(1) == '
          'F(1) == G(1) == 3/4 == m',
          b1 == f1 == g1 == F(3, 4) == margin(node),
          F(3, 4), (b1, f1, g1, margin(node)))

    # ======== P30-5: the (r1) verdict composites [11] ========
    def h7(c0, t):
        em = dict((n, (cf, c)) for (n, cf, c) in
                  BF7(c0, t)['entries'])
        return dropped(('x3+2', em['x3+2'][0], em['x3+2'][1]))

    def h8(c0, t):
        em = dict((n, (cf, c)) for (n, cf, c) in
                  AE1(c0, t)['entries'])
        return (dropped(('x1+2', em['x1+2'][0], em['x1+2'][1]))
                and dropped(('x2+2', em['x2+2'][0],
                             em['x2+2'][1])))

    for c0 in (F(2), F(-1), F(-2)):
        row = DIM7[c0]
        flip = len(set(row)) > 1
        hosted = all(h7(c0, t) for t in TS)
        check('P30-5', 'D7 REALIZED (stay-hosted all t) + FLIP '
              '(c0=%s): dims %s' % (c0, row), flip and hosted,
              True, (flip, hosted))
    for c0 in (F(0), F(2), F(-2)):
        row = DIM8[c0]
        flip = len(set(row)) > 1
        hosted = all(h8(c0, t) for t in TS)
        check('P30-5', 'D8 REALIZED (stay-hosted all t) + V == 1 '
              '> 0 + FLIP (c0=%s): dims %s' % (c0, row),
              flip and hosted and mach_AE[(c0, F(0))] == 1,
              True, (flip, hosted))
    check('P30-5', 'D7 FIRES: every alive cell m == c0t/3 ≠ 0 '
          '== V (first-order)',
          all(mach_BF[(c0, t)] == c0 * t / 3 and
              mach_BF[(c0, t)] != 0 for (c0, t) in ALIVE7) and
          all(mach_BF[(c0, F(0))] == 0 for c0 in C0S),
          True, False)
    check('P30-5', 'D8 FIRES: every alive cell m == closed8 '
          '< 1 == V (the W-jump)',
          all(mach_AE[(c0, t)] == closed8(c0, t) and
              mach_AE[(c0, t)] < 1 for (c0, t) in ALIVE8) and
          all(mach_AE[(c0, F(0))] == 1 for c0 in C0S),
          True, False)
    check('P30-5', 'D7 stay-hosted at BOTH signs (t = ±1/2)',
          all(h7(c0, t) for c0 in C0S
              for t in (F(-1, 2), F(1, 2))), True, False)
    check('P30-5', 'D8 stay-hosted at BOTH signs (t = ±1/2)',
          all(h8(c0, t) for c0 in C0S
              for t in (F(-1, 2), F(1, 2))), True, False)
    ok = (all(len(set(DIM7[c])) > 1 for c in (F(2), F(-1), F(-2)))
          and all(len(set(DIM8[c])) > 1 for c in (F(0), F(2), F(-2)))
          and all(mach_BF[(c0, t)] == c0 * t / 3
                  for (c0, t) in ALIVE7)
          and all(mach_AE[(c0, t)] == closed8(c0, t)
                  for (c0, t) in ALIVE8))
    check('P30-5', 'THE (r1) VERDICT: REALIZED (D7 face + D8 '
          'edge) + REDUCED (firing at every alive cell)',
          ok, True, False)

    print("VERDICT: %s PASS, %s FAIL (expected %s checks)"
          % (PASS, FAIL, EXPECTED))
    if FAIL == 0 and PASS == EXPECTED:
        print("ALL PASS %d/%d" % (PASS, EXPECTED))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
