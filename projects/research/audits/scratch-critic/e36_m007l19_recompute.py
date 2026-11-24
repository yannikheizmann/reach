#!/usr/bin/env python3
"""E36 recompute: the (λ19) family-D4 laws — FRESH implementation.

PROVENANCE (honest): this chunk was launched twice as a background
subagent (fresh-context recomputes, per protocol); BOTH attempts died
silently — attempt 1 wrote NO file at all, attempt 2 wrote only the
report skeleton (audits/scratch-critic/e36_m007l19_report.md, 224
bytes) before dying mid-task. Per the E34 precedent recorded in
knowledge/CRITIC-PROTOCOL.md, the MAIN AGENT executed the chunk with
a fresh implementation (this file: stdlib only — fractions,
itertools; NO imports from any math/m007_*probe*.py; every LP/dim/
margin routine written from scratch below). The main-agent
provenance deviation is recorded in the report + CRITIC-PROTOCOL;
a fresh-context re-audit of (λ19) is QUEUED low-priority (as E34's
was for (λ17)).

Registered semantics implemented (the "F2" conventions, M007 §6.7):
  root s = max over M' of min(A,B), exact 4-var LP;
  dim = dimension of the sigma-signed region, None if empty;
  node margin: slice restriction, VALUE-BASED vacuity (grad 0 AND
  const 0 -> dropped; negatives and live constants KEPT), k=0 pure
  evaluation, k>=1 box as DOMAIN, None on empty domain;
  frame_ok, cross, censuses per the registered text.
"""
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))


# ---------- exact linear algebra ----------

