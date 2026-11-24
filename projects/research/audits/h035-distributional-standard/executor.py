#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""executor.py — H035 distributional storage standard (frozen
prereg: audits/h035-distributional-standard/skeleton.md, commit
dbe6099 + the dated pre-run correction §12, BOTH frozen before this
run).

Exact per-cell rational L1 certificates under UNIFORM-on-B for two
pre-registered surrogate members (F0 = quantized exact median; F1 =
quantized exact-L2 affine, declared NOT L1-optimal), byte-priced
against the imported row-zero entropy floor. All Fractions on the
value path (floats raise); the one algebraic object (an irrational
median, a0+a1*sqrt(D)) is carried exactly in Quad arithmetic.

Cell-term convention (skeleton §12.3, verified first-hand):
subset_cells' term is the PRE-b3 composite; f's affine form on a
cell is term + b3 (P-TERM certifies vs net_eval at every polygon
vertex + the centroid).

17x17 grid convention (skeleton pins only "17x17"): the 17-lattice
F(-2) + F(4i, 16); the full 64x64 lattice is the imported
exp-024 probe grid CEN.GRID.

Substrates (sha-pinned at load, READ-ONLY):
  - wp-harness-protocol/executor.py 4c94b6a9390c8a7a (corpus
    rebuild, q_b, the certified-error instrument, net conventions);
  - exp-018-exact-rep-efficiency/reps.py 25b56075435dc402 (the
    certified partition: tropics/e2b/e4, masked_forms_direct,
    certified_box, subset_cells, net_eval);
  - results-wph.json (row zero: bytes_star_1_16, ent_bytes_b8, the
    exact per-b err curve + raw_bytes); results-wpp7.json
    (classification.const_tags).

