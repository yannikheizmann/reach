#!/usr/bin/env python3
"""E49 FALLBACK RECOMPUTE v3 (2026-11-19, the (λ31)/(r2) unit) — the
main-agent second hand for the probe-32 design tables, run
BEFORE the registered probe-32 run per the twice-hand
discipline (the e48 pattern). FRESH x-space Cramer code,
disjoint from the probe builders: entries as (gradient(t),
const(t)) pairs evaluated exactly (Fraction); the k = 1 node
margin by the μ2p candidate generator (the interval ends +
the pairwise tie crossings, PROVED for all k in (λ22)); the
k = 0 leaf by the full 3×3 Cramer solve with an RREF
consistency check for the rank-2 cases.

DATED CONVENTION NOTE (v3; from the probe-22 N22-6b corner
registration and the probe-28/29 table semantics, verified
first-hand): the registered k = 1 margin is the max over the
LP DOMAIN (slice ∩ box) of the kept-min — None iff the
domain is empty — while dim comes from the REGION (domain ∩
{kept matrix ≥ 0}) — None iff the region is empty. Where the
region is empty but the domain is not, the registered margin
is the (negative) domain max (e.g. NFM_TAB[−1] up = JF at
the w=0 corner). v1/v2 of this file computed the margin over
the region — WRONG at exactly those cells.

DATED ANCHOR NOTE (v3): probe 22's NFM/NGM tables are the
N_F/N_G = {A,F}/{A,G} nodes (the walk root's children), NOT
the {B,F}/{B,G} (C)-nodes; the (λ27) mirror law L1 sanctions
equality on the up-alive cells only (the down/dead cells
diverge: the {A,·} slice always meets the box, so its
domain-margin is defined, while the {B,·} slice exits). The
D4 {B,F}/{B,G} parent anchors are therefore the probe-28
registered tables (embedded below as D4_BFM/D4_BFD/D4_BGM/
D4_BGD, read first-hand), with the mirror law itself
machine-checked (scoped) in the F-4m block. The leaf tables
(LFM/LGM) are pin-set determined and stay valid as cited.

DATED CATCH NOTE (v3): the design draft's T2 row for the
2−x₂ boundary pin originally read β* = −4 — WRONG: at the
pin leaf point (−6,2,−2) the KEPT entry A = x₁−x₂ = −8 is
negative and binds, so β* = −8 (and 2−x₁ = 8, not 10).
Caught by this fallback pre-registration = design-catch
#24 (the (λ29) 23rd-catch precedent); the draft carries the
dated correction. The x1m row (β* = −4 via x₂+2 = −4, with
A = +8 kept) was CONFIRMED correct.

Anchors cited from the frozen probe-22 tables (live import),
the probe-28 {B,F}/{B,G} tables, the probe-29 D6 tables,
and the (λ29)/(λ30) D7/D8 rows (each verified first-hand in
the design draft §6). No pre-registered count contract (the
fallback's own harness); any FAIL printed and counted.

The claims verified (math/notes/M007-probe32-design-draft.md
§4 T1–T4, §2 Q1′/Q2/Q3):
  F-1  the {B,F} θ₀ node: V = 0, dim 0, the dropped set
       {x₃+2}, the attainer p* = (−2,−2,−2), A vanishing at
       p* with nonzero restricted slope (±2), G = 2 at p*,
       the vanishing kept set at p* {A, x₁+2, x₂+2} — all
       four c₀ for D4, D6, D7; the D4-{B,G}/{A,G} θ₀ cells
       (attesters + vanishing sets); the D8-{A,E1} contrast
       (V = 1, dim 1, region w-ends {0,2}, dropped
       {B, x₂+2}).
  F-2  the third-pin census at {B,F} (8 pins): the solve
       verdicts, the points, the ranks, the per-pin kept
       lists, β* (x2m: −8), the dichotomy, the all-≤0
       absence.
  F-3  the D8-{A,E1} census (8 pins) + the dichotomy.
  F-4  the T4 chains: margins + dims at all 5 t × 4 c₀,
       parents and children, vs the anchors (D4-{B,F} AND
       D4-{B,G}); the mirror law L1 (scoped) + its
       registered divergences; the closed-form spot checks;
       the quiet-flip / W-jump / death flags (jump ratios
       > 2, quiet ≤ 2 — the registered jump ratios at t=1/2
       are 15/4 and 13/4); the P4 implication census.
"""
from fractions import Fraction as F
import sys

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
C0S = (F(2), F(0), F(-1), F(-2))
WALLS = ('x1p', 'x2p', 'x3p', 'x1m', 'x2m', 'x3m')
TSNZ = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))

PASS = 0
FAIL = 0
FAILURES = []


def check(law, desc, ok, expected=None, got=None):
    global PASS, FAIL
    if ok:
        PASS += 1
    else:
        FAIL += 1
        FAILURES.append('%s | %s | expected %s | got %s'
                        % (law, desc, expected, got))


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def entries(fam, c0):
    """name -> (grad_fn(t), const_fn(t)); entry(x,t) = grad.x + const."""
    if fam in ('D4', 'D8'):
        E = {
            'A': (lambda t: (1, -1, 0), lambda t: F(0)),
            'B': (lambda t: (-1, -1, t), lambda t: -4 + 2 * t + c0 * t),
            'F': (lambda t: (0, 0, 1), lambda t: 2 - t),
            'G': (lambda t: (0, 0, -1), lambda t: -t),
        }
    elif fam == 'D6':
        E = {
            'A': (lambda t: (1, -1, 0), lambda t: F(0)),
            'B': (lambda t: (-1, -1, 0),
                  lambda t: -4 + (1 + c0) * t * t),
            'F': (lambda t: (0, 0, 1), lambda t: 2 - t),
            'G': (lambda t: (0, 0, -1), lambda t: -t),
        }
    elif fam == 'D7':
        E = {
            'A': (lambda t: (1, -1, 0), lambda t: F(0)),
            'B': (lambda t: (-1, -1, t), lambda t: -4 + 2 * t + c0 * t),
            'F': (lambda t: (0, 0, 1), lambda t: F(2)),
            'G': (lambda t: (0, 0, 0), lambda t: 2 - t),
        }
    else:
        raise ValueError(fam)
    E['x1p'] = (lambda t: (1, 0, 0), lambda t: F(2))
    E['x2p'] = (lambda t: (0, 1, 0), lambda t: F(2))
    E['x3p'] = (lambda t: (0, 0, 1), lambda t: F(2))
    E['x1m'] = (lambda t: (-1, 0, 0), lambda t: F(2))
    E['x2m'] = (lambda t: (0, -1, 0), lambda t: F(2))
    E['x3m'] = (lambda t: (0, 0, -1), lambda t: F(2))
    return E