def solve(A, b):
    """Exact n x n solve; None if singular."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * c for a, c in zip(M[r], M[col])]
    return tuple(M[i][n] for i in range(n))


def rank(rows):
    """Exact rank of the row list (each row a Fraction tuple)."""
    M = [list(r) for r in rows]
    rk = 0
    col = 0
    ncol = len(M[0]) if M else 0
    while rk < len(M) and col < ncol:
        piv = None
        for r in range(rk, len(M)):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][col]
        M[rk] = [x / pv for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * c for a, c in zip(M[r], M[rk])]
        rk += 1
        col += 1
    return rk


def lp_max(c, rows):
    """max c.x s.t. coef.x >= rhs (rows); vertex enumeration over
    n-subsets; returns (value, argmax) or None if no feasible basic
    solution. Sound for the pointed regions used here (see
    docstring top: every call site is pointed; the all-live-constant
    margin case is special-cased by the caller)."""
    n = len(c)
    best = None
    barg = None
    for idxs in combinations(range(len(rows)), n):
        x = solve([rows[i][0] for i in idxs], [rows[i][1] for i in idxs])
        if x is None:
            continue
        if all(sum(cf[j] * x[j] for j in range(n)) >= rv
               for cf, rv in rows):
            val = sum(c[j] * x[j] for j in range(n))
            if best is None or val > best:
                best = val
                barg = x
    if best is None:
        return None
    return (best, barg)


# ---------- registered F2 semantics ----------

def box_rows(d, nv):
    """x_i in [-2,2] rows over d coordinates + nv extra variables.
    (run-2 bug, fixed: the upper row is -x_i >= -2, NOT -x_i >= +2
    — the (p21-1) sign-slip class, caught independently here.)"""
    rows = []
    for j in range(d):
        e = [F(0)] * (d + nv)
        e[j] = F(1)
        rows.append((tuple(e), F(-2)))
        e2 = [F(0)] * (d + nv)
        e2[j] = F(-1)
        rows.append((tuple(e2), F(-2)))
    return rows


def dim_of(entries, d=3):
    """dim of {sigma_i * (a.x + c) >= 0} in R^d; None if empty.
    Vertex enumeration (all d-subsets of rows); the box entries in
    every call site bound the region."""
    rows = []
    for form, sg in entries:
        coef = tuple(sg * form[i] for i in range(d))
        rhs = -sg * form[d]
        rows.append((coef, rhs))
    pts = set()
    for idxs in combinations(range(len(rows)), d):
        x = solve([rows[i][0] for i in idxs],
                  [rows[i][1] for i in idxs])
        if x is None:
            continue
        if all(sum(cf[j] * x[j] for j in range(d)) >= rv
               for cf, rv in rows):
            pts.add(x)
    if not pts:
        return None
    pts = list(pts)
    p0 = pts[0]
    diffs = [[p[j] - p0[j] for j in range(d)] for p in pts[1:]]
    if not diffs:
        return 0
    return rank(diffs)


def restrict(form, x0, Z):
    """form on the slice x = x0 + sum_m w_m Z[m]:
    (grad over w, const)."""
    grad = tuple(sum(form[i] * Z[m][i] for i in range(3))
                 for m in range(len(Z)))
    const = sum(form[i] * x0[i] for i in range(3)) + form[3]
    return grad, const


def is_vacuous(form, x0, Z):
    grad, const = restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


def node_margin(entries, x0, Z):
    """Registered F2 node margin (box-constrained).
    k = 0: pure evaluation; k >= 1: box as domain; None on
    empty domain or all-vacuous."""
    k = len(Z)
    kept = []
    for form, sg in entries:
        grad, const = restrict(form, x0, Z)
        if any(g != 0 for g in grad) or const != 0:
            kept.append((sg, grad, const))
    if not kept:
        return None
    if k == 0:
        return min(sg * const for sg, grad, const in kept)
    # re-center the box rows on the slice parameterization:
    # x_j = x0_j + sum_m Z[m][j] w_m in [-2, 2]
    # (rows live in (w, v) space: pad the v column with 0)
    dom = []
    for j in range(3):
        coefp = tuple(Z[m][j] for m in range(k)) + (F(0),)
        dom.append((coefp, F(-2) - x0[j]))
        coefn = tuple(-Z[m][j] for m in range(k)) + (F(0),)
        dom.append((coefn, x0[j] - F(2)))
    if all(all(g == 0 for g in grad) for sg, grad, const in kept):
        # region non-pointed in v: margin = min sg*const over dom
        if lp_max(tuple([F(0)] * (k + 1)), dom) is None:
            return None
        return min(sg * const for sg, grad, const in kept)
    rows = []
    for sg, grad, const in kept:
        coef = tuple(sg * g for g in grad) + (F(-1),)
        rows.append((coef, -sg * const))
    rows += dom
    res = lp_max(tuple([F(0)] * k) + (F(1),), rows)
    if res is None:
        return None
    return res[0]


def frame_ok(forms, x0, Z):
    if len(Z) != 3 - len(forms):
        return False
    for f in forms:
        if sum(f[i] * x0[i] for i in range(3)) + f[3] != 0:
            return False
    for f in forms:
        g = f[:3]
        for z in Z:
            if sum(g[i] * z[i] for i in range(3)) != 0:
                return False
    return True


# ---------- family D4 ----------

# build the six box slacks (form, sigma):
BOX3 = []
for j in range(3):
    f = [F(0), F(0), F(0), F(0)]
    f[j] = F(1)
    f[3] = F(2)
    BOX3.append((tuple(f), F(1)))       # x_j + 2
    f2 = [F(0), F(0), F(0), F(0)]
    f2[j] = F(-1)
    f2[3] = F(2)
    BOX3.append((tuple(f2), F(1)))      # 2 - x_j

X1P = (F(1), F(0), F(0), F(2))
X2P = (F(0), F(1), F(0), F(2))
X3P = (F(0), F(0), F(1), F(2))


def forms(t):
    Af = (F(1), F(-1), F(0), F(0))
    Bf = (F(-1), F(-1), t, 2 * t - F(4))
    Ff = (F(0), F(0), F(1), 2 - t)
    Gf = (F(0), F(0), F(-1), -t)
    return Af, Bf, Ff, Gf


def root_s(t):
    """max over M' of min(A,B): exact 4-var LP.
    CAUTION ((p21-1) bug class): the CAP is x3 <= -t, i.e. the row
    (0,0,-1,0).(x,v) >= t — plus t, NOT minus t."""
    Af, Bf, Ff, Gf = forms(t)
    # rowA: A - v >= 0
    rowA = ((Af[0], Af[1], Af[2], F(-1)), -Af[3])
    # rowB: B - v >= 0
    rowB = ((Bf[0], Bf[1], Bf[2], F(-1)), -Bf[3])
    floor = ((F(0), F(0), F(1), F(0)), t - F(2))   # x3 >= t-2
    cap = ((F(0), F(0), F(-1), F(0)), t)           # -x3 >= t
    rows = [rowA, rowB, floor, cap] + box_rows(3, 1)
    return lp_max((F(0), F(0), F(0), F(1)), rows)


def cross(gA, gB):
    return (gA[1] * gB[2] - gA[2] * gB[1],
            gA[2] * gB[0] - gA[0] * gB[2],
            gA[0] * gB[1] - gA[1] * gB[0])


# ---------- the law battery ----------

def main():
    S_TAB = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
             F(1, 4): F(7, 32), F(1, 2): F(3, 8)}
    RDIM = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 3, F(1, 2): 3}
    ADIM = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 2, F(1, 2): 2}
    AM = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
          F(1, 4): F(7, 52), F(1, 2): F(3, 14)}
    BDIM = {F(-1, 2): 0, F(-1, 4): 0, F(0): 1, F(1, 4): 1, F(1, 2): 1}
    BM = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(1),
          F(1, 4): F(7, 36), F(1, 2): F(3, 10)}
    NFDIM = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 1, F(1, 2): 1}
    NFM = {F(-1, 2): None, F(-1, 4): None, F(0): F(0),
           F(1, 4): F(1, 48), F(1, 2): F(1, 12)}
    NGDIM = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 1, F(1, 2): 1}
    NGM = {F(-1, 2): F(-5, 4), F(-1, 4): F(-9, 16), F(0): F(0),
           F(1, 4): F(7, 48), F(1, 2): F(1, 4)}
    LFDIM = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 0, F(1, 2): 0}
    LFM = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(2),
           F(1, 4): F(1, 32), F(1, 2): F(1, 8)}
    LGDIM = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
             F(1, 4): 0, F(1, 2): 0}
    LGM = {F(-1, 2): F(-5, 8), F(-1, 4): F(-9, 32), F(0): F(2),
           F(1, 4): F(7, 32), F(1, 2): F(3, 8)}

    results = []

    def rep(law, ok, computed, expected):
        results.append((law, bool(ok), computed, expected))
        print(f"{'MATCH' if ok else 'MISMATCH'} {law}: "
              f"computed {computed} vs expected {expected}")

    for t in TS:
        Af, Bf, Ff, Gf = forms(t)

        # E36-1 root s
        res = root_s(t)
        s_val = res[0] if res else None
        rep(f"E36-1 root s t={t}", s_val == S_TAB[t], s_val, S_TAB[t])
        if t > 0:
            rep(f"E36-1 root s = t(2-t)/2 t={t}",
                s_val == t * (2 - t) / 2, s_val, t * (2 - t) / 2)
        else:
            rep(f"E36-1 root s = 0 t={t}", s_val == 0, s_val, 0)

        # E36-2 root dims
        ent_root = [(Af, F(1)), (Bf, F(1)), (Ff, F(1)), (Gf, F(1))]
        ent_root += BOX3
        d = dim_of(ent_root)
        rep(f"E36-2 root dim t={t}", d == RDIM[t], d, RDIM[t])

        # E36-3 M' dims + cross
        ent_mp = [(Ff, F(1)), (Gf, F(1))] + BOX3
        dmp = dim_of(ent_mp)
        rep(f"E36-3 M' dim t={t}", dmp == 3, dmp, 3)
        cp = cross(Af[:3], Bf[:3])
        rep(f"E36-3 cross t={t}",
            cp == (-t, -t, F(-2)), cp, (-t, -t, -2))

        # E36-4 branch_A
        x0A = (F(0), F(0), F(0))
        ZA = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))
        ok = frame_ok([Af], x0A, ZA)
        rep(f"E36-4 branch_A frame t={t}", ok, ok, True)
        entA = [(Bf, F(1)), (Ff, F(1)), (Gf, F(1))] + BOX3
        dA = dim_of([(Af, F(1)), (Af, F(-1))] + entA)
        rep(f"E36-4 branch_A dim t={t}", dA == ADIM[t], dA, ADIM[t])
        mA = node_margin(entA, x0A, ZA)
        rep(f"E36-4 branch_A margin t={t}", mA == AM[t], mA, AM[t])
        if t >= 0:
            rep(f"E36-4 branch_A closed form t={t}",
                mA == t * (2 - t) / (3 + t), mA, t * (2 - t) / (3 + t))

        # E36-5 branch_B
        x0B = (F(-2), F(-2), F(-2))
        ZB = ((t / 2, t / 2, F(1)),)
        ok = frame_ok([Af, Bf], x0B, ZB)
        rep(f"E36-5 branch_B frame t={t}", ok, ok, True)
        entB = [(Ff, F(1)), (Gf, F(1))] + BOX3
        dB = dim_of([(Af, F(1)), (Af, F(-1)),
                     (Bf, F(1)), (Bf, F(-1))] + entB)
        rep(f"E36-5 branch_B dim t={t}", dB == BDIM[t], dB, BDIM[t])
        mB = node_margin(entB, x0B, ZB)
        rep(f"E36-5 branch_B margin t={t}", mB == BM[t], mB, BM[t])
        if t > 0:
            rep(f"E36-5 branch_B closed form t={t}",
                mB == t * (2 - t) / (2 + t), mB,
                t * (2 - t) / (2 + t))

        # E36-6 branch_B census
        for nm, form in (("x1+2", X1P), ("x2+2", X2P)):
            vac = is_vacuous(form, x0B, ZB)
            if t == 0:
                rep(f"E36-6 branch_B {nm} vacuous t={t}",
                    vac, vac, True)
            else:
                grad, const = restrict(form, x0B, ZB)
                rep(f"E36-6 branch_B {nm} kept+varying t={t}",
                    (not vac) and grad == (t / 2,) and const == 0,
                    (vac, grad, const), (False, (t / 2,), 0))
        rep(f"E36-6 branch_B x3+2 kept t={t}",
            not is_vacuous(X3P, x0B, ZB),
            not is_vacuous(X3P, x0B, ZB), True)
        gradG, constG = restrict(Gf, x0B, ZB)
        rep(f"E36-6 branch_B G kept t={t}",
            (not is_vacuous(Gf, x0B, ZB)) and gradG == (F(-1),),
            (gradG, constG), ((-1,), 2 - t))

        # E36-7 N_F
        x0NF = (F(-2), F(-2), F(-2) + t)
        ZNF = ((F(1), F(1), F(0)),)
        ok = frame_ok([Af, Ff], x0NF, ZNF)
        rep(f"E36-7 N_F frame t={t}", ok, ok, True)
        entNF = [(Bf, F(1)), (Gf, F(1))] + BOX3
        dNF = dim_of([(Af, F(1)), (Af, F(-1)),
                     (Ff, F(1)), (Ff, F(-1))] + entNF)
        rep(f"E36-7 N_F dim t={t}", dNF == NFDIM[t], dNF, NFDIM[t])
        mNF = node_margin(entNF, x0NF, ZNF)
        rep(f"E36-7 N_F margin t={t}", mNF == NFM[t], mNF, NFM[t])
        if t > 0:
            rep(f"E36-7 N_F closed form t={t}",
                mNF == t * t / 3, mNF, t * t / 3)
        vac3 = is_vacuous(X3P, x0NF, ZNF)
        if t == 0:
            rep(f"E36-7 N_F x3+2 vacuous t={t}", vac3, vac3, True)
        else:
            grad3, const3 = restrict(X3P, x0NF, ZNF)
            rep(f"E36-7 N_F x3+2 live const t={t}",
                (not vac3) and const3 == t,
                (vac3, grad3, const3), (False, (F(0),), t))
        gradG2, constG2 = restrict(Gf, x0NF, ZNF)
        rep(f"E36-7 N_F G live const t={t}",
            (not is_vacuous(Gf, x0NF, ZNF))
            and all(g == 0 for g in gradG2)
            and constG2 == 2 - 2 * t,
            constG2, 2 - 2 * t)

        # E36-8 N_G
        x0NG = (F(-2), F(-2), -t)
        ZNG = ((F(1), F(1), F(0)),)
        ok = frame_ok([Af, Gf], x0NG, ZNG)
        rep(f"E36-8 N_G frame t={t}", ok, ok, True)
        entNG = [(Bf, F(1)), (Ff, F(1))] + BOX3
        dNG = dim_of([(Af, F(1)), (Af, F(-1)),
                     (Gf, F(1)), (Gf, F(-1))] + entNG)
        rep(f"E36-8 N_G dim t={t}", dNG == NGDIM[t], dNG, NGDIM[t])
        mNG = node_margin(entNG, x0NG, ZNG)
        rep(f"E36-8 N_G margin t={t}", mNG == NGM[t], mNG, NGM[t])
        if t > 0:
            rep(f"E36-8 N_G closed form up t={t}",
                mNG == t * (2 - t) / 3, mNG, t * (2 - t) / 3)
        if t < 0:
            rep(f"E36-8 N_G closed form down t={t}",
                mNG == 2 * t - t * t, mNG, 2 * t - t * t)
            # the distinction: region EMPTY, margin defined negative
            gradB, constB = restrict(Bf, x0NG, ZNG)
            rep(f"E36-8 N_G down: dim None BUT margin defined "
                f"(eval B(w=0)) t={t}",
                dNG is None and mNG == 2 * t - t * t
                and constB == 2 * t - t * t,
                (dNG, mNG, constB),
                (None, 2 * t - t * t, 2 * t - t * t))
        gradF3, constF3 = restrict(Ff, x0NG, ZNG)
        rep(f"E36-8 N_G F live const t={t}",
            (not is_vacuous(Ff, x0NG, ZNG)) and constF3 == 2 - 2 * t,
            constF3, 2 - 2 * t)
        gradX3, constX3 = restrict(X3P, x0NG, ZNG)
        rep(f"E36-8 N_G x3+2 live const t={t}",
            (not is_vacuous(X3P, x0NG, ZNG)) and constX3 == 2 - t,
            constX3, 2 - t)

        # E36-9 LEAF_F
        r_F = (t * t / 2 - F(2), t * t / 2 - F(2), t - F(2))
        ok = frame_ok([Af, Ff, Bf], r_F, ())
        rep(f"E36-9 LEAF_F frame t={t}", ok, ok, True)
        entLF = [(Gf, F(1))] + BOX3
        dLF = dim_of([(Af, F(1)), (Af, F(-1)), (Ff, F(1)),
                     (Ff, F(-1)), (Bf, F(1)), (Bf, F(-1))] + entLF)
        rep(f"E36-9 LEAF_F dim t={t}", dLF == LFDIM[t], dLF, LFDIM[t])
        mLF = node_margin(entLF, r_F, ())
        rep(f"E36-9 LEAF_F margin t={t}", mLF == LFM[t], mLF, LFM[t])
        c1 = sum(X1P[i] * r_F[i] for i in range(3)) + X1P[3]
        c3 = sum(X3P[i] * r_F[i] for i in range(3)) + X3P[3]
        cG = sum(Gf[i] * r_F[i] for i in range(3)) + Gf[3]
        rep(f"E36-9 LEAF_F slacks t={t}",
            c1 == t * t / 2 and c3 == t and cG == 2 - 2 * t,
            (c1, c3, cG), (t * t / 2, t, 2 - 2 * t))

        # E36-10 LEAF_G
        r_G = (t - t * t / 2 - F(2), t - t * t / 2 - F(2), -t)
        ok = frame_ok([Af, Gf, Bf], r_G, ())
        rep(f"E36-10 LEAF_G frame t={t}", ok, ok, True)
        entLG = [(Ff, F(1))] + BOX3
        dLG = dim_of([(Af, F(1)), (Af, F(-1)), (Gf, F(1)),
                     (Gf, F(-1)), (Bf, F(1)), (Bf, F(-1))] + entLG)
        rep(f"E36-10 LEAF_G dim t={t}", dLG == LGDIM[t], dLG, LGDIM[t])
        mLG = node_margin(entLG, r_G, ())
        rep(f"E36-10 LEAF_G margin t={t}", mLG == LGM[t], mLG, LGM[t])
        c1 = sum(X1P[i] * r_G[i] for i in range(3)) + X1P[3]
        c3 = sum(X3P[i] * r_G[i] for i in range(3)) + X3P[3]
        cF = sum(Ff[i] * r_G[i] for i in range(3)) + Ff[3]
        rep(f"E36-10 LEAF_G slacks t={t}",
            c1 == t - t * t / 2 and c3 == 2 - t and cF == 2 - 2 * t,
            (c1, c3, cF), (t - t * t / 2, 2 - t, 2 - 2 * t))

        # E36-11 the value-level echo + different-points fact
        if t > 0:
            res2 = root_s(t)
            argm = res2[1] if res2 else None
            Aval = sum(Af[i] * argm[i] for i in range(3)) + Af[3]
            Bval = sum(Bf[i] * argm[i] for i in range(3)) + Bf[3]
            Aat = sum(Af[i] * r_G[i] for i in range(3)) + Af[3]
            rep(f"E36-11 echo + different points t={t}",
                S_TAB[t] == LGM[t] == t - t * t / 2
                and Aval == S_TAB[t] and Aval != 0
                and Bval == S_TAB[t] and Aat == 0,
                (S_TAB[t], LGM[t], Aval, Bval, Aat),
                (t - t * t / 2, t - t * t / 2,
                 t - t * t / 2, t - t * t / 2, 0))

        # E36-12 the down-side profile
        if t < 0:
            rep(f"E36-12 down profile t={t}",
                s_val == 0 and mA == 0 and mB == 0
                and dNF is None and mNF is None
                and mNG == 2 * t - t * t
                and mLF == t and mLG == t - t * t / 2,
                (s_val, mA, mB, dNF, mNF, mNG, mLF, mLG),
                (0, 0, 0, None, None, 2 * t - t * t, t,
                 t - t * t / 2))

    # E36-13 slope identities
    q = F(1, 4)
    h = F(1, 2)
    rep("E36-13 root slopes (7/8, 3/4)",
        S_TAB[q] / q == F(7, 8) and S_TAB[h] / h == F(3, 4),
        (S_TAB[q] / q, S_TAB[h] / h), (F(7, 8), F(3, 4)))
    rep("E36-13 mA slope 7/13", AM[q] / q == F(7, 13),
        AM[q] / q, F(7, 13))
    rep("E36-13 mB jump 29/9",
        (BM[F(0)] - BM[q]) / q == F(29, 9),
        (BM[F(0)] - BM[q]) / q, F(29, 9))
    rep("E36-13 mNF ratio 1/12", NFM[q] / q == F(1, 12),
        NFM[q] / q, F(1, 12))
    rep("E36-13 mNG up 7/12", NGM[q] / q == F(7, 12),
        NGM[q] / q, F(7, 12))
    rep("E36-13 mNG down 9/4, 5/2",
        (NGM[F(0)] - NGM[F(-1, 4)]) / q == F(9, 4)
        and (NGM[F(0)] - NGM[F(-1, 2)]) / h == F(5, 2),
        ((NGM[F(0)] - NGM[F(-1, 4)]) / q,
         (NGM[F(0)] - NGM[F(-1, 2)]) / h), (F(9, 4), F(5, 2)))
    rep("E36-13 mLF jump 63/8",
        (LFM[F(0)] - LFM[q]) / q == F(63, 8),
        (LFM[F(0)] - LFM[q]) / q, F(63, 8))
    rep("E36-13 mLF down 9, 5",
        (LFM[F(0)] - LFM[F(-1, 4)]) / q == 9
        and (LFM[F(0)] - LFM[F(-1, 2)]) / h == 5,
        ((LFM[F(0)] - LFM[F(-1, 4)]) / q,
         (LFM[F(0)] - LFM[F(-1, 2)]) / h), (9, 5))
    rep("E36-13 mLG jump 57/8",
        (LGM[F(0)] - LGM[q]) / q == F(57, 8),
        (LGM[F(0)] - LGM[q]) / q, F(57, 8))
    rep("E36-13 mLG down 73/8, 21/4",
        (LGM[F(0)] - LGM[F(-1, 4)]) / q == F(73, 8)
        and (LGM[F(0)] - LGM[F(-1, 2)]) / h == F(21, 4),
        ((LGM[F(0)] - LGM[F(-1, 4)]) / q,
         (LGM[F(0)] - LGM[F(-1, 2)]) / h), (F(73, 8), F(21, 4)))

    n_match = sum(1 for r in results if r[1])
    n_mis = sum(1 for r in results if not r[1])
    print(f"TOTAL: {n_match} MATCH, {n_mis} MISMATCH "
          f"({len(results)} checks)")
    return 0 if n_mis == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
