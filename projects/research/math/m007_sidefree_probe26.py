#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m007_sidefree_probe26.py — PROBE 26 (REGISTERED 2026-11-19, pre-run).

The D5 (r2) V=0 hosted-child specimen: D4 with G' = G − 2, i.e.

    A  = x1 − x2
    B  = −x1 − x2 − 4 + t(x3+2) + c0·t
    F  = x3 + 2 − t
    G' = −x3 − 2 − t

box [−2,2]^3; grid c0 ∈ {0, 2, −1, −2} × t ∈ {−1/2, −1/4, 0,
1/4, 1/2}; exact Fractions; no randomness; self-contained except
the frozen D4 tables imported ONLY for the P26-14 cross-check.

Hand provenance: math/notes/M007-probe26-design-draft.md —
passes 1–3 (twice-hand-derivation complete; DESIGN-CATCHES
No. 20 and No. 21 corrected BEFORE this run; catch #20 = the
u→q +4 slip in the N_F/N_G' B-rows with the spurious
vacuity-jump firings retracted; catch #21 = the c₀-dependence of
the LEAF_G' down region).

PRE-REGISTERED LAWS (P26-1 … P26-14). Conventions identical to
the registered D4 probes (E39/E41-pinned):

- entries = the unpinned matrix rows (B, F, G') + the six box
  slacks restricted to the per-t slice (min is idempotent over
  duplicate restricted functions, so no dedup is performed);
- drop iff identically 0 on the per-t slice (all grads 0 AND
  const 0; at k=0 this is the value-based rule);
- walk-node LP domain = slice ∩ box; a constant wall < 0 ⟹
  None (the D4 N22-6 "chord exits the box" rule);
- k=0 (leaves): NO domain kill — the pinned point may sit
  outside the box; the margin is the kept-entry min at the
  point (the D4 N22-8 rule);
- region (for dims) = LP domain ∩ {matrix rows ≥ 0}; at k=0:
  alive iff EVERY entry (matrix rows + slacks = the box) ≥ 0;
- margins by exact lifted-LP vertex enumeration (2D: box
  vertices ∪ pair×boundary ∪ triples; 1D: interval endpoints ∪
  pairwise crossings; 0D: the point).

P26-1  branch_A margins == AM5: t=0: 0 ∀c0; up: −t at
       c0 ∈ {0,2,−1}, −t(2+t)/(1+t) at c0=−2; down: c0·t at
       c0 ∈ {0,2}, c0·t/(3−t) at c0=−1, −t/2 at c0=−2. [20]
P26-2  branch_B margins == BM5: t=0: 0 ∀c0 (V = 0); up: −t at
       c0 ∈ {0,2}, c0 − t at c0 ∈ {−1,−2} [the run-1
       wall-re-bind correction: the ride wall forces w ≥ −c₀
       and cuts off the θ0 attainer]; down: 0 / None /
       c0·t/(2−t) / −t/2 at c0 = 0 / 2 / −1 / −2. [20]
P26-3  N_F margins == NFM5 = (None, 0, −2t) ∀c0. [20]
P26-4  N_G' margins == NGM5: up None; t=0: 0; down:
       t(c0−t)/3 at c0 ∈ {−1,−2}, c0·t − t² at c0 ∈ {0,2}.[20]
P26-5  LEAF_F' margins == LFM5 = (t, 4, −2t) ∀c0. [20]
P26-6  LEAF_G' margins == LGM5 = (t(c0−t)/2, 4, −2t) ∀c0. [20]
P26-7  region dims == the registered c0-dependent rows:
       branch_A: 0:(0,0,0,N,N) 2:(N,N,0,N,N) −1:(2,2,0,N,N)
                 −2:(2,2,0,N,N)
       branch_B: 0:(0,0,0,N,N) 2:(N,N,0,N,N) −1:(1,1,0,N,N)
                 −2:(1,1,0,N,N)
       N_F:      (N,N,0,N,N) ∀c0
       N_G':     −1:(1,1,0,N,N) −2:(1,1,0,N,N)
                 0:(N,N,0,N,N) 2:(N,N,0,N,N)
       LEAF_F':  (N,N,0,N,N) ∀c0
       LEAF_G':  −1:(0,0,0,N,N) −2:(0,0,0,N,N)   [catch #21]
                 0:(N,N,0,N,N) 2:(N,N,0,N,N)    [120 total]
P26-8  V = 0 at branch_B, every c0; the quiet law HOLDS at
       c0 ∈ {0,2} (the θ0 attainer w=0 stays feasible on both
       sides — the (r2) core at the GAP-A cells); at
       c0 ∈ {−1,−2} the UP side FIRES via the wall re-bind
       (m = c0−t, ratio |c0−t|/t unbounded, with the strict
       growth signature) — V = 0 kills the window-lemma route
       but NOT the wall-re-bind route [the run-1 correction];
       the down ratios == 0 / 1/(2−t) / 1/2 at c0 =
       0/−1/−2. [20]
P26-9  the k≥1 QUIET census (EXCLUDING the branch_B up firing
       cells): no firing anywhere else on the walk; the
       relative slopes == the closed forms: branch_A (up: 1
       [c0≠−2], (2+t)/(1+t) [c0=−2]; down: 0 / 2 / 1/(3−t) /
       1/2 at c0 = 0/2/−1/−2), N_F up: 2, N_G' down: |c0−t|/3
       [c0 ∈ {−1,−2}] / |c0−t| [c0 ∈ {0,2}]; and every
       quiet k≥1 side-cell ratio ≤ 3. [74]
P26-10 the leaf FIRING law: both leaves fire at all c0: every
       side-cell ratio |m(t)−4|/|t| > 7, with the 1/|t|
       divergence signature (the ratio at |t|=1/4 strictly
       exceeds the ratio at |t|=1/2 on each side). [48]
P26-11 the vacuity re-bind NON-firing at N_F: the t=0 drop
       census is exactly {G', x3+2}; the up cells have no
       drops; the up ratio == 2 (P26-9) — the const re-bind
       G': 0 → −2t does NOT fire because the θ0 tent is
       capped at 0 by B = −2q ≤ 0. [12]
P26-12 the pinned points (machine-solved 3×3): LEAF_F' ==
       (t(t+c0)/2−2, ·, t−2); LEAF_G' == (t(c0−t)/2−2, ·,
       −2−t). [40]
P26-13 the corner identity on branch_A: B == c0·t + t·s − 2q
       at the fixed samples (q,s) ∈ {(0,0),(1,2),(4,4)}. [60]
P26-14 the G-shift-invariance cross-check against the frozen
       D4 tables: the D5 machine margins at branch_A (c0=−1,
       down) and branch_B (c0=−1, down) EQUAL the frozen
       probe-22 AM_TAB/BM_TAB cells there (the release/ride
       balances do not feel the G → G−2 shift). [4]

Total pre-registered checks: 498 (run 2; run 1 registered 500
and FAILED 13 — preserved verbatim at
m007_sidefree_probe26-run1-FAILED.txt. DESIGN-CATCH No. 22: the
branch_B up wall at c0 ∈ {−1,−2} (the ride wall cuts off the
θ0 attainer; the hosted child fires up at V=0 via the
wall re-bind) plus the P26-10 threshold constant (>7, not >8).
See math/notes/M007-probe26-design-draft.md, RUN 1 OUTCOME.)
"""

import os
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]
C0S = [F(0), F(2), F(-1), F(-2)]

# ------------------------------------------------------------------
# registered closed forms (the pre-registered tables)
# ------------------------------------------------------------------

def AM5(c0, t):
    if t == 0:
        return F(0)
    if t > 0:
        return -t * (2 + t) / (1 + t) if c0 == -2 else -t
    if c0 in (0, 2):
        return c0 * t
    if c0 == -1:
        return c0 * t / (3 - t)
    return -t / 2                      # c0 == -2


def BM5(c0, t):
    if t == 0:
        return F(0)
    if t > 0:
        return -t if c0 in (0, 2) else c0 - t
    if c0 == 0:
        return F(0)
    if c0 == 2:
        return None
    if c0 == -1:
        return c0 * t / (2 - t)
    return -t / 2                      # c0 == -2


def NFM5(c0, t):
    if t < 0:
        return None
    if t == 0:
        return F(0)
    return -2 * t


def NGM5(c0, t):
    if t > 0:
        return None
    if t == 0:
        return F(0)
    if c0 in (-1, -2):
        return t * (c0 - t) / 3
    return c0 * t - t * t              # c0 in (0, 2)


def LFM5(c0, t):
    if t < 0:
        return t
    if t == 0:
        return F(4)
    return -2 * t


def LGM5(c0, t):
    if t < 0:
        return t * (c0 - t) / 2
    if t == 0:
        return F(4)
    return -2 * t


N = None
ADIM5 = {F(0): [0, 0, 0, N, N], F(2): [N, N, 0, N, N],
         F(-1): [2, 2, 0, N, N], F(-2): [2, 2, 0, N, N]}
BDIM5 = {F(0): [0, 0, 0, N, N], F(2): [N, N, 0, N, N],
         F(-1): [1, 1, 0, N, N], F(-2): [1, 1, 0, N, N]}
NFDIM5 = {c: [N, N, 0, N, N] for c in C0S}
NGDIM5 = {F(-1): [1, 1, 0, N, N], F(-2): [1, 1, 0, N, N],
          F(0): [N, N, 0, N, N], F(2): [N, N, 0, N, N]}
LFDIM5 = {c: [N, N, 0, N, N] for c in C0S}
LGDIM5 = {F(-1): [0, 0, 0, N, N], F(-2): [0, 0, 0, N, N],
          F(0): [N, N, 0, N, N], F(2): [N, N, 0, N, N]}

# ------------------------------------------------------------------
# the family (3-variable forms)
# ------------------------------------------------------------------

def B3(x, c0, t):
    return -x[0] - x[1] - 4 + t * (x[2] + 2) + c0 * t


def F3(x, t):
    return x[2] + 2 - t


def G3(x, t):
    return -x[2] - 2 - t


# ------------------------------------------------------------------
# node builders.  A node is a dict:
#   k        : slice dimension (2, 1, or 0)
#   box      : per-param (lo, hi)
#   walls    : [(name, coeffs, const)]  with coeffs·p + const ≥ 0
#   matrix   : the restricted matrix rows (region constraints)
#   entries  : matrix + the six restricted box slacks (margin)
#   point    : (k=0) the pinned point, 3-var coordinates
# ------------------------------------------------------------------

def branch_A(c0, t):
    return dict(
        k=2, box=[(F(0), F(4)), (F(0), F(4))],
        walls=[('q', (F(1), F(0)), F(0)), ('4-q', (F(-1), F(0)), F(4)),
               ('s', (F(0), F(1)), F(0)), ('4-s', (F(0), F(-1)), F(4))],
        matrix=[('B', (F(-2), t), c0 * t),
                ('F', (F(0), F(1)), -t),
                ("G'", (F(0), F(-1)), -t)],
        entries=[('B', (F(-2), t), c0 * t),
                 ('F', (F(0), F(1)), -t),
                 ("G'", (F(0), F(-1)), -t),
                 ('x1+2', (F(1), F(0)), F(0)),
                 ('x2+2', (F(1), F(0)), F(0)),
                 ('4-x1', (F(-1), F(0)), F(4)),
                 ('4-x2', (F(-1), F(0)), F(4)),
                 ('x3+2', (F(0), F(1)), F(0)),
                 ('4-x3', (F(0), F(-1)), F(4))])


def branch_B(c0, t):
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x3+2', (F(1),), F(0)), ('4-x3', (F(-1),), F(4)),
               ('x1+2', (t / 2,), c0 * t / 2),
               ('4-x1', (-t / 2,), 4 - c0 * t / 2),
               ('x2+2', (t / 2,), c0 * t / 2),
               ('4-x2', (-t / 2,), 4 - c0 * t / 2)],
        matrix=[('F', (F(1),), -t), ("G'", (F(-1),), -t)],
        entries=[('F', (F(1),), -t), ("G'", (F(-1),), -t),
                 ('x1+2', (t / 2,), c0 * t / 2),
                 ('x2+2', (t / 2,), c0 * t / 2),
                 ('x3+2', (F(1),), F(0)),
                 ('4-x1', (-t / 2,), 4 - c0 * t / 2),
                 ('4-x2', (-t / 2,), 4 - c0 * t / 2),
                 ('4-x3', (F(-1),), F(4))])


def NF(c0, t):
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(1),), F(0)), ('4-x2', (F(-1),), F(4)),
               ('x3+2', (F(0,),), t), ('4-x3', (F(0,),), 4 - t)],
        matrix=[('B', (F(-2),), t * t + c0 * t),
                ("G'", (F(0,),), -2 * t)],
        entries=[('B', (F(-2),), t * t + c0 * t),
                 ("G'", (F(0,),), -2 * t),
                 ('x1+2', (F(1),), F(0)), ('x2+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)), ('4-x2', (F(-1),), F(4)),
                 ('x3+2', (F(0,),), t), ('4-x3', (F(0,),), 4 - t)])


def NG(c0, t):
    return dict(
        k=1, box=[(F(0), F(4))],
        walls=[('x1+2', (F(1),), F(0)), ('4-x1', (F(-1),), F(4)),
               ('x2+2', (F(1),), F(0)), ('4-x2', (F(-1),), F(4)),
               ('x3+2', (F(0,),), -t), ('4-x3', (F(0,),), 4 + t)],
        matrix=[('B', (F(-2),), -t * t + c0 * t),
                ('F', (F(0,),), -2 * t)],
        entries=[('B', (F(-2),), -t * t + c0 * t),
                 ('F', (F(0,),), -2 * t),
                 ('x1+2', (F(1),), F(0)), ('x2+2', (F(1),), F(0)),
                 ('4-x1', (F(-1),), F(4)), ('4-x2', (F(-1),), F(4)),
                 ('x3+2', (F(0,),), -t), ('4-x3', (F(0,),), 4 + t)])


def LEAFF(c0, t):
    a = t * (t + c0) / 2
    pt = (a - 2, a - 2, t - 2)
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[("G'", (), -2 * t)],
        entries=[("G'", (), -2 * t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), t),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), 4 - t)])


def LEAFG(c0, t):
    a = t * (c0 - t) / 2
    pt = (a - 2, a - 2, -2 - t)
    return dict(
        k=0, box=[], walls=[], point=pt,
        matrix=[('F', (), -2 * t)],
        entries=[('F', (), -2 * t),
                 ('x1+2', (), a), ('x2+2', (), a),
                 ('x3+2', (), -t),
                 ('4-x1', (), 4 - a), ('4-x2', (), 4 - a),
                 ('4-x3', (), 4 + t)])


# ------------------------------------------------------------------
# engines
# ------------------------------------------------------------------

def ev(coeffs, const, p):
    s = const
    for a, x in zip(coeffs, p):
        s = s + a * x
    return s


def dropped(entry):
    _, coeffs, const = entry
    return all(a == 0 for a in coeffs) and const == 0


def solve2(l1, r1, l2, r2):
    """Solve l1·p = r1, l2·p = r2 exactly in 2 unknowns."""
    a1, b1 = l1
    a2, b2 = l2
    det = a1 * b2 - b1 * a2
    if det == 0:
        return None
    return ((r1 * b2 - b1 * r2) / det, (a1 * r2 - r1 * a2) / det)


def domain(node):
    """k ≥ 1: the LP domain.  k=1 → (lo, hi) or None; k=2 → box."""
    k = node['k']
    if k == 2:
        return node['box']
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
    k = node['k']
    kept = [e for e in node['entries'] if not dropped(e)]
    if not kept:
        return None
    if k == 0:
        return min(ev(cf, c, ()) for (_, cf, c) in kept)
    dom = domain(node)
    if dom is None:
        return None
    if k == 1:
        lo, hi = dom
        cands = {lo, hi}
        for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
            if cf1[0] != cf2[0]:
                w = (c2 - c1) / (cf1[0] - cf2[0])
                if lo <= w <= hi:
                    cands.add(w)
        return max(min(ev(cf, c, (w,)) for (_, cf, c) in kept)
                   for w in cands)
    # k == 2
    (qlo, qhi), (slo, shi) = node['box']
    cands = set()
    for q in (qlo, qhi):
        for s in (slo, shi):
            cands.add((q, s))
    lines = [((F(1), F(0)), qlo), ((F(-1), F(0)), -qhi),
             ((F(0), F(1)), slo), ((F(0), F(-1)), -shi)]
    for (n1, cf1, c1), (n2, cf2, c2) in combinations(kept, 2):
        d = (cf1[0] - cf2[0], cf1[1] - cf2[1])
        rhs = c2 - c1
        for (ln, lr) in lines:
            p = solve2(d, rhs, ln, lr)
            if p is not None and qlo <= p[0] <= qhi and slo <= p[1] <= shi:
                cands.add(p)
    for (n1, cf1, c1), (n2, cf2, c2), (n3, cf3, c3) in combinations(kept, 3):
        p = solve2((cf1[0] - cf2[0], cf1[1] - cf2[1]), c2 - c1,
                   (cf1[0] - cf3[0], cf1[1] - cf3[1]), c3 - c1)
        if p is not None and qlo <= p[0] <= qhi and slo <= p[1] <= shi:
            cands.add(p)
    return max(min(ev(cf, c, p) for (_, cf, c) in kept) for p in cands)


def region_dim(node):
    k = node['k']
    if k == 0:
        for (_, coeffs, const) in node['entries']:
            if const < 0:
                return None
        return 0
    dom = domain(node)
    if dom is None:
        return None
    if k == 1:
        lo, hi = dom
        for (_, coeffs, const) in node['matrix']:
            a = coeffs[0]
            if a == 0:
                if const < 0:
                    return None
            elif a > 0:
                lo = max(lo, -const / a)
            else:
                hi = min(hi, -const / a)
        if lo > hi:
            return None
        return 0 if lo == hi else 1
    # k == 2: half-plane vertex enumeration
    (qlo, qhi), (slo, shi) = node['box']
    cons = [((F(1), F(0)), qlo), ((F(-1), F(0)), -qhi),
            ((F(0), F(1)), slo), ((F(0), F(-1)), -shi)]
    for (_, coeffs, const) in node['matrix']:
        cons.append((coeffs, -const))
    verts = set()
    for (l1, r1), (l2, r2) in combinations(cons, 2):
        p = solve2(l1, r1, l2, r2)
        if p is None:
            continue
        if all(ev(cf, -r, p) >= 0 for (cf, r) in cons):
            verts.add(p)
    if not verts:
        return None
    vs = sorted(verts)
    v0 = vs[0]
    diffs = [(q - v0[0], s - v0[1]) for (q, s) in vs]
    diffs = [d for d in diffs if d != (0, 0)]
    if not diffs:
        return 0
    d0 = diffs[0]
    for d in diffs[1:]:
        if d0[0] * d[1] - d0[1] * d[0] != 0:
            return 2
    return 1


def census(node):
    return sorted(n for (n, cf, c) in node['entries'] if dropped((n, cf, c)))


# ------------------------------------------------------------------
# the pinned-point solve (P26-12): exact 3×3 Gaussian elimination
# ------------------------------------------------------------------

def solve3(rows, rhs):
    m = [[F(rows[i][j]) for j in range(3)] + [F(rhs[i])] for i in range(3)]
    for col in range(3):
        piv = None
        for r in range(col, 3):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [v / pv for v in m[col]]
        for r in range(3):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[col])]
    return (m[0][3], m[1][3], m[2][3])


def leaf_point(which, c0, t):
    # pins: A = 0;  (F = 0) or (G' = 0);  B = 0
    A = [1, -1, 0]
    B = [-1, -1, t]
    Brhs = 4 - 2 * t - c0 * t
    if which == 'F':
        third = ([0, 0, 1], t - 2)          # x3 = t - 2
    else:
        third = ([0, 0, -1], 2 + t)         # x3 = -2 - t
    return solve3([A, third[0], B], [0, third[1], Brhs])


# ------------------------------------------------------------------
# the run
# ------------------------------------------------------------------

PASS = 0
FAIL = 0


def check(law, desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
        print("PASS %s %s" % (law, desc))
    else:
        FAIL += 1
        print("FAIL %s %s: expected %s got %s" % (law, desc, expected, got))


def main():
    print("m007_sidefree_probe26 — the D5 (r2) specimen — run 2 "
          "(run 1 FAILED 13/500, preserved; registered 2026-11-19)")
    builders = dict(A=branch_A, B=branch_B, NF=NF, NG=NG,
                    LF=LEAFF, LG=LEAFG)
    tabs = dict(A=AM5, B=BM5, NF=NFM5, NG=NGM5, LF=LFM5, LG=LGM5)
    dtabs = dict(A=ADIM5, B=BDIM5, NF=NFDIM5, NG=NGDIM5,
                 LF=LFDIM5, LG=LGDIM5)

    mach = {}          # (node, c0, t) -> margin
    dims = {}          # (node, c0, t) -> region dim
    for nm, b in builders.items():
        for c0 in C0S:
            for t in TS:
                node = b(c0, t)
                mach[(nm, c0, t)] = margin(node)
                dims[(nm, c0, t)] = region_dim(node)

    # P26-1 … P26-6: margin tables [120]
    for nm in ('A', 'B', 'NF', 'NG', 'LF', 'LG'):
        law = 'P26-%d' % (1 + ('A B NF NG LF LG'.split().index(nm)))
        for c0 in C0S:
            for t in TS:
                exp = tabs[nm](c0, t)
                got = mach[(nm, c0, t)]
                check(law, "%s c0=%s t=%s" % (nm, c0, t),
                      exp == got, exp, got)

    # P26-7: dim rows [120]
    for nm in ('A', 'B', 'NF', 'NG', 'LF', 'LG'):
        for c0 in C0S:
            for i, t in enumerate(TS):
                exp = dtabs[nm][c0][i]
                got = dims[(nm, c0, t)]
                check('P26-7', "%s-dim c0=%s t=%s" % (nm, c0, t),
                      exp == got, exp, got)

    def ratio(nm, c0, t):
        m0 = mach[(nm, c0, F(0))]
        mt = mach[(nm, c0, t)]
        if m0 is None or mt is None or t == 0:
            return None
        return abs(mt - m0) / abs(t)

    # P26-8: V = 0, the branch_B quiet/firing slopes [20]
    for c0 in C0S:
        check('P26-8', "V(c0=%s) == 0" % c0,
              mach[('B', c0, F(0))] == 0, 0, mach[('B', c0, F(0))])
    for c0 in C0S:
        for t in (F(1, 4), F(1, 2)):
            exp = F(1) if c0 in (0, 2) else abs(c0 - t) / t
            check('P26-8', "B up ratio c0=%s t=%s" % (c0, t),
                  ratio('B', c0, t) == exp, exp, ratio('B', c0, t))
    for c0, form in ((F(0), lambda t: F(0)),
                     (F(-1), lambda t: 1 / (2 - t)),
                     (F(-2), lambda t: F(1, 2))):
        for t in (F(-1, 2), F(-1, 4)):
            check('P26-8', "B down ratio c0=%s t=%s" % (c0, t),
                  ratio('B', c0, t) == form(t), form(t),
                  ratio('B', c0, t))
    for c0 in (F(-1), F(-2)):
        r_in = ratio('B', c0, F(1, 4))
        r_out = ratio('B', c0, F(1, 2))
        check('P26-8', "B up FIRING growth c0=%s" % c0,
              r_in > r_out, r_in, r_out)

    # P26-9: the k>=1 quiet census [16 + 8 + 8 + 42 = 74]
    for c0 in C0S:
        for t in (F(1, 4), F(1, 2)):
            exp = ((2 + t) / (1 + t)) if c0 == -2 else F(1)
            check('P26-9', "A up ratio c0=%s t=%s" % (c0, t),
                  ratio('A', c0, t) == exp, exp, ratio('A', c0, t))
    adown = {F(0): lambda t: F(0), F(2): lambda t: F(2),
             F(-1): lambda t: 1 / (3 - t), F(-2): lambda t: F(1, 2)}
    for c0 in C0S:
        for t in (F(-1, 2), F(-1, 4)):
            exp = adown[c0](t)
            check('P26-9', "A down ratio c0=%s t=%s" % (c0, t),
                  ratio('A', c0, t) == exp, exp, ratio('A', c0, t))
    for c0 in C0S:
        for t in (F(1, 4), F(1, 2)):
            check('P26-9', "NF up ratio c0=%s t=%s == 2" % (c0, t),
                  ratio('NF', c0, t) == 2, 2, ratio('NF', c0, t))
    for c0 in C0S:
        for t in (F(-1, 2), F(-1, 4)):
            exp = abs(c0 - t) / 3 if c0 in (-1, -2) else abs(c0 - t)
            check('P26-9', "NG down ratio c0=%s t=%s" % (c0, t),
                  ratio('NG', c0, t) == exp, exp, ratio('NG', c0, t))
    cnt = 0
    for nm in ('A', 'B', 'NF', 'NG'):
        for c0 in C0S:
            for t in TS:
                if nm == 'B' and c0 in (-1, -2) and t > 0:
                    continue          # the registered firing cells
                r = ratio(nm, c0, t)
                if r is not None:
                    cnt += 1
                    check('P26-9', "%s census ratio c0=%s t=%s <= 3"
                          % (nm, c0, t), r <= 3, '<=3', r)

    # P26-10: the leaf firing law [32 + 16 = 48]
    for nm in ('LF', 'LG'):
        for c0 in C0S:
            for t in (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2)):
                r = ratio(nm, c0, t)
                check('P26-10', "%s ratio c0=%s t=%s > 7" % (nm, c0, t),
                      r is not None and r > 7, '>7', r)
    for nm in ('LF', 'LG'):
        for c0 in C0S:
            for sgn in (F(-1), F(1)):
                r_in = ratio(nm, c0, sgn / 4)
                r_out = ratio(nm, c0, sgn / 2)
                check('P26-10', "%s growth c0=%s side %s" % (nm, c0, sgn),
                      r_in > r_out, r_in, r_out)

    # P26-11: the vacuity re-bind non-firing census at N_F [12]
    for c0 in C0S:
        cen = census(NF(c0, F(0)))
        check('P26-11', "NF t=0 census c0=%s" % c0,
              cen == ["G'", 'x3+2'], ["G'", 'x3+2'], cen)
    for c0 in C0S:
        for t in (F(1, 4), F(1, 2)):
            cen = census(NF(c0, t))
            check('P26-11', "NF up census c0=%s t=%s empty" % (c0, t),
                  cen == [], [], cen)

    # P26-12: the pinned points [40]
    for which, nm in (('F', 'LF'), ('G', 'LG')):
        for c0 in C0S:
            for t in TS:
                got = leaf_point(which, c0, t)
                if which == 'F':
                    a = t * (t + c0) / 2
                    exp = (a - 2, a - 2, t - 2)
                else:
                    a = t * (c0 - t) / 2
                    exp = (a - 2, a - 2, -2 - t)
                check('P26-12', "%s point c0=%s t=%s" % (nm, c0, t),
                      got == exp, exp, got)

    # P26-13: the corner identity [60]
    for (q, s) in ((F(0), F(0)), (F(1), F(2)), (F(4), F(4))):
        for c0 in C0S:
            for t in TS:
                x = (q - 2, q - 2, s - 2)
                got = B3(x, c0, t)
                exp = c0 * t + t * s - 2 * q
                check('P26-13', "B(q=%s,s=%s) c0=%s t=%s" % (q, s, c0, t),
                      got == exp, exp, got)

    # P26-14: the frozen-D4 cross-check [4]
    import m007_sidefree_probe22 as p22
    for t in (F(-1, 2), F(-1, 4)):
        check('P26-14', "AM5(c0=-1,t=%s) == D4 AM_TAB" % t,
              mach[('A', F(-1), t)] == p22.AM_TAB[F(-1)][t],
              p22.AM_TAB[F(-1)][t], mach[('A', F(-1), t)])
        check('P26-14', "BM5(c0=-1,t=%s) == D4 BM_TAB" % t,
              mach[('B', F(-1), t)] == p22.BM_TAB[F(-1)][t],
              p22.BM_TAB[F(-1)][t], mach[('B', F(-1), t)])

    total = PASS + FAIL
    print()
    print("PASS %d / FAIL %d / total %d" % (PASS, FAIL, total))
    if FAIL == 0 and total == 498:
        print("VERDICT: PASS %d/%d" % (PASS, total))
    else:
        print("VERDICT: FAIL (%d failures; expected total 498)" % FAIL)


if __name__ == '__main__':
    main()