def ev(E, name, x, t):
    g, c = E[name]
    return dot3(g(t), x) + c(t)


def slice_line(E, pins, t):
    """The line {p1 = p2 = 0}: (q, d), the line = q + s*d; or None."""
    g1, c1 = E[pins[0]][0](t), E[pins[0]][1](t)
    g2, c2 = E[pins[1]][0](t), E[pins[1]][1](t)
    d = cross3(g1, g2)
    if d == (0, 0, 0):
        return None
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        det = g1[i] * g2[j] - g1[j] * g2[i]
        if det != 0:
            rhs1, rhs2 = -c1, -c2
            a = (rhs1 * g2[j] - rhs2 * g1[j]) / det
            b = (g1[i] * rhs2 - g2[i] * rhs1) / det
            q = [F(0), F(0), F(0)]
            q[i], q[j] = a, b
            return tuple(q), d
    return None


def node_k1(E, pins, t):
    """(margin, dim, dom, region, kept_forms, dropped) at the k=1 node.

    The registered convention (the v3 dated note): the margin
    is the μ2p candidate max over the LP DOMAIN (slice ∩
    box) of the kept-min — None iff the domain is empty; dim
    from the REGION (domain ∩ {kept matrix ≥ 0}) — None iff
    the region is empty.
    """
    L = slice_line(E, pins, t)
    if L is None:
        return (None, None, None, None, None, None)
    q, d = L
    forms = {}
    for name in E:
        if name in pins:
            continue
        g, c = E[name]
        a = dot3(g(t), q) + c(t)
        b = dot3(g(t), d)
        if a == 0 and b == 0:
            continue  # line-level dropped
        forms[name] = (a, b)
    dropped = frozenset(n for n in E
                        if n not in pins and n not in forms)
    # LP domain: kept walls >= 0
    dlo, dhi = None, None
    dom_ok = True
    for w in WALLS:
        if w in pins or w not in forms:
            continue  # pinned (enforced by the slice) or dropped
        a, b = forms[w]
        if b == 0:
            if a < 0:
                dom_ok = False
        elif b > 0:
            s = -a / b
            dlo = s if dlo is None else max(dlo, s)
        else:
            s = -a / b
            dhi = s if dhi is None else min(dhi, s)
    if not dom_ok or dlo is None or dhi is None or dlo > dhi:
        return (None, None, None, None, forms, dropped)
    # region: kept matrix >= 0 on the domain
    rlo, rhi = dlo, dhi
    reg_ok = True
    for name in ('A', 'B', 'F', 'G'):
        if name in pins or name not in forms:
            continue
        a, b = forms[name]
        if b == 0:
            if a < 0:
                reg_ok = False
        elif b > 0:
            rlo = max(rlo, -a / b)
        else:
            rhi = min(rhi, -a / b)
    if not reg_ok or rlo > rhi:
        region = None
        dim = None
    else:
        region = (rlo, rhi)
        dim = 0 if rlo == rhi else 1
    # margin: the mu2p candidate max over the DOMAIN
    def val(s):
        return min(a + b * s for (a, b) in forms.values())
    cands = [dlo, dhi]
    names = sorted(forms)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            ai, bi = forms[names[i]]
            aj, bj = forms[names[j]]
            if bi != bj:
                s = (aj - ai) / (bi - bj)
                if dlo <= s <= dhi:
                    cands.append(s)
    m = max(val(s) for s in cands)
    return (m, dim, (dlo, dhi), region, forms, dropped)


def solve3(E, pins, t):
    """('OK', x) | ('DEGEN',) | ('NOSOLVE',)."""
    rows = []
    for p in pins:
        g, c = E[p]
        rows.append((g(t), -c(t)))
    G = [r[0] for r in rows]
    rhs = [r[1] for r in rows]
    det = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
           - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
           + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
    if det != 0:
        x = []
        for col in range(3):
            Gc = [list(g) for g in G]
            for i in range(3):
                Gc[i][col] = rhs[i]
            x.append((Gc[0][0] * (Gc[1][1] * Gc[2][2] - Gc[1][2] * Gc[2][1])
                      - Gc[0][1] * (Gc[1][0] * Gc[2][2] - Gc[1][2] * Gc[2][0])
                      + Gc[0][2] * (Gc[1][0] * Gc[2][1] - Gc[1][1] * Gc[2][0]))
                     / det)
        return ('OK', tuple(x))
    M = [list(g) + [r] for (g, r) in rows]
    piv = 0
    for col in range(3):
        r = None
        for i in range(piv, 3):
            if M[i][col] != 0:
                r = i
                break
        if r is None:
            continue
        M[piv], M[r] = M[r], M[piv]
        pv = M[piv][col]
        M[piv] = [v / pv for v in M[piv]]
        for i in range(3):
            if i != piv and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[piv])]
        piv += 1
    for i in range(piv, 3):
        if M[i][3] != 0:
            return ('NOSOLVE',)
    return ('DEGEN',)