ONE process, nice 19; exit 0 pass / 1 registered FAIL / 2 crash
(preserved in executor-CRASH.txt)."""

import hashlib
import json
import math
import os
import sys
import time
import traceback
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
F = Fraction

N_CHECKS = [0]
FAILS = []


def check(cond, msg):
    N_CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print(f"  FAIL  {msg}")
    return cond


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha16(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def _assert_load(name, path, pin):
    got = _sha16(path)
    if got != pin:
        raise RuntimeError(f"substrate sha mismatch {path}: {got} != {pin}")
    return _load(name, path)


WPH = _assert_load("wph", os.path.join(
    ROOT, "audits", "wp-harness-protocol", "executor.py"),
    "4c94b6a9390c8a7a")
R = _assert_load("reps", os.path.join(
    ROOT, "experiments", "exp-018-exact-rep-efficiency", "reps.py"),
    "25b56075435dc402")

rp = R.rp
CEN = WPH.CEN
q_b = WPH.q_b
build_ipnet = WPH.build_ipnet
certified_error = WPH.certified_error
quantize_layers = WPH.quantize_layers
canon_line = WPH.canon_line
EDGES = [(1, 0, 2), (1, 0, -2), (0, 1, 2), (0, 1, -2)]
BOX4 = [((F(1), F(0)), F(2)), ((F(-1), F(0)), F(2)),
        ((F(0), F(1)), F(2)), ((F(0), F(-1)), F(2))]
GATE = F(1, 16)
HALF_AREA = F(8)            # half of 16 — the median threshold
WPH_JSON = json.load(open(os.path.join(
    ROOT, "audits", "wp-harness-protocol", "results-wph.json")))
WPP7_JSON = json.load(open(os.path.join(
    ROOT, "audits", "wp-p7-canonical-form", "results-wpp7.json")))
CONST_TAGS = set(WPP7_JSON["classification"]["const_tags"])
assert len(CONST_TAGS) == 14


def _fx(v):
    """Value-path guard: floats raise, everything else -> Fraction."""
    if isinstance(v, float):
        raise TypeError(f"float on the value path: {v!r}")
    return F(v)


def sgn(v):
    if isinstance(v, Quad):
        return v.sgn()
    v = _fx(v)
    return (v > 0) - (v < 0)


def sqfree(n):
    n = abs(int(n))
    out = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            if e % 2:
                out *= p
        p += 1 if p == 2 else 2
    return out * n


class Quad:
    """Exact element a0 + a1*sqrt(D) of Q(sqrt(D)); D > 1 square-free
    when a1 != 0, D = 0 when a1 == 0 (rational). Closed under the
    +,-,*,/-by-rational the geometry needs; exact comparisons via
    field sign tests. Two nonzero-D Quads mix only with equal D
    (asserted; one net produces one D)."""

    __slots__ = ("a0", "a1", "D")

    def __init__(self, a0, a1=0, D=0):
        self.a0 = _fx(a0)
        self.a1 = _fx(a1)
        if self.a1 == 0:
            self.D = 0
        else:
            assert int(D) == D and D > 1 and sqfree(D) == D
            self.D = int(D)

    def cmp(self, t):
        """sign(self - t) for rational t."""
        t = _fx(t)
        u = self.a0 - t
        if self.a1 == 0:
            return (u > 0) - (u < 0)
        if u == 0:
            return (self.a1 > 0) - (self.a1 < 0)
        su = (u > 0) - (u < 0)
        sa = (self.a1 > 0) - (self.a1 < 0)
        if su == sa:
            return su
        d = u * u - self.a1 * self.a1 * self.D
        return su * ((d > 0) - (d < 0))

    def sgn(self):
        return self.cmp(0)

    def __add__(self, o):
        if isinstance(o, Quad):
            if o.a1 == 0:
                return Quad(self.a0 + o.a0, self.a1, self.D)
            if self.a1 != 0:
                assert self.D == o.D
            return Quad(self.a0 + o.a0, self.a1 + o.a1, o.D)
        return Quad(self.a0 + _fx(o), self.a1, self.D)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a0, -self.a1, self.D)

    def __sub__(self, o):
        if isinstance(o, Quad):
            return self + (-o)
        return self + (-_fx(o))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if isinstance(o, Quad):
            if o.a1 == 0:
                return Quad(self.a0 * o.a0, self.a1 * o.a0, self.D)
            if self.a1 != 0:
                assert self.D == o.D
            return Quad(self.a0 * o.a0 + self.a1 * o.a1 * o.D,
                        self.a0 * o.a1 + self.a1 * o.a0, o.D)
        o = _fx(o)
        return Quad(self.a0 * o, self.a1 * o, self.D)

    __rmul__ = __mul__

    def __truediv__(self, o):
        if isinstance(o, Quad):
            assert o.a1 == 0, "Quad/Quad not on the value path"
            o = o.a0
        o = _fx(o)
        assert o != 0
        return Quad(self.a0 / o, self.a1 / o, self.D)

    def __abs__(self):
        return self if self.cmp(0) >= 0 else -self

    def key(self):
        return (self.a0, self.a1, self.D)

    def __str__(self):
        if self.a1 == 0:
            return str(self.a0)
        return f"Quad({self.a0},{self.a1},{self.D})"


def quad_roots(A, B, C):
    """Exact roots of A t^2 + B t + C = 0 (A,B,C Fractions).
    Returns a list of Fractions and/or Quads."""
    if A == 0:
        if B == 0:
            return []
        return [(-C) / B]
    disc = B * B - 4 * A * C
    if disc < 0:
        return []
    if disc == 0:
        return [F(-B, 1) / (2 * A)]
    p, q = disc.numerator, disc.denominator
    n = p * q
    r = math.isqrt(n)
    if r * r == n:
        s = F(r, q)
        return [(F(-B) + s) / (2 * A), (F(-B) - s) / (2 * A)]
    sf = sqfree(n)
    k = math.isqrt(n // sf)
    # sqrt(disc) = sqrt(n)/q = k*sqrt(sf)/q
    return [Quad(F(-B) / (2 * A), F(k, 2 * A * q), sf),
            Quad(F(-B) / (2 * A), F(-k, 2 * A * q), sf)]


def quad_from_3pts(p1, p2, p3):
    """The exact quadratic through 3 (t, m) points; returns
    (A, B, C) with Q(t) = A t^2 + B t + C (Lagrange)."""
    (t1, m1), (t2, m2), (t3, m3) = p1, p2, p3
    A = ((m3 - m2) / (t3 - t2) - (m2 - m1) / (t2 - t1)) / (t3 - t1)
    B = (m2 - m1) / (t2 - t1) - A * (t1 + t2)
    C = m1 - A * t1 * t1 - B * t1
    return A, B, C


# ---- polygon machinery (Fraction or Quad vertices) ----------------------

def cons_vertices(cons):
    """All feasible pairwise intersections of the constraint lines
    (a.x <= b) — the vertices of the convex polygon; None if < 3 or
    degenerate. Sorted CCW by an exact pivot/polar comparator."""
    pts = []
    for (a, b), (c, d) in combinations(cons, 2):
        det = a[0] * c[1] - a[1] * c[0]
        if det == 0:
            continue
        x = _fx((b * c[1] - a[1] * d) / det)
        y = _fx((a[0] * d - b * c[0]) / det)
        if all(_fx(a2[0]) * x + _fx(a2[1]) * y <= _fx(b2)
               for (a2, b2) in cons):
            pts.append((x, y))
    pts = sorted(set(pts))
    if len(pts) < 3:
        return None
    px = min(pts, key=lambda v: (v[1], v[0]))

    def before(o, q):
        co = (o[0] - px[0], o[1] - px[1])
        cq = (q[0] - px[0], q[1] - px[1])
        cr = co[0] * cq[1] - co[1] * cq[0]
        if cr > 0:
            return True
        if cr < 0:
            return False
        return (co[0] * co[0] + co[1] * co[1]) < \
               (cq[0] * cq[0] + cq[1] * cq[1])

    rest = [p for p in pts if p != px]
    ordered = []
    while rest:
        best = rest[0]
        for q in rest[1:]:
            if before(q, best):
                best = q
        ordered.append(best)
        rest.remove(best)
    poly = [px] + ordered
    n = len(poly)
    for i in range(n):
        v1 = poly[i]
        v2 = poly[(i + 1) % n]
        v3 = poly[(i + 2) % n]
        cr = ((v2[0] - v1[0]) * (v3[1] - v2[1])
              - (v2[1] - v1[1]) * (v3[0] - v2[0]))
        if cr < 0:
            return None
    if poly_area(poly) == 0:
        return None
    return poly


def clip_le(poly, a, b):
    """Sutherland-Hodgman: keep {x : a.x <= b}; a a rational pair,
    b a Fraction or a Quad (the ONE-clip algebraic path: the
    denominator below is always rational — asserted)."""
    if not poly:
        return []
    a0, a1 = _fx(a[0]), _fx(a[1])
    out = []
    n = len(poly)
    for i in range(n):
        P = poly[i]
        Qn = poly[(i + 1) % n]
        fP = a0 * P[0] + a1 * P[1] - b
        fQ = a0 * Qn[0] + a1 * Qn[1] - b
        sP, sQ = sgn(fP), sgn(fQ)
        if sP <= 0:
            out.append(P)
        if sP * sQ < 0:
            den = fQ - fP
            if isinstance(den, Quad):
                assert den.a1 == 0
                den = den.a0
            t = (-fP) / den
            out.append((P[0] + t * (Qn[0] - P[0]),
                        P[1] + t * (Qn[1] - P[1])))
    seen = set()
    res = []
    for v in out:
        k = (v[0].key() if isinstance(v[0], Quad) else v[0],
             v[1].key() if isinstance(v[1], Quad) else v[1])
        if k not in seen:
            seen.add(k)
            res.append(v)
    return res


def fan_tri(poly):
    for i in range(1, len(poly) - 1):
        yield poly[0], poly[i], poly[i + 1]


def poly_area(poly):
    """Exact area via fan triangulation (CCW -> positive)."""
    if len(poly) < 3:
        return F(0)
    tot = F(0)
    for p0, p1, p2 in fan_tri(poly):
        tot += ((p1[0] - p0[0]) * (p2[1] - p0[1])
                - (p1[1] - p0[1]) * (p2[0] - p0[0])) / 2
    return tot


def poly_moments(poly):
    """(int 1, int x, int y, int x^2, int xy, int y^2) — Fractions
    (rational polygons only), via the reference-triangle expansion
    (u,v >= 0, u+v <= 1; int u = int v = 1/6, int u^2 = int v^2 =
    1/12, int uv = 1/24, dA = J du dv)."""
    m = [F(0)] * 6
    for p0, p1, p2 in fan_tri(poly):
        J = ((p1[0] - p0[0]) * (p2[1] - p0[1])
             - (p1[1] - p0[1]) * (p2[0] - p0[0]))
        x0, y0 = _fx(p0[0]), _fx(p0[1])
        d1x, d1y = _fx(p1[0]) - x0, _fx(p1[1]) - y0
        d2x, d2y = _fx(p2[0]) - x0, _fx(p2[1]) - y0
        m[0] += J / 2
        m[1] += J * (x0 + p1[0] + p2[0]) / 6
        m[2] += J * (y0 + p1[1] + p2[1]) / 6
        m[3] += J * (x0 * x0 / 2
                     + x0 * (d1x + d2x) / 3
                     + d1x * d1x / 12 + d2x * d2x / 12
                     + 2 * d1x * d2x / 24)
        m[4] += J * (x0 * y0 / 2
                     + (x0 * d1y + y0 * d1x) / 6
                     + (x0 * d2y + y0 * d2x) / 6
                     + d1x * d1y / 12 + d2x * d2y / 12
                     + (d1x * d2y + d2x * d1y) / 24)
        m[5] += J * (y0 * y0 / 2
                     + y0 * (d1y + d2y) / 3
                     + d1y * d1y / 12 + d2y * d2y / 12
                     + 2 * d1y * d2y / 24)
    return tuple(m)


def poly_int_affine(poly, c0, c1, cb):
    """int (c0 x + c1 y + cb) over the polygon; cb may be a Quad."""
    c0, c1 = _fx(c0), _fx(c1)
    if not isinstance(cb, Quad):
        cb = _fx(cb)
    if len(poly) < 3:
        return F(0)
    tot = F(0)
    for p0, p1, p2 in fan_tri(poly):
        J = ((p1[0] - p0[0]) * (p2[1] - p0[1])
             - (p1[1] - p0[1]) * (p2[0] - p0[0]))
        h0 = c0 * p0[0] + c1 * p0[1] + cb
        h1 = c0 * p1[0] + c1 * p1[1] + cb
        h2 = c0 * p2[0] + c1 * p2[1] + cb
        tot += J * (h0 + h1 + h2) / 6
    return tot


def poly_int_abs_affine(poly, c0, c1, cb):
    """int |c0 x + c1 y + cb| over the polygon: split by the zero
    line (exact S-H clip both ways). cb may be a Quad (the ONE
    algebraic instantiation — the m* split)."""
    c0, c1 = _fx(c0), _fx(c1)
    if c0 == 0 and c1 == 0:
        cval = cb if isinstance(cb, Quad) else _fx(cb)
        return abs(cval) * poly_area(poly)
    if len(poly) < 3:
        return F(0)
    Pp = clip_le(poly, (-c0, -c1), cb)       # {h >= 0}: -c0 x - c1 y <= cb
    Pm = clip_le(poly, (c0, c1), -cb)        # {h <= 0}: c0 x + c1 y <= -cb
    return (poly_int_affine(Pp, c0, c1, cb)
            - poly_int_affine(Pm, c0, c1, cb))


# ---- the certified partition ---------------------------------------------

def term_value(term, v):
    return _fx(term[0]) * v[0] + _fx(term[1]) * v[1] + _fx(term[2])


def partition(net):
    """The exp-018 build loop (reps.py l.262-274) with the imported
    machinery; cells clipped to B; term + b3 (skeleton §12.3).
    Identical (cons, term) cells are deduplicated (zero-row layer-1
    units duplicate parents; distinct regions never merge)."""
    b3 = _fx(net.layers[2][1][0])
    sigma1 = R.tropics.net_sigma1(net)
    forms_all = R.tropics.masked_forms_direct(net)
    big, M = R.tropics.certified_box(net)
    outw = R.tropics.net_outw(net)
    live = [j for j in range(net.sizes[2]) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    seen = set()
    for s in sorted(forms_all.keys()):
        cons1 = R.e2b.unit_cons_from_state(sigma1, s) + big
        if R.e4.dim2d(cons1) != 2:
            continue
        cL, _ = R.tropics.subset_cells(forms_all[s], live, wF, cons1)
        for c in cL:
            poly = cons_vertices(list(c["cons"]) + BOX4)
            if poly is None:
                continue          # measure-zero cell (skeleton §3)
            term = (_fx(c["term"][0][0]), _fx(c["term"][0][1]),
                    _fx(c["term"][1]) + b3)
            key = (tuple(sorted((tuple(a), b)
                                for (a, b) in c["cons"])), term)
            if key in seen:
                continue
            seen.add(key)
            cells.append({"poly": poly, "term": term, "s": s,
                         "cons": list(c["cons"]),
                         "area": poly_area(poly)})
    return cells, big, M


def p_term_cells(cells, net):
    """P-TERM: term == net_eval at EVERY polygon vertex + the
    vertex centroid (byte-equal)."""
    for c in cells:
        cen = (sum(v[0] for v in c["poly"]) / len(c["poly"]),
               sum(v[1] for v in c["poly"]) / len(c["poly"]))
        for v in list(c["poly"]) + [cen]:
            if term_value(c["term"], v) != R.net_eval(net, v):
                return False
    return True


def p_cov_cells(cells):
    return sum((c["area"] for c in cells), F(0)) == 16


def measure(cells, t, flip=False):
    """measure(f <= t) = sum of clipped cell areas. The flip flag is
    the RED-median hook (skeleton §8.4): the SUPER-level set (the
    wrong inequality); never used on the production path."""
    t = _fx(t)
    tot = F(0)
    for c in cells:
        c0, c1, cb = c["term"]
        if c0 == 0 and c1 == 0:
            if (cb <= t) != flip:
                tot += c["area"]
            continue
        if flip:
            pc = clip_le(c["poly"], (-c0, -c1), cb - t)
        else:
            pc = clip_le(c["poly"], (c0, c1), t - cb)
        tot += poly_area(pc)
    return tot


def breakpoints(cells):
    V = set()
    for c in cells:
        for v in c["poly"]:
            V.add(term_value(c["term"], v))
    return sorted(V)


def _root_eq(a, b):
    """Value equality of two roots (both Quads; rationals have
    a1 == 0)."""
    if a.a1 == 0 and b.a1 == 0:
        return a.a0 == b.a0
    if a.a1 == 0:
        return b.cmp(a.a0) == 0
    if b.a1 == 0:
        return a.cmp(b.a0) == 0
    return a.D == b.D and a.a0 == b.a0 and a.a1 == b.a1


def exact_median(cells, stats):
    """The smallest t with measure(f <= t) >= 8 — exact. Rational or
    Quad. P-MED-Q: the open-piece quadratic pinned by 3 OPEN points,
    guarded by a 4th; monotonicity asserted at the root."""
    V = breakpoints(cells)
    assert V, "empty partition"
    lo, hi = 0, len(V) - 1
    assert measure(cells, V[hi]) == 16
    while lo < hi:
        mid = (lo + hi) // 2
        if measure(cells, V[mid]) >= HALF_AREA:
            hi = mid
        else:
            lo = mid + 1
    i = lo
    m3 = measure(cells, V[i])
    if i == 0 or m3 == HALF_AREA:
        stats.append("bp")
        return V[i]
    t1, t3 = V[i - 1], V[i]
    m1 = measure(cells, t1)
    assert m1 < HALF_AREA
    # pin the OPEN-piece quadratic with 3 open points
    t2 = (t1 + t3) / 2
    m2 = measure(cells, t2)
    t4 = t1 + (t3 - t1) / 4
    m4 = measure(cells, t4)
    A, B, C = quad_from_3pts((t1, m1), (t2, m2), (t4, m4))
    t5 = t1 + 3 * (t3 - t1) / 4
    m5 = measure(cells, t5)
    check(A * t5 * t5 + B * t5 + C == m5,
          f"P-MED-Q 4th-point guard (piece ({t1},{t3}))")
    stats.append("quad" if A != 0 else "lin")
    roots = [r if isinstance(r, Quad) else Quad(r)
             for r in quad_roots(A, B, C - HALF_AREA)]
    pick = None
    for r in roots:
        if r.cmp(t1) > 0 and r.cmp(t3) < 0:
            if pick is None:
                pick = r
            else:
                assert _root_eq(r, pick), \
                    "two distinct roots inside the piece"
    if pick is None:
        # Q < 8 on the whole open piece: the crossing is the
        # breakpoint itself (a jump at V[i])
        stats.append("jump")
        return V[i]
    dval = Quad(F(2 * A)) * pick + Quad(F(B))
    assert dval.sgn() >= 0, "decreasing at the median root"
    for r in roots:
        if _root_eq(r, pick):
            continue
        assert not (r.cmp(t1) > 0 and r.cmp(t3) < 0), \
            "both roots inside the piece"
    stats.append("root")
    return pick


def q_b_exact(m, b, vlo, vhi):
    """q_b of a Fraction or an irrational (Quad) median — exact
    integer search, the WP-H tie rule (ties toward +infinity)."""
    if not isinstance(m, Quad):
        return q_b(_fx(m), b)
    u = Quad(m.a0 * (1 << b), m.a1 * (1 << b), m.D)
    lo = math.floor((1 << b) * vlo) - 2
    hi = math.ceil((1 << b) * vhi) + 2
    a, c = lo, hi
    while a < c:
        mid = (a + c) // 2
        if u.cmp(F(2 * mid + 1, 2)) < 0:
            c = mid
        else:
            a = mid + 1
    k = a
    assert u.cmp(F(2 * k - 1, 2)) >= 0
    return F(k, 1 << b)


def member_bytes(b, np_):
    return (b * np_ + 7) // 8 + 1


def solve3(M, rhs):
    """Exact 3x3 Gaussian elimination (Fractions)."""
    M = [[_fx(x) for x in row] + [_fx(r)]
         for row, r in zip(M, rhs)]
    for col in range(3):
        piv = None
        for r in range(col, 3):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None, "singular normal equations"
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(3):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return [M[i][3] for i in range(3)]


def int_abs_total(cells, g0, g1, gb):
    """int_B |f - g| dA for the affine member g (exact)."""
    tot = F(0)
    for c in cells:
        tot += poly_int_abs_affine(c["poly"], c["term"][0] - g0,
                                   c["term"][1] - g1,
                                   c["term"][2] - gb)
    return tot


def net_members(cells, m_star, V, stats):
    """F0/F1 sweeps with exact certificates; returns (record,
    E0_val, E1_val). P-MOM: the partition's global moments must
    equal the exact Gram of {x,y,1} on B."""
    g = [F(0)] * 6
    int_f = int_fx = int_fy = F(0)
    for c in cells:
        mm = poly_moments(c["poly"])
        for k in range(6):
            g[k] += mm[k]
        t0, t1, tb = c["term"]
        int_f += poly_int_affine(c["poly"], t0, t1, tb)
        int_fx += t0 * mm[3] + t1 * mm[4] + tb * mm[1]
        int_fy += t0 * mm[4] + t1 * mm[5] + tb * mm[2]
    check(tuple(g) == (F(16), 0, 0, F(64, 3), 0, F(64, 3)),
          f"P-MOM global moments: {tuple(g)}")
    M = [[g[3], g[4], g[1]], [g[4], g[5], g[2]], [g[1], g[2], g[0]]]
    alpha, beta, gamma = solve3(M, [int_fx, int_fy, int_f])

    def E_abs(g0, g1, gb):
        return int_abs_total(cells, g0, g1, gb) / 16

    E_ideal_F0 = E_abs(0, 0, m_star)
    E_ideal_F1 = E_abs(alpha, beta, gamma)
    members = {}
    for name, np_, base in (
            ("F0", 1, lambda b: (F(0), F(0),
                                 q_b_exact(m_star, b, V[0], V[-1]))),
            ("F1", 3, lambda b: (q_b(alpha, b), q_b(beta, b),
                                 q_b(gamma, b)))):
        best = None
        for b in range(11):
            g0, g1, gb = base(b)
            E = E_abs(g0, g1, gb)
            by = member_bytes(b, np_)
            if E <= GATE and (best is None or by < best["bytes"]):
                best = {"b": b, "bytes": by, "E": str(E)}
        members[name] = best
    rec = {"fit": [str(alpha), str(beta), str(gamma)],
           "E0": str(E_ideal_F0), "E1": str(E_ideal_F1),
           "members": members}
    return rec, E_ideal_F0, E_ideal_F1


# ---- P-LINE / P-GRID ------------------------------------------------------

def frac_line_canon(a1, a2, c):
    """Canonicalize a rational line to the integer canon_line idiom."""
    a1, a2, c = _fx(a1), _fx(a2), _fx(c)
    if a1 == 0 and a2 == 0:
        if c < 0:
            raise RuntimeError(f"infeasible degenerate cons: {c}")
        return None
    den = a1.denominator
    den = den * a2.denominator // math.gcd(den, a2.denominator)
    den = den * c.denominator // math.gcd(den, c.denominator)
    return canon_line(int(a1 * den), int(a2 * den), int(c * den))


def p_line(cells, net, big):
    """Every canonicalized cons line is in the WP-H build_ipnet line
    set, the box edges, or the big-box lines."""
    A = build_ipnet(net.sizes, net.layers)
    allowed = set(A["lines"])
    for (a1, a2, c) in EDGES:
        allowed.add(canon_line(a1, a2, c))
    for (a, b) in big:
        allowed.add(frac_line_canon(a[0], a[1], b))
    for c in cells:
        for (a, b) in c["cons"]:
            cl = frac_line_canon(a[0], a[1], b)
            if cl is not None and cl not in allowed:
                return False
    return True


def p_grid(cells, net, grid):
    """Point-location routing vs net_eval (exact)."""
    bad = []
    for gx in grid:
        for gy in grid:
            p = (gx, gy)
            got = None
            for c in cells:
                ok = True
                for (a, b) in c["cons"]:
                    if _fx(a[0]) * p[0] + _fx(a[1]) * p[1] > _fx(b):
                        ok = False
                        break
                if ok:
                    got = term_value(c["term"], p)
                    break
            if got is None or got != R.net_eval(net, p):
                bad.append((str(p[0]), str(p[1])))
                if len(bad) > 4:
                    return bad
    return bad


def layer_cake_int_abs(cells, b3, V):
    """int_0^inf measure(|f-b3| > s) ds, exact: piecewise quadratics
    in s pinned by 3 points + a 4th-point guard (P-LC)."""
    S = sorted({abs(v - b3) for v in V} | {F(0)})

    def mv(s):
        return (16 - measure(cells, b3 + s)) + measure(cells, b3 - s)

    total = F(0)
    for s0, s1 in zip(S, S[1:]):
        if s1 == s0:
            continue
        h = s1 - s0
        m0 = mv(s0)
        m1 = mv(s0 + h / 2)
        m2 = mv(s0 + h / 4)
        A, B, C = quad_from_3pts((s0, m0), (s0 + h / 2, m1),
                                 (s0 + h / 4, m2))
        t4 = s0 + 3 * h / 4
        check(A * t4 * t4 + B * t4 + C == mv(t4),
              "P-LC 4th-point guard")
        total += (A * (s1 ** 3 - s0 ** 3) / 3
                  + B * (s1 ** 2 - s0 ** 2) / 2
                  + C * (s1 - s0))
    return total


# ---- smoke battery --------------------------------------------------------

def hc_a_net():
    return rp.Net([2, 1, 1, 1],
                  [([[F(1), F(0)]], [F(0)]),
                   ([[F(1)]], [F(0)]),
                   ([[F(1)]], [F(0)])])


def hc_b_net():
    # The TENT f = 3 - |x-1| - |y-1| (skeleton §12.4: the literal
    # §7 construction — W2 = (-1,-1,-1,-1), W3 = [[1]] — computes
    # f == 3 identically, since z = -(|x-1|+|y-1|) <= 0 makes
    # relu(z) = 0; the pins describe the tent, whose correct
    # construction is W2 = (1,1,1,1), W3 = [[-1]]).
    return rp.Net([2, 4, 1, 1],
                  [([[F(1), F(0)], [F(-1), F(0)],
                     [F(0), F(1)], [F(0), F(-1)]],
                    [F(-1), F(1), F(-1), F(1)]),
                   ([[F(1), F(1), F(1), F(1)]], [F(0)]),
                   ([[F(-1)]], [F(3)])])


def hc_d_net():
    return rp.Net([2, 1, 1, 1],
                  [([[F(0), F(0)]], [F(0)]),
                   ([[F(0)]], [F(0)]),
                   ([[F(1)]], [F(5, 8)])])


def smoke_battery():
    tag = "SMOKE"
    # ---- HC-DIST-A: relu(x1) --------------------------------------------
    netA = hc_a_net()
    cellsA, _, _ = partition(netA)
    check(len(cellsA) == 2, f"{tag} HC-A: 2 cells (got {len(cellsA)})")
    check(p_cov_cells(cellsA), f"{tag} HC-A P-COV")
    check(p_term_cells(cellsA, netA), f"{tag} HC-A P-TERM")
    int_f = sum((poly_int_affine(c["poly"], *c["term"])
                 for c in cellsA), F(0))
    check(int_f == 8, f"{tag} HC-A int f == 8 (got {int_f})")
    VA = breakpoints(cellsA)
    check(VA == [0, 2], f"{tag} HC-A breakpoints {{0,2}} (got {VA})")
    check(measure(cellsA, F(1, 2)) == 10,
          f"{tag} HC-A measure(1/2) == 10")
    check(measure(cellsA, F(3, 2)) == 14,
          f"{tag} HC-A measure(3/2) == 14")
    statsA = []
    mA = exact_median(cellsA, statsA)
    check(mA == 0 and not isinstance(mA, Quad),
          f"{tag} HC-A median == 0 (got {mA})")
    memA, E0A, E1A = net_members(cellsA, mA, VA, statsA)
    check(E0A == F(1, 2), f"{tag} HC-A E[|f-F0|] == 1/2 (got {E0A})")
    check(F(memA["fit"][0]) == F(1, 2) and F(memA["fit"][1]) == 0
          and F(memA["fit"][2]) == F(1, 2),
          f"{tag} HC-A F1 fit == (1/2,0,1/2) (got {memA['fit']})")
    check(E1A == F(1, 4), f"{tag} HC-A int|f-F1| == 4 (E == 1/4, "
          f"got {E1A})")
    check(memA["members"]["F1"] is None,
          f"{tag} HC-A F1 never certified (E_ideal 1/4 > 1/16)")
    # F1 at b=0 = (1,0,1): int|f-g| = 12 -> E = 3/4 (sweep checks
    # it directly):
    E_g = int_abs_total(cellsA, F(1), F(0), F(1)) / 16
    check(E_g == F(3, 4), f"{tag} HC-A E[|f-(x+1)|] == 3/4 (got {E_g})")

    # ---- HC-DIST-B: the tent (CORRECTED area pins, §12) ------------------
    netB = hc_b_net()
    cellsB, bigB, _ = partition(netB)
    check(len(cellsB) == 4, f"{tag} HC-B: 4 cells (got {len(cellsB)})")
    check(p_cov_cells(cellsB), f"{tag} HC-B P-COV")
    check(p_term_cells(cellsB, netB), f"{tag} HC-B P-TERM")
    int_f = sum((poly_int_affine(c["poly"], *c["term"])
                 for c in cellsB), F(0))
    check(int_f == 8, f"{tag} HC-B int f == 8 (got {int_f}) [§12]")
    check(measure(cellsB, F(2)) == 14, f"{tag} HC-B measure(2) == 14")
    check(measure(cellsB, F(3, 2)) == 12,
          f"{tag} HC-B measure(3/2) == 12")
    check(measure(cellsB, F(0)) == F(11, 2),
          f"{tag} HC-B measure(0) == 11/2")
    statsB = []
    mB = exact_median(cellsB, statsB)
    check(isinstance(mB, Quad) and mB.a0 == 5 and mB.a1 == -2
          and mB.D == 5,
          f"{tag} HC-B median == 5-2sqrt(5) (got {mB})")
    VB = breakpoints(cellsB)
    check(q_b_exact(mB, 0, VB[0], VB[-1]) == 1,
          f"{tag} HC-B q_0(m*) == 1")
    int_h = int_abs_total(cellsB, 0, 0, F(3))
    check(int_h == 40, f"{tag} HC-B int|f-3| == 40 (got {int_h}) [§12]")
    # Quad-split area conservation: P+ and P- tile B exactly
    tot = Quad(0)
    for c in cellsB:
        c0, c1, cb = c["term"]
        Pp = clip_le(c["poly"], (-c0, -c1), mB - cb)
        Pm = clip_le(c["poly"], (c0, c1), cb - mB)
        tot = tot + poly_area(Pp) + poly_area(Pm)
    check(tot.cmp(16) == 0, f"{tag} HC-B Quad-split area == 16")
    memB, E0B, E1B = net_members(cellsB, mB, VB, statsB)
    check(F(memB["fit"][2]) == F(1, 2),
          f"{tag} HC-B F1 gamma == 1/2 (got {memB['fit'][2]})")

    # ---- HC-DIST-C: q_b tie pins (WP-H HC4 verbatim) ---------------------
    check(q_b(F(1, 256), 0) == 0, f"{tag} HC-C q_0(1/256) == 0")
    check(q_b(F(1, 2), 0) == 1, f"{tag} HC-C q_0(1/2) == 1 (tie +inf)")
    check(q_b(F(-1, 2), 0) == 0, f"{tag} HC-C q_0(-1/2) == 0 (tie)")
    check(q_b(F(3, 4), 1) == 1, f"{tag} HC-C q_1(3/4) == 1")
    check(q_b(F(1, 3), 1) == F(1, 2), f"{tag} HC-C q_1(1/3) == 1/2")

    # ---- HC-DIST-D: constant net ----------------------------------------
    netD = hc_d_net()
    cellsD, _, _ = partition(netD)
    check(len(cellsD) == 1, f"{tag} HC-D: single cell (got {len(cellsD)})")
    check(p_term_cells(cellsD, netD), f"{tag} HC-D P-TERM")
    check(p_cov_cells(cellsD), f"{tag} HC-D P-COV")
    VD = breakpoints(cellsD)
    check(VD == [F(5, 8)], f"{tag} HC-D breakpoints {{5/8}}")
    statsD = []
    mD = exact_median(cellsD, statsD)
    check(mD == F(5, 8), f"{tag} HC-D median == 5/8 (got {mD})")
    memD, E0D, E1D = net_members(cellsD, mD, VD, statsD)
    f0b = memD["members"]["F0"]
    f1b = memD["members"]["F1"]
    check(f0b is not None and f0b["b"] == 3 and f0b["bytes"] == 2,
          f"{tag} HC-D F0 first certified b=3, 2 bytes (got {f0b})")
    check(f1b is not None and f1b["bytes"] == 3,
          f"{tag} HC-D F1 3 bytes (got {f1b})")
    check(E0D == 0 and E1D == 0, f"{tag} HC-D ideal E == 0")

    # ---- RED controls (each must fire; silence = FAIL) -------------------
    box = [(F(-2), F(-2)), (F(2), F(-2)), (F(2), F(2)), (F(-2), F(2))]
    bad_cell = {"poly": box, "term": (F(0), F(0), F(0)),
                "area": F(16), "s": None, "cons": []}
    check(not p_term_cells([bad_cell], netA),
          f"{tag} RED-partition fires (P-TERM must fail)")
    cellsA2, _, _ = partition(netA)
    cellsA2[1]["term"] = (cellsA2[1]["term"][0], cellsA2[1]["term"][1],
                          cellsA2[1]["term"][2] + F(1, 8))
    check(not p_term_cells(cellsA2, netA),
          f"{tag} RED-term fires (corrupted term must fail P-TERM)")
    cellsA3, _, _ = partition(netA)
    check(not p_cov_cells(cellsA3[:1]),
          f"{tag} RED-coverage fires (dropped cell: 8 != 16)")
    check(measure(cellsB, F(3, 2), flip=True) != 12,
          f"{tag} RED-median fires (flipped clip must miss the pin)")
    fired = 0
    for fn in (lambda: poly_int_affine(box, 0.5, 0, 0),
               lambda: measure([], 0.5),
               lambda: term_value((0.1, 0, 0), (F(0), F(0)))):
        try:
            fn()
        except TypeError:
            fired += 1
    check(fired == 3, f"{tag} RED-float fires 3/3 (got {fired})")


# ---- production -----------------------------------------------------------

def compute_production():
    rec = {"nets": {}, "pconst": None, "plc": None, "emp": None,
           "bars": None}
    frozen, trained, random = WPH.rebuild_corpus()
    WPH.loader_controls(frozen, trained, random)
    check(not WPH.FAILS, "P1-P4 loader controls (WP-H imported)")

    # P-CONST: certified_error(A, const f(0,0)) == 0 iff f is const
    # (P7 rule_C1 convention — the imported const_tags follow it).
    my_const = set()
    rand_const = set()
    for tag in sorted(trained) + sorted(random):
        net = trained[tag]["net"] if tag in trained \
            else random[tag]["net"]
        A = build_ipnet(net.sizes, net.layers)
        f0 = R.net_eval(net, (F(0), F(0)))
        C = build_ipnet([2, 0, 0, 1],
                        [([], []), ([], []), ([[]], [f0])])
        e, _ = certified_error(A, C)
        if e == 0:
            (my_const if tag in trained else rand_const).add(tag)
    # §12(5) correction 2026-11-22: the imported const_tags are the
    # 14 TRAINED-const tags; the comparison set is TRAINED-only.
    # (The pre-correction check required zero constant RANDOM nets —
    # false-fatal: 2/9 random nets are functionally constant,
    # verified first-hand rnd-a0-s0, rnd-a0-s2.)
    check(my_const == CONST_TAGS,
          f"P-CONST the 14 trained tags reproduce "
          f"(mine: {len(my_const)})")
    rec["pconst"] = {"n": len(my_const),
                     "ok": my_const == CONST_TAGS,
                     "random_const": sorted(rand_const)}

    # spot re-derivation of the imported curve (exact err strings)
    for tag in ("pwl3-a0-s0", "xor4-a1-s2"):
        net = trained[tag]["net"]
        A = build_ipnet(net.sizes, net.layers)
        for b in (0, 8):
            B = build_ipnet(net.sizes, quantize_layers(net.layers, b))
            e, _ = certified_error(A, B)
            imp = [r for r in WPH_JSON["trained"][tag]["curve"]
                   if r["b"] == b][0]["err"]
            check(str(e) == imp,
                  f"P-CONST spot {tag} b={b}: {e} vs {imp}")

    # P-EMP: census-mirror float use (declared): dyadic coordinates
    EMP = {}
    for task in CEN.TASKS:
        X, _ = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        X2, _ = CEN.make_task(task, 300, CEN.TASK_SEED[task])
        check(len(X) == 300, f"P-EMP {task} count == 300")
        check(X.tolist() == X2.tolist(),
              f"P-EMP {task} regeneration byte-identical")
        pts, dyad = [], True
        for row in X:
            fx, fy = F(float(row[0])), F(float(row[1]))
            for c in (fx, fy):
                d = c.denominator
                if d & (d - 1) or abs(c) > 2:
                    dyad = False
            pts.append((fx, fy))
        check(dyad, f"P-EMP {task} dyadic coords, |x| <= 2")
        EMP[task] = pts
    rec["emp"] = {"regen": "byte-identical", "dyadic": True,
                  "n": 300}

    # the fight set: 22 certified-nonconstant trained nets
    fight = [t for t in sorted(trained) if t not in CONST_TAGS]
    check(len(fight) == 22, f"fight set == 22 (got {len(fight)})")

    plc_done = False
    for tag in fight:
        net = trained[tag]["net"]
        cells, big, M = partition(net)
        check(p_cov_cells(cells), f"P-COV {tag}")
        check(p_term_cells(cells, net), f"P-TERM {tag}")
        check(p_line(cells, net, big), f"P-LINE {tag}")
        full = tag in ("pwl3-a0-s0", "fold-a1-s1", "bump-a0-s1")
        grid = CEN.GRID if full else \
            [F(-2) + F(4 * i, 16) for i in range(17)]
        bad = p_grid(cells, net, grid)
        check(not bad, f"P-GRID {tag} ({len(grid)}^2, {len(bad)} bad)")
        stats = []
        m = exact_median(cells, stats)
        V = breakpoints(cells)
        mem, E0v, E1v = net_members(cells, m, V, stats)
        tr = WPH_JSON["trained"][tag]
        ent16 = tr["bytes_star_1_16"]
        b8 = tr["ent_bytes_b8"]
        raw16 = min(r["raw_bytes"] for r in tr["curve"]
                    if F(r["err"]) <= GATE)
        bests = [mem["members"][k] for k in ("F0", "F1")]
        cands = [x for x in bests if x is not None]
        min_bytes = min((x["bytes"] for x in cands), default=None)
        beat = min_bytes is not None and min_bytes < ent16
        rel = False
        if cands:
            bb = min(cands, key=lambda x: x["bytes"])
            e_best = F(bb["E"])
            if isinstance(E0v, Quad):
                rel = E0v.cmp(e_best / 4) <= 0
            else:
                rel = e_best <= E0v / 4
        # empirical context (declared training distribution)
        task = tag.split("-")[0]
        vals = [R.net_eval(net, p) for p in EMP[task]]
        svals = sorted(vals)
        m_emp = (svals[149] + svals[150]) / 2
        E_emp_mE = sum((abs(v - m_emp) for v in vals), F(0)) / 300
        if isinstance(m, Quad):
            tot = Quad(0)
            for v in vals:
                tot = tot + abs(Quad(v) - m)
            E_emp_F0 = str(tot / 300)
        else:
            E_emp_F0 = str(sum((abs(v - m) for v in vals), F(0))
                           / 300)
        # P-LC on the declared net
        if tag == "xor4-a0-s0":
            b3v = _fx(net.layers[2][1][0])
            split = int_abs_total(cells, 0, 0, b3v)
            cake = layer_cake_int_abs(cells, b3v, V)
            check(split == cake,
                  f"P-LC {tag}: split == cake ({split} vs {cake})")
            rec["plc"] = {"net": tag, "split": str(split),
                          "cake": str(cake), "eq": split == cake}
            plc_done = True
        rec["nets"][tag] = {
            "ent16": ent16, "raw16": raw16, "b8": b8,
            "mstar": str(m), "ncells": len(cells),
            "med": "+".join(stats) if stats else "n/a",
            "E0": mem["E0"], "E1": mem["E1"], "fit": mem["fit"],
            "F0": mem["members"]["F0"], "F1": mem["members"]["F1"],
            "min": min_bytes, "beat": beat, "rel": rel,
            "empm": str(m_emp), "empE": str(E_emp_mE),
            "empE0": E_emp_F0}
    check(plc_done, "P-LC ran on xor4-a0-s0 (in the fight set)")

    nb = sum(1 for t in fight if rec["nets"][t]["beat"])
    W = nb >= 11
    K = (22 - nb) >= 18
    rows = rec["nets"]
    rec["bars"] = {
        "n_beat": nb, "W": W, "K": K,
        "verdict": "W" if W else ("K" if K else "MIXED"),
        "beat_raw": sum(1 for t in fight
                         if rows[t]["min"] is not None
                         and rows[t]["min"] < rows[t]["raw16"]),
        "beat_b8": sum(1 for t in fight
                       if rows[t]["min"] is not None
                       and rows[t]["min"] < rows[t]["b8"]),
        "beat_hl": sum(1 for t in fight
                       if rows[t]["min"] is not None
                       and rows[t]["min"] - 1 < rows[t]["ent16"]),
        "rel_pass": sum(1 for t in fight if rows[t]["rel"])}
    return rec


def writer(rec, meta=None):
    head = {"h": "h035-distributional-standard",
            "wph": "4c94b6a9390c8a7a", "reps": "25b56075435dc402",
            "skeleton": "dbe6099+sec12", "gate": "1/16",
            "fight": 22}
    if meta:
        head.update(meta)
    out = [json.dumps(head, sort_keys=True, separators=(",", ":"))]
    for tag in sorted(rec["nets"]):
        row = dict(rec["nets"][tag])
        row["tag"] = tag
        out.append(json.dumps(row, sort_keys=True,
                              separators=(",", ":")))
    out.append(json.dumps({"bars": rec["bars"]}, sort_keys=True,
                          separators=(",", ":")))
    out.append(json.dumps({"pconst": rec["pconst"], "plc": rec["plc"],
                           "emp": rec["emp"]}, sort_keys=True,
                          separators=(",", ":")))
    return "\n".join(out) + "\n"


def main():
    t0 = time.time()
    print("H035 distributional storage standard — registered executor")
    print("skeleton dbe6099 + dated pre-run correction §12 "
          "(both frozen before this run)")
    print("substrates sha-asserted: wph 4c94b6a9390c8a7a, "
          "reps 25b56075435dc402")
    print()
    print("== SMOKE BATTERY (x2) ==")
    n0 = N_CHECKS[0]
    smoke_battery()
    fails1 = list(FAILS)
    smoke_battery()
    check(fails1 == list(FAILS), "smoke determinism (FAIL lists)")
    print(f"smoke checks: {N_CHECKS[0] - n0}, fails: {len(FAILS)}")
    if FAILS:
        for f in FAILS:
            print("  FAIL:", f)
        print("SMOKE FAILED — registered run NOT started")
        sys.exit(1)
    print()
    print("== REGISTERED RUN (x2, byte-identical) ==")
    rec1 = compute_production()
    ser1 = writer(rec1)
    rec2 = compute_production()
    ser2 = writer(rec2)
    check(ser1 == ser2,
          "P-DET byte-identical production serialization")
    meta = {"wall_sec": round(time.time() - t0, 1),
            "nchecks": N_CHECKS[0], "nfails": len(FAILS)}
    txt = writer(rec2, meta)
    with open(os.path.join(HERE, "results-h035.json"), "w") as fh:
        fh.write(txt)
    b = rec2["bars"]
    print()
    print(f"BARS: beat={b['n_beat']}/22   "
          f"W(>=11): {'FIRES' if b['W'] else 'no'}   "
          f"K(>=18 unbeaten): {'FIRES' if b['K'] else 'no'}   "
          f"verdict={b['verdict']}")
    print(f"contexts: raw16 {b['beat_raw']}, b8 {b['beat_b8']}, "
          f"headerless {b['beat_hl']}, relative-gate {b['rel_pass']}")
    print(f"checks={N_CHECKS[0]} fails={len(FAILS)} "
          f"wall={meta['wall_sec']}s")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        crash = traceback.format_exc()
        print(crash)
        with open(os.path.join(HERE, "executor-CRASH.txt"), "w") as fh:
            fh.write(crash)
        sys.exit(2)