def leaf_k0(E, pins, t):
    """(verdict, point, kept, beta, dim) at the k=0 leaf."""
    res = solve3(E, pins, t)
    if res[0] != 'OK':
        return (res[0], None, None, None, None)
    x = res[1]
    kept = {}
    for name in E:
        if name in pins:
            continue
        v = ev(E, name, x, t)
        if v != 0:
            kept[name] = v
    if not kept:
        return ('OK', x, kept, None, None)
    beta = min(kept.values())
    dim = None if any(v < 0 for v in kept.values()) else 0
    return ('OK', x, kept, beta, dim)


def in_region(E, parent_pins, x, t):
    """x in the parent's LP domain ∧ region (kept >= 0 at x)."""
    for w in WALLS:
        if w in parent_pins:
            continue
        if ev(E, w, x, t) < 0:
            return False
    L = slice_line(E, parent_pins, t)
    if L is None:
        return False
    q, d = L
    for name in ('A', 'B', 'F', 'G'):
        if name in parent_pins:
            continue
        g, c = E[name]
        a = dot3(g(t), q) + c(t)
        b = dot3(g(t), d)
        if a == 0 and b == 0:
            continue  # dropped line-level at the parent
        if ev(E, name, x, t) < 0:
            return False
    return True


def x_on_line(q, d, s):
    return tuple(q[i] + s * d[i] for i in range(3))


# ------------------------------------------------------------------
# cited anchors (verified first-hand in the design draft §6)
# ------------------------------------------------------------------
import importlib.util
spec = importlib.util.spec_from_file_location(
    'p22', 'm007_sidefree_probe22.py')
p22 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p22)

# the probe-28 registered D4 {B,F}/{B,G} tables (P28-3/P28-2),
# read first-hand; NOT the p22 NFM/NGM tables (those are the
# {A,F}/{A,G} walk children — see the dated anchor note)
D4_BFM = {F(2): (None, None, 0, F(3, 16), F(5, 12)),
          F(0): (None, None, 0, F(1, 48), F(1, 12)),
          F(-1): (None, None, 0, None, None),
          F(-2): (None, None, 0, None, None)}
D4_BFD = {F(2): (None, None, 0, 1, 1), F(0): (None, None, 0, 1, 1),
          F(-1): (None, None, 0, None, None),
          F(-2): (None, None, 0, None, None)}
D4_BGM = {F(2): (None, None, 0, F(5, 16), F(7, 12)),
          F(-1): (None, None, 0, F(1, 16), F(1, 12)),
          F(0): (None, None, 0, F(7, 48), F(1, 4)),
          F(-2): (None, None, 0, None, None)}
D4_BGD = {F(2): (None, None, 0, 1, 1), F(-1): (None, None, 0, 1, 1),
          F(0): (None, None, 0, 1, 1), F(-2): (None, None, 0, None, None)}

D6_PARENT_BF = {F(2): (None, None, 0, F(1, 16), F(1, 4)),
                F(0): (None, None, 0, F(1, 48), F(1, 12)),
                F(-1): (None, None, 0, 0, 0),
                F(-2): (None, None, 0, None, None)}
D6_DIMS_BF = {F(2): (None, None, 0, 1, 1), F(0): (None, None, 0, 1, 1),
              F(-1): (None, None, 0, 0, 0),
              F(-2): (None, None, 0, None, None)}
D6_PARENT_BG = {F(2): (F(1, 4), F(1, 16), 0, F(1, 16), F(1, 4)),
                F(0): (F(1, 12), F(1, 48), 0, F(1, 48), F(1, 12)),
                F(-1): (0, 0, 0, 0, 0),
                F(-2): (None, None, 0, None, None)}
D6_DIMS_BG = {F(2): (1, 1, 0, 1, 1), F(0): (1, 1, 0, 1, 1),
              F(-1): (0, 0, 0, 0, 0),
              F(-2): (None, None, 0, None, None)}
D6_LEAF_BF = {F(2): (F(-1, 2), F(-1, 4), 2, F(3, 32), F(3, 8)),
              F(0): (F(-1, 2), F(-1, 4), 2, F(1, 32), F(1, 8)),
              F(-1): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
              F(-2): (F(-1, 2), F(-1, 4), 2, F(-1, 32), F(-1, 8))}
D6_LDIMS_BF = {F(2): (None, None, 0, 0, 0), F(0): (None, None, 0, 0, 0),
               F(-1): (None, None, 0, 0, 0),
               F(-2): (None, None, 0, None, None)}
D6_LEAF_BG = {F(2): (F(3, 8), F(3, 32), 2, F(3, 32), F(3, 8)),
              F(0): (F(1, 8), F(1, 32), 2, F(1, 32), F(1, 8)),
              F(-1): (F(3, 2), F(7, 4), 2, F(3, 2), 1),
              F(-2): (F(-1, 8), F(-1, 32), 2, F(-1, 32), F(-1, 8))}
D6_LDIMS_BG = {F(2): (0, 0, 0, 0, 0), F(0): (0, 0, 0, 0, 0),
               F(-1): (0, 0, 0, 0, 0),
               F(-2): (None, None, 0, None, None)}
D7_PARENT_BF = {F(2): (None, None, 0, F(1, 6), F(1, 3)),
                F(0): (0, 0, 0, 0, 0),
                F(-1): (F(1, 6), F(1, 12), 0, None, None),
                F(-2): (F(1, 3), F(1, 6), 0, None, None)}
D7_DIMS_BF = {F(2): (None, None, 0, 1, 1), F(0): (0, 0, 0, 0, 0),
               F(-1): (1, 1, 0, None, None),
               F(-2): (1, 1, 0, None, None)}
D7_LEAF_BF = {F(2): (F(-1, 2), F(-1, 4), 2, F(1, 4), F(1, 2)),
              F(0): (F(5, 2), F(9, 4), 2, F(7, 4), F(3, 2)),
              F(-1): (F(1, 4), F(1, 8), 2, F(-1, 8), F(-1, 4)),
              F(-2): (F(1, 2), F(1, 4), 2, F(-1, 4), F(-1, 2))}
D7_LDIMS_BF = {F(2): (None, None, 0, 0, 0), F(0): (0, 0, 0, 0, 0),
               F(-1): (0, 0, 0, None, None),
               F(-2): (0, 0, 0, None, None)}

# ==================================================================
# F-1: the θ₀ structure census
# ==================================================================
for fam in ('D4', 'D6', 'D7'):
    for c0 in C0S:
        E = entries(fam, c0)
        m, dim, dom, region, forms, dropped = node_k1(E, ('B', 'F'), F(0))
        check('F-1', '%s {B,F} θ₀ margin == 0 (c0=%s)' % (fam, c0),
              m == 0, 0, m)
        check('F-1', '%s {B,F} θ₀ dim == 0 (c0=%s)' % (fam, c0),
              dim == 0, 0, dim)
        check('F-1', '%s {B,F} θ₀ dropped == {x3p} (c0=%s)' % (fam, c0),
              dropped == frozenset(('x3p',)), '{x3p}', sorted(dropped))
        if dim == 0 and region is not None:
            q, d = slice_line(E, ('B', 'F'), F(0))
            xatt = x_on_line(q, d, region[0])
            check('F-1', '%s {B,F} θ₀ attainer p* == (−2,−2,−2) (c0=%s)'
                  % (fam, c0), xatt == (-2, -2, -2), (-2, -2, -2), xatt)
            check('F-1', '%s {B,F} θ₀ A: 0 at p*, restricted slope ±2 (c0=%s)'
                  % (fam, c0), ev(E, 'A', xatt, F(0)) == 0
                  and forms['A'][1] != 0 and abs(forms['A'][1]) == 2,
                  '(0, ±2)', (ev(E, 'A', xatt, F(0)), forms['A'][1]))
            check('F-1', '%s {B,F} θ₀ G == 2 at p* (c0=%s)' % (fam, c0),
                  ev(E, 'G', xatt, F(0)) == 2, 2, ev(E, 'G', xatt, F(0)))
            van = sorted(n for n in forms
                         if ev(E, n, xatt, F(0)) == 0)
            check('F-1', '%s {B,F} θ₀ vanishing kept at p* == '
                  '[A,x1p,x2p] (c0=%s)' % (fam, c0),
                  van == ['A', 'x1p', 'x2p'], '[A,x1p,x2p]', van)
        else:
            check('F-1', '%s {B,F} θ₀ attainer unavailable (c0=%s)'
                  % (fam, c0), False, 'dim 0 region', (dim, region))
for c0 in C0S:
    E = entries('D4', c0)
    for pins, xatt_exp, van_exp, slope_name in (
            (('B', 'G'), (-2, -2, 0), ['A', 'x1p', 'x2p'], 'A'),
            (('A', 'G'), (-2, -2, 0), ['B', 'x1p', 'x2p'], 'B')):
        m, dim, dom, region, forms, dropped = node_k1(E, pins, F(0))
        check('F-1', 'D4 %s θ₀ margin == 0 (c0=%s)'
              % ('+'.join(pins), c0), m == 0, 0, m)
        check('F-1', 'D4 %s θ₀ dim == 0 (c0=%s)'
              % ('+'.join(pins), c0), dim == 0, 0, dim)
        if dim == 0 and region is not None:
            q, d = slice_line(E, pins, F(0))
            xatt = x_on_line(q, d, region[0])
            check('F-1', 'D4 %s θ₀ attainer == %s (c0=%s)'
                  % ('+'.join(pins), xatt_exp, c0),
                  xatt == xatt_exp, xatt_exp, xatt)
            check('F-1', 'D4 %s θ₀ %s slope nonzero at p* (c0=%s)'
                  % ('+'.join(pins), slope_name, c0),
                  ev(E, slope_name, xatt, F(0)) == 0
                  and forms[slope_name][1] != 0, '0, nonzero',
                  (ev(E, slope_name, xatt, F(0)), forms[slope_name][1]))
            van = sorted(n for n in forms
                         if ev(E, n, xatt, F(0)) == 0)
            check('F-1', 'D4 %s θ₀ vanishing kept at p* == %s (c0=%s)'
                  % ('+'.join(pins), van_exp, c0),
                  van == van_exp, van_exp, van)
        else:
            check('F-1', 'D4 %s θ₀ attainer unavailable (c0=%s)'
                  % ('+'.join(pins), c0), False, 'dim 0 region',
                  (dim, region))
for c0 in C0S:
    E = entries('D8', c0)
    m, dim, dom, region, forms, dropped = node_k1(E, ('A', 'x1p'), F(0))
    check('F-1', 'D8 {A,E1} θ₀ margin == 1 (c0=%s)' % c0, m == 1, 1, m)
    check('F-1', 'D8 {A,E1} θ₀ dim == 1 (c0=%s)' % c0, dim == 1, 1, dim)
    if dim == 1 and region is not None:
        q, d = slice_line(E, ('A', 'x1p'), F(0))
        ends = [x_on_line(q, d, region[0]), x_on_line(q, d, region[1])]
        wends = sorted(ev(E, 'x3p', xe, F(0)) for xe in ends)
        check('F-1', 'D8 {A,E1} θ₀ region w-ends == [0,2] (c0=%s)' % c0,
              wends == [F(0), F(2)], '[0,2]', wends)
    else:
        check('F-1', 'D8 {A,E1} θ₀ region unavailable (c0=%s)' % c0,
              False, 'dim 1 region', (dim, region))
    check('F-1', 'D8 {A,E1} θ₀ dropped == {B,x2p} (c0=%s)' % c0,
          dropped == frozenset(('B', 'x2p')), '{B,x2p}', sorted(dropped))

# ==================================================================
# F-2: the third-pin census at {B,F} (θ₀)
# ==================================================================
PINS_BF = ('B', 'F')
KEPT_INREG = {'G': F(2), 'x1m': F(4), 'x2m': F(4), 'x3m': F(4)}
KEPT_X1M = {'A': F(8), 'G': F(2), 'x1p': F(4), 'x2p': F(-4),
            'x2m': F(8), 'x3m': F(4)}
# design-catch #24: A = x1 − x2 = −8 is KEPT at the x2m pin leaf
# and binds; β* = −8 (the draft's original −4 was via x1p only)
KEPT_X2M = {'A': F(-8), 'G': F(2), 'x1p': F(-4), 'x2p': F(4),
            'x1m': F(8), 'x3m': F(4)}
CENSUS_BF = [
    # pin, verdict, expected beta, expected in-region, expected kept
    ('A', 'OK', F(2), True, KEPT_INREG),
    ('G', 'NOSOLVE', None, None, None),
    ('x1p', 'OK', F(2), True, KEPT_INREG),
    ('x2p', 'OK', F(2), True, KEPT_INREG),
    ('x3p', 'DEGEN', None, None, None),
    ('x1m', 'OK', F(-4), False, KEPT_X1M),
    ('x2m', 'OK', F(-8), False, KEPT_X2M),
    ('x3m', 'NOSOLVE', None, None, None),
]
for fam in ('D4', 'D6', 'D7'):
    E0 = entries(fam, F(0))
    for (pin, everd, ebeta, einreg, ekept) in CENSUS_BF:
        res = solve3(E0, (pin,) + PINS_BF, F(0))
        check('F-2', '%s pin %s verdict %s at θ₀' % (fam, pin, everd),
              res[0] == everd, everd, res[0])
        if everd == 'OK':
            v, x, kept, beta, dim = leaf_k0(E0, (pin,) + PINS_BF, F(0))
            check('F-2', '%s pin %s β* == %s' % (fam, pin, ebeta),
                  beta == ebeta, ebeta, beta)
            ir = in_region(E0, PINS_BF, x, F(0))
            check('F-2', '%s pin %s in-region == %s' % (fam, pin, einreg),
                  ir == einreg, einreg, ir)
            check('F-2', '%s pin %s dichotomy' % (fam, pin),
                  (beta > 0) == ir and beta != 0, 'β*>0 ⟺ in', (beta, ir))
            check('F-2', '%s pin %s kept == %s' % (fam, pin, ekept),
                  dict(kept) == ekept, ekept, dict(kept))
            check('F-2', '%s pin %s dim %s' % (fam, pin, 0 if ebeta > 0
                                               else None),
                  dim == (0 if ebeta > 0 else None),
                  0 if ebeta > 0 else None, dim)
# the boundary-pin leaf points
E0 = entries('D4', F(0))
for pin in ('A', 'x1p', 'x2p'):
    v, x, kept, beta, dim = leaf_k0(E0, (pin, 'B', 'F'), F(0))
    check('F-2', 'D4 pin %s leaf point == (−2,−2,−2)' % pin,
          x == (-2, -2, -2), (-2, -2, -2), x)
v, x, kept, beta, dim = leaf_k0(E0, ('x1m', 'B', 'F'), F(0))
check('F-2', 'D4 pin x1m leaf point == (2,−6,−2)',
      x == (2, -6, -2), (2, -6, -2), x)
check('F-2', 'D4 pin x1m kept x2p == −4', kept['x2p'] == -4, -4,
      kept['x2p'])
v, x, kept, beta, dim = leaf_k0(E0, ('x2m', 'B', 'F'), F(0))
check('F-2', 'D4 pin x2m leaf point == (−6,2,−2)',
      x == (-6, 2, -2), (-6, 2, -2), x)
check('F-2', 'D4 pin x2m kept A == −8 (design-catch #24)',
      kept['A'] == -8, -8, kept['A'])
check('F-2', 'D4 pin x2m kept x1p == −4', kept['x1p'] == -4, -4,
      kept['x1p'])
# the rank dets (of [∇pin; ∇B; ∇F] at θ₀)
DETS = {'A': -2, 'x1p': -1, 'x2p': 1, 'x1m': 1, 'x2m': -1}
for pin, edet in DETS.items():
    g = E0[pin][0](F(0))
    G = [g, (-1, -1, 0), (0, 0, 1)]
    det = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
           - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
           + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
    check('F-2', 'D4 pin %s rank det == %s' % (pin, edet),
          det == edet, edet, det)
# the x3p pin off θ₀: D4/D6 inconsistent; D7 rank-2 degenerate
for fam, everd in (('D4', 'NOSOLVE'), ('D6', 'NOSOLVE'),
                   ('D7', 'DEGEN')):
    E0 = entries(fam, F(0))
    res = solve3(E0, ('x3p', 'B', 'F'), F(1, 4))
    check('F-2', '%s pin x3p at t=1/4: %s' % (fam, everd),
          res[0] == everd, everd, res[0])

# ==================================================================
# F-3: the D8-{A,E1} census
# ==================================================================
PINS_AE = ('A', 'x1p')
CENSUS_AE = [
    ('B', 'DEGEN', None, None),
    ('F', 'OK', F(2), True),
    ('G', 'OK', F(2), True),
    ('x3p', 'OK', F(2), True),
    ('x2p', 'DEGEN', None, None),
    ('x1m', 'NOSOLVE', None, None),
    ('x2m', 'NOSOLVE', None, None),
    ('x3m', 'OK', F(-2), False),
]
E8 = entries('D8', F(0))
for (pin, everd, ebeta, einreg) in CENSUS_AE:
    res = solve3(E8, (pin,) + PINS_AE, F(0))
    check('F-3', 'D8 pin %s verdict %s' % (pin, everd),
          res[0] == everd, everd, res[0])
    if everd == 'OK':
        v, x, kept, beta, dim = leaf_k0(E8, (pin,) + PINS_AE, F(0))
        check('F-3', 'D8 pin %s β* == %s' % (pin, ebeta),
              beta == ebeta, ebeta, beta)
        ir = in_region(E8, PINS_AE, x, F(0))
        check('F-3', 'D8 pin %s in-region == %s' % (pin, einreg),
              ir == einreg, einreg, ir)
        check('F-3', 'D8 pin %s dichotomy' % pin,
              (beta > 0) == ir and beta != 0, 'β*>0 ⟺ in', (beta, ir))
v, x, kept, beta, dim = leaf_k0(E8, ('F',) + PINS_AE, F(0))
check('F-3', 'D8 L_F θ₀ point == (−2,−2,−2)', x == (-2, -2, -2),
      (-2, -2, -2), x)
check('F-3', 'D8 L_F kept == {G=2,x1m,x2m,x3m}',
      sorted(kept) == ['G', 'x1m', 'x2m', 'x3m'] and kept['G'] == 2,
      '{G=2,4,4,4}', dict(kept))
v, x, kept, beta, dim = leaf_k0(E8, ('G',) + PINS_AE, F(0))
check('F-3', 'D8 L_G θ₀ point == (−2,−2,0)', x == (-2, -2, 0),
      (-2, -2, 0), x)
check('F-3', 'D8 L_G kept == {F=2,x3p=2,x3m=2,x1m=4,x2m=4}',
      sorted(kept) == ['F', 'x1m', 'x2m', 'x3m', 'x3p']
      and kept['F'] == 2 and kept['x3p'] == 2 and kept['x3m'] == 2,
      '{F=2,x3p=2,x3m=2,4,4}', dict(kept))
v, x, kept, beta, dim = leaf_k0(E8, ('x3p',) + PINS_AE, F(0))
check('F-3', 'D8 {A,E1,x3p} θ₀ point == (−2,−2,−2)',
      x == (-2, -2, -2), (-2, -2, -2), x)
check('F-3', 'D8 {A,E1,x3p} kept == {G=2,x1m,x2m,x3m} (F drops)',
      sorted(kept) == ['G', 'x1m', 'x2m', 'x3m'] and kept['G'] == 2,
      '{G=2,4,4,4}', dict(kept))
v, x, kept, beta, dim = leaf_k0(E8, ('x3m',) + PINS_AE, F(0))
check('F-3', 'D8 pin x3m θ₀ point == (−2,−2,2)', x == (-2, -2, 2),
      (-2, -2, 2), x)
check('F-3', 'D8 pin x3m kept G == −2', kept['G'] == -2, -2, kept['G'])
check('F-3', 'D8 pin x3m dim None', dim is None, None, dim)

# the all-≤0 absence composite over both censused nodes
for fam, pins in (('D4', PINS_BF), ('D8', PINS_AE)):
    E0 = entries(fam, F(0))
    ok_all = True
    detail = []
    for name in sorted(E0):
        if name in pins:
            continue
        v, x, kept, beta, dim = leaf_k0(E0, (name,) + pins, F(0))
        if v != 'OK':
            detail.append((name, v))
            continue
        ir = in_region(E0, pins, x, F(0))
        if beta == 0 or (beta > 0) != ir or (dim == 0 and beta < 0):
            ok_all = False
        detail.append((name, beta, dim, ir))
    check('F-3', '%s census: no alive β*≤0; β*≠0; β*>0 ⟺ in-region'
          % fam, ok_all, 'clean', detail)

# ==================================================================
# F-4: the chains (parents + children vs the anchors)
# ==================================================================
def chain(fam, pins, leaf_pins, pam, pad, lam, lad, law):
    for c0 in C0S:
        E = entries(fam, c0)
        for i, t in enumerate(TS):
            m, dim, dom, region, forms, dropped = node_k1(E, pins, t)
            check(law, '%s %s margin (c0=%s,t=%s)'
                  % (fam, '+'.join(pins), c0, t),
                  m == pam[c0][i], pam[c0][i], m)
            check(law, '%s %s dim (c0=%s,t=%s)'
                  % (fam, '+'.join(pins), c0, t),
                  dim == pad[c0][i], pad[c0][i], dim)
            v, x, kept, beta, ldim = leaf_k0(E, leaf_pins, t)
            if v != 'OK':
                check(law, '%s %s leaf exists (c0=%s,t=%s)'
                      % (fam, '+'.join(leaf_pins), c0, t),
                      False, 'OK', v)
                continue
            check(law, '%s %s leaf margin (c0=%s,t=%s)'
                  % (fam, '+'.join(leaf_pins), c0, t),
                  beta == lam[c0][i], lam[c0][i], beta)
            check(law, '%s %s leaf dim (c0=%s,t=%s)'
                  % (fam, '+'.join(leaf_pins), c0, t),
                  ldim == lad[c0][i], lad[c0][i], ldim)


chain('D4', ('B', 'F'), ('A', 'B', 'F'), D4_BFM, D4_BFD,
      {c0: tuple(p22.LFM_TAB[c0][t] for t in TS) for c0 in C0S},
      {c0: tuple(p22.LFDIM[c0][t] for t in TS) for c0 in C0S},
      'F-4a')
chain('D4', ('B', 'G'), ('A', 'B', 'G'), D4_BGM, D4_BGD,
      {c0: tuple(p22.LGM_TAB[c0][t] for t in TS) for c0 in C0S},
      {c0: tuple(p22.LGDIM[c0][t] for t in TS) for c0 in C0S},
      'F-4a')
chain('D6', ('B', 'F'), ('A', 'B', 'F'),
      D6_PARENT_BF, D6_DIMS_BF, D6_LEAF_BF, D6_LDIMS_BF, 'F-4b')
chain('D6', ('B', 'G'), ('A', 'B', 'G'),
      D6_PARENT_BG, D6_DIMS_BG, D6_LEAF_BG, D6_LDIMS_BG, 'F-4c')
chain('D7', ('B', 'F'), ('A', 'B', 'F'),
      D7_PARENT_BF, D7_DIMS_BF, D7_LEAF_BF, D7_LDIMS_BF, 'F-4d')

# F-4m: the (λ27) mirror law L1, scoped as registered
for c0 in (F(2), F(0)):
    nf = tuple(p22.NFM_TAB[c0][t] for t in TS)
    check('F-4m', 'mirror {B,F} == NFM full row (c0=%s)' % c0,
          D4_BFM[c0] == nf, D4_BFM[c0], nf)
for c0 in (F(2), F(-1), F(0)):
    for t in (F(0), F(1, 4), F(1, 2)):
        check('F-4m', 'mirror {B,G} == NGM up-alive/θ₀ (c0=%s,t=%s)'
              % (c0, t),
              D4_BGM[c0][TS.index(t)] == p22.NGM_TAB[c0][t],
              D4_BGM[c0][TS.index(t)], p22.NGM_TAB[c0][t])
# the registered divergences: {B,·} dead-up where the {A,·}
# domain-margin is defined (and negative)
for c0 in (F(-1), F(-2)):
    check('F-4m', 'mirror divergence {B,F} up (c0=%s)' % c0,
          D4_BFM[c0][3] is None
          and p22.NFM_TAB[c0][F(1, 4)] is not None,
          'None vs JF<0', (D4_BFM[c0][3], p22.NFM_TAB[c0][F(1, 4)]))
check('F-4m', 'mirror divergence {B,G} up (c0=−2)',
      D4_BGM[F(-2)][3] is None
      and p22.NGM_TAB[F(-2)][F(1, 4)] is not None,
      'None vs J<0', (D4_BGM[F(-2)][3], p22.NGM_TAB[F(-2)][F(1, 4)]))

# the closed-form + flag spot checks
E = entries('D4', F(0))
for t in (F(1, 4), F(1, 2)):
    m, dim, dom, region, forms, dropped = node_k1(E, ('B', 'F'), t)
    check('F-4a', 'D4 {B,F} c0=0 m == t²/3 (t=%s)' % t,
          m == t * t / 3, t * t / 3, m)
    check('F-4a', 'D4 {B,F} c0=0 quiet: |m/t| == t/3 < 1 (t=%s)' % t,
          abs(m / t) == t / 3 and t / 3 < 1, t / 3, m / t)
    check('F-4a', 'D4 {B,F} c0=0 flip: dim 1 (t=%s)' % t, dim == 1,
          1, dim)
    v, x, kept, beta, dim = leaf_k0(E, ('A', 'B', 'F'), t)
    check('F-4a', 'D4 {A,B,F} c0=0 m1 == t²/2 up (t=%s)' % t,
          beta == t * t / 2, t * t / 2, beta)
    check('F-4a', 'D4 W-jump ratio |m1−2|/|t| > 2 (t=%s)' % t,
          abs(beta - 2) / abs(t) > 2, True, abs(beta - 2) / abs(t))
for t in (F(-1, 4), F(-1, 2)):
    v, x, kept, beta, dim = leaf_k0(E, ('A', 'B', 'F'), t)
    check('F-4a', 'D4 {A,B,F} c0=0 m1 == t < 0 down (t=%s)' % t,
          beta == t and t < 0, t, beta)
    check('F-4a', 'D4 leaf dim None down (t=%s)' % t, dim is None,
          None, dim)
# the exact (λ27) W-jump ratios (5, 9, 63/8, 15/4)
for t, er in ((F(-1, 2), 5), (F(-1, 4), 9), (F(1, 4), F(63, 8)),
              (F(1, 2), F(15, 4))):
    v, x, kept, beta, dim = leaf_k0(E, ('A', 'B', 'F'), t)
    check('F-4a', 'D4 W-jump ratio == %s (t=%s)' % (er, t),
          abs(beta - 2) / abs(t) == er, er, abs(beta - 2) / abs(t))
# the exact (λ27) {A,B,G} W-jump/death ratios (21/4,73/8,57/8,13/4)
for t, er in ((F(-1, 2), F(21, 4)), (F(-1, 4), F(73, 8)),
              (F(1, 4), F(57, 8)), (F(1, 2), F(13, 4))):
    v, x, kept, beta, dim = leaf_k0(E, ('A', 'B', 'G'), t)
    check('F-4a', 'D4 {A,B,G} ratio == %s (t=%s)' % (er, t),
          abs(beta - 2) / abs(t) == er, er, abs(beta - 2) / abs(t))
# D6-{B,F}
for c0 in (F(2), F(0)):
    E6 = entries('D6', c0)
    for t in (F(1, 4), F(1, 2)):
        m, dim, dom, region, forms, dropped = node_k1(E6, ('B', 'F'), t)
        check('F-4b', 'D6 {B,F} m == (1+c0)t²/3 (c0=%s,t=%s)' % (c0, t),
              m == (1 + c0) * t * t / 3, (1 + c0) * t * t / 3, m)
        check('F-4b', 'D6 {B,F} quiet: |m/t| < 1 (c0=%s,t=%s)'
              % (c0, t), abs(m / t) < 1, True, abs(m / t))
        check('F-4b', 'D6 {B,F} flip dim 1 (c0=%s,t=%s)' % (c0, t),
              dim == 1, 1, dim)
        v, x, kept, beta, dim = leaf_k0(E6, ('A', 'B', 'F'), t)
        check('F-4b', 'D6 leaf m1 == (1+c0)t²/2 (c0=%s,t=%s)'
              % (c0, t),
              beta == (1 + c0) * t * t / 2, (1 + c0) * t * t / 2, beta)
        check('F-4b', 'D6 W-jump ratio > 2 (c0=%s,t=%s)' % (c0, t),
              abs(beta - 2) / abs(t) > 2, True, abs(beta - 2) / abs(t))
    for t in (F(-1, 4), F(-1, 2)):
        v, x, kept, beta, dim = leaf_k0(E6, ('A', 'B', 'F'), t)
        check('F-4b', 'D6 leaf m1 == t < 0 down (c0=%s,t=%s)'
              % (c0, t), beta == t and t < 0, t, beta)
# D6-{B,G} both-sided + the frozen c0=−1 + the SMOOTH rows
for c0 in (F(2), F(0)):
    E6 = entries('D6', c0)
    for t in TSNZ:
        m, dim, dom, region, forms, dropped = node_k1(E6, ('B', 'G'), t)
        check('F-4c', 'D6 {B,G} m == (1+c0)t²/3 both (c0=%s,t=%s)'
              % (c0, t), m == (1 + c0) * t * t / 3,
              (1 + c0) * t * t / 3, m)
        check('F-4c', 'D6 {B,G} flip dim 1 both (c0=%s,t=%s)'
              % (c0, t), dim == 1, 1, dim)
        v, x, kept, beta, dim = leaf_k0(E6, ('A', 'B', 'G'), t)
        check('F-4c', 'D6 {A,B,G} m1 == (1+c0)t²/2 both (c0=%s,t=%s)'
              % (c0, t), beta == (1 + c0) * t * t / 2,
              (1 + c0) * t * t / 2, beta)
        check('F-4c', 'D6 {A,B,G} W-jump ratio > 2 (c0=%s,t=%s)'
              % (c0, t), abs(beta - 2) / abs(t) > 2, True,
              abs(beta - 2) / abs(t))
E6 = entries('D6', F(-1))
for t in TS:
    m, dim, dom, region, forms, dropped = node_k1(E6, ('B', 'G'), t)
    check('F-4c', 'D6 {B,G} c0=−1 frozen m == 0 (t=%s)' % t, m == 0,
          0, m)
    check('F-4c', 'D6 {B,G} c0=−1 frozen dim == 0 (t=%s)' % t,
          dim == 0, 0, dim)
    v, x, kept, beta, dim = leaf_k0(E6, ('A', 'B', 'G'), t)
    exp = 2 - 2 * t if t > 0 else (2 + t if t < 0 else 2)
    check('F-4c', 'D6 {A,B,G} c0=−1 smooth m1 (t=%s)' % t,
          beta == exp, exp, beta)
    if t != 0:
        r = abs(beta - 2) / abs(t)
        check('F-4c', 'D6 smooth ratio ∈ [1,2] (t=%s)' % t,
              F(1) <= r <= F(2), '1..2', r)
# D7
for c0 in (F(2), F(-1), F(-2)):
    E7 = entries('D7', c0)
    for t in TS:
        m, dim, dom, region, forms, dropped = node_k1(E7, ('B', 'F'), t)
        if m is None:
            check('F-4d', 'D7 {B,F} None row (c0=%s,t=%s)' % (c0, t),
                  dim is None, 'None', (m, dim))
        else:
            check('F-4d', 'D7 {B,F} m == c0t/3 (c0=%s,t=%s)'
                  % (c0, t), m == c0 * t / 3, c0 * t / 3, m)
E7 = entries('D7', F(0))
for t in TS:
    m, dim, dom, region, forms, dropped = node_k1(E7, ('B', 'F'), t)
    check('F-4d', 'D7 {B,F} c0=0 frozen m == 0 (t=%s)' % t, m == 0,
          0, m)
    check('F-4d', 'D7 {B,F} c0=0 frozen dim == 0 (t=%s)' % t,
          dim == 0, 0, dim)
    v, x, kept, beta, dim = leaf_k0(E7, ('A', 'B', 'F'), t)
    check('F-4d', 'D7 {A,B,F} c0=0 smooth m1 == 2−t (t=%s)' % t,
          beta == 2 - t, 2 - t, beta)
    if t != 0:
        check('F-4d', 'D7 c0=0 smooth ratio == 1 (t=%s)' % t,
              abs(beta - 2) / abs(t) == 1, 1, abs(beta - 2) / abs(t))
for c0 in C0S:
    E7 = entries('D7', c0)
    for t in TS:
        v, x, kept, beta, dim = leaf_k0(E7, ('A', 'B', 'F'), t)
        cand = [2 - t, 4]
        if c0 * t != 0:
            cand += [c0 * t / 2, 4 - c0 * t / 2]
        check('F-4d', 'D7 leaf closed form (c0=%s,t=%s)' % (c0, t),
              beta == min(cand), min(cand), beta)

# the P4 implication census over the (r2) cells:
# leaf quiet-W (no W-jump ratio > 2, no death) ⟹ parent non-flip
def parent_flips(fam, c0):
    E = entries(fam, c0)
    d0 = node_k1(E, ('B', 'F'), F(0))[1]
    for t in (F(1, 4), F(-1, 4)):
        d = node_k1(E, ('B', 'F'), t)[1]
        if d != d0:
            return True
    return False


for fam, c0 in (('D4', F(0)), ('D6', F(2)), ('D6', F(0)),
                ('D6', F(-1)), ('D7', F(2)), ('D7', F(0)),
                ('D7', F(-1)), ('D7', F(-2))):
    E = entries(fam, c0)
    quiet = True
    for t in (F(1, 4), F(-1, 4)):
        v, x, kept, beta, dim = leaf_k0(E, ('A', 'B', 'F'), t)
        if v != 'OK' or beta is None:
            quiet = False
            break
        if beta < 0 or dim is None:
            quiet = False  # death
            break
        if abs(beta - 2) / abs(t) > 2:
            quiet = False  # W-jump (the swallow-sense firing)
            break
    if quiet:
        pf = parent_flips(fam, c0)
        check('F-4p4', '%s c0=%s P4: leaf quiet ⟹ parent non-flip'
              % (fam, c0), not pf, 'non-flip', pf)
    else:
        check('F-4p4', '%s c0=%s P4: leaf fires-W (no demand)'
              % (fam, c0), True, True, None)

print('E49 FALLBACK RECOMPUTE: PASS %d, FAIL %d' % (PASS, FAIL))
for f in FAILURES:
    print('FAIL:', f)
sys.exit(0 if FAIL == 0 else 1)
