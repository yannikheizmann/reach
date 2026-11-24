#!/usr/bin/env python3
"""E28 independent recompute: M007 §6.7 (λ9)/(λ10) riding-wall laws.

Families VB (probe 12), MC2, MC2b (probe 13). Exact arithmetic only
(fractions.Fraction). NO repo probe imports — all machinery written
from scratch for this audit.

Method (per audit spec):
  * s(t) = max over polygon P of min(A, B): the lifted LP
    {A >= v, B >= v, x in P} has its optimum at a vertex, which
    projects to either a VERTEX of P or an A=B crossing on an edge
    line of P. Both candidate sets are enumerated exactly
    (pairs of constraint lines, exact 2x2 solves, feasibility check).
    Cross-checked by an independent exact 3-variable LP vertex
    enumeration (x1, x2, v).
  * branch_A margin t_A(t): the slice {A=0} is parametrized by
    x1 = 2+t-t*w, x2 = w. Entries (B, cap value, box slacks incl. the
    riding-facet slack 2-x1) restrict to affine functions of w.
    Registered value-based vacuity convention: an entry whose
    restriction is IDENTICALLY ZERO on the slice is DROPPED.
    max over slice∩box of min over kept entries: candidates are the
    interval endpoints and pairwise crossings (exact). Cross-checked
    by an independent exact 2-variable LP (w, v).
"""
from fractions import Fraction as F
from itertools import combinations

TS = [F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)]

# ---------------- exact linear algebra ----------------

def solve2(r1, r2, k1, k2):
    (a, b), (c, d) = r1, r2
    det = a * d - b * c
    if det == 0:
        return None
    return ((k1 * d - b * k2) / det, (a * k2 - k1 * c) / det)

def solve3(rows, rhs):
    """Exact 3x3 Gauss-Jordan; None if singular."""
    A = [list(r) + [k] for r, k in zip(rows, rhs)]
    n = 3
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        pr, pv = A[col], A[col][col]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col] / pv
                A[r] = [rv - f * cv for rv, cv in zip(A[r], pr)]
    return tuple(A[i][n] / A[i][i] for i in range(n))

def evalf(f, x):
    """Affine form f = (a1, a2, c); value a.x + c."""
    return f[0] * x[0] + f[1] * x[1] + f[2]

# ---------------- s(t): max over region of min(A, B) ----------------

def region_vertices(cons):
    pts = []
    for i, j in combinations(range(len(cons)), 2):
        gi, gj = cons[i], cons[j]
        x = solve2(gi[:2], gj[:2], -gi[2], -gj[2])
        if x is None:
            continue
        if all(evalf(g, x) >= 0 for g in cons):
            pts.append(x)
    return pts

def s_candidates(A, B, cons):
    """Candidate enumeration (region vertices + A=B on constraint lines)."""
    cands = list(region_vertices(cons))
    if not cands:
        return None, None            # empty region
    AB = (A[0] - B[0], A[1] - B[1], A[2] - B[2])
    for g in cons:
        x = solve2(AB[:2], g[:2], -AB[2], -g[2])
        if x is None:
            continue
        if all(evalf(h, x) >= 0 for h in cons):
            cands.append(x)
    return max(min(evalf(A, x), evalf(B, x)) for x in cands), len(cands)

def s_lp(A, B, cons):
    """Independent cross-check: exact 3-var LP vertex enumeration."""
    rows = [((A[0], A[1], F(-1)), -A[2]),     # A >= v
            ((B[0], B[1], F(-1)), -B[2])]    # B >= v
    for g in cons:
        rows.append(((g[0], g[1], F(0)), -g[2]))
    best = None
    feas = False
    for idxs in combinations(range(len(rows)), 3):
        y = solve3([rows[i][0] for i in idxs], [rows[i][1] for i in idxs])
        if y is None:
            continue
        if all(sum(c * v for c, v in zip(r, y)) >= k for (r, k) in rows):
            feas = True
            if best is None or y[2] > best:
                best = y[2]
    return best if feas else None

# ---------------- branch_A margin on the slice {A = 0} ----------------
# Slice parametrization: x1 = 2+t-t*w, x2 = w (i.e. x0 = (2+t, 0),
# Z = (-t, 1)); A vanishes identically on it.
# Entries as (name, grad, const): value grad*w + const (sigma folded in).

def slice_entries(t):
    return [
        ("B",    F(1),  -t),        # B = x2 - t
        ("C",    F(-1), 1 + t),     # cap value (1+t) - x2
        ("bx1p", -t,     4 + t),    # x1 + 2
        ("W",    t,      -t),       # 2 - x1  (the riding box FACET slack)
        ("bx2p", F(1),   F(2)),     # x2 + 2
        ("bx2n", F(-1),  F(2)),     # 2 - x2
    ]

def slice_domain(t):
    """w-interval of slice ∩ box: x2 = w in [-2,2] and
    x1 = 2+t-t*w in [-2,2]."""
    lo, hi = F(-2), F(2)
    if t > 0:
        lo = max(lo, F(1))          # x1 <= 2  <=>  t*w >= t
        hi = min(hi, (4 + t) / t)   # x1 >= -2 <=>  t*w <= 4+t
    elif t < 0:
        hi = min(hi, F(1))
        lo = max(lo, (4 + t) / t)
    return lo, hi

def margin_1d(entries, lo, hi, drop_vacuous):
    kept = [(nm, g, c) for (nm, g, c) in entries
            if not (drop_vacuous and g == 0 and c == 0)]
    if not kept:
        return None, []
    cands = [lo, hi]
    for e1, e2 in combinations(kept, 2):
        if e1[1] != e2[1]:
            w = (e2[2] - e1[2]) / (e1[1] - e2[1])
            if lo <= w <= hi:
                cands.append(w)
    def val(w):
        return min(g * w + c for (nm, g, c) in kept)
    return max(val(w) for w in cands), kept

def margin_lp(t, drop_vacuous):
    """Independent cross-check: exact 2-var LP over (w, v)."""
    rows = []
    for (nm, g, c) in slice_entries(t):
        if drop_vacuous and g == 0 and c == 0:
            continue
        rows.append(((g, F(-1)), -c))          # g*w - v >= -c
    rows.append(((F(1), F(0)), F(-2)))         # w >= -2
    rows.append(((F(-1), F(0)), F(-2)))        # w <= 2
    if t != 0:
        rows.append(((t, F(0)), t))             # x1 <= 2
        rows.append(((F(-t), F(0)), -(4 + t)))  # x1 >= -2
    best = None
    feas = False
    for i, j in combinations(range(len(rows)), 2):
        y = solve2(rows[i][0], rows[j][0], rows[i][1], rows[j][1])
        if y is None:
            continue
        if all(sum(c * v for c, v in zip(r, y)) >= k for (r, k) in rows):
            feas = True
            if best is None or y[1] > best:
                best = y[1]
    return best if feas else None

# ---------------- families ----------------

BOX = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
       (F(0), F(1), F(2)), (F(0), F(-1), F(2))]   # x1+2, 2-x1, x2+2, 2-x2

def cap(h0, g, t):
    return (F(0), F(-1), h0 + g * t)              # (h0+g t) - x2 >= 0

def Aform(t):
    return (F(1), t, -t - F(2))                   # x1 + t x2 - t - 2

def s_of(t, B, caps):
    cons = list(BOX) + [cap(h0, g, t) for (h0, g) in caps]
    A = Aform(t)
    sc, _ = s_candidates(A, B, cons)
    sl = s_lp(A, B, cons)
    return sc, sl

# registered tables (probe 12 B1/B4; probe 13 M2-1/M2b-1)
REG_S_VB = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(0),
            F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
REG_TA_VB = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(1, 2),
             F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
REG_S_MC2 = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(0),
             F(1, 4): F(0), F(1, 2): F(0)}
REG_S_MC2B = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
              F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}

# registered closed forms
def s_vb_cf(t):
    return -t if t < 0 else (t * t if t > 0 else F(0))

def ta_vb_cf(t):
    if t < 0:
        return -t
    if t > 0:
        return t * t / (1 + t)
    return F(1, 2)

def s_mc2_cf(t):
    return t if t < 0 else F(0)          # (γ_bind − b₁)t = (2−1)t

def s_mc2b_cf(t):
    return F(0) if t <= 0 else -t        # (γ_bind − b₁)t = (1−2)t

def fmt(x):
    return "None" if x is None else str(x)

def main():
    out = []
    P = out.append

    # ---- 1a: family VB root s(t) ----
    P("VB s(t): t | candidates | LP | registered-table | closed-form | verdict")
    vb_s_ok = True
    for t in TS:
        B = (F(0), F(1), -t)                       # b0=0, b1=1
        sc, sl = s_of(t, B, [(F(1), F(1))])
        reg = REG_S_VB[t]
        cf = s_vb_cf(t)
        ok = (sc == sl == reg == cf)
        vb_s_ok &= ok
        P(f"  t={fmt(t)}: cand={fmt(sc)} lp={fmt(sl)} reg={fmt(reg)}"
          f" cf={fmt(cf)} -> {'MATCH' if ok else 'MISMATCH'}")

    # ---- 1b: family VB branch_A margin t_A(t) ----
    P("VB t_A(t): t | 1d-kept | lp-kept | 1d-ALL | registered | closed-form | verdict(kept)")
    vb_ta_ok = True
    for t in TS:
        lo, hi = slice_domain(t)
        m_kept, kept = margin_1d(slice_entries(t), lo, hi, True)
        m_all, _ = margin_1d(slice_entries(t), lo, hi, False)
        m_lp = margin_lp(t, True)
        reg = REG_TA_VB[t]
        cf = ta_vb_cf(t)
        ok = (m_kept == m_lp == reg == cf)
        vb_ta_ok &= ok
        dropped = [nm for (nm, g, c) in slice_entries(t) if g == 0 and c == 0]
        P(f"  t={fmt(t)}: dom=[{fmt(lo)},{fmt(hi)}] kept={fmt(m_kept)}"
          f" lp={fmt(m_lp)} all={fmt(m_all)} reg={fmt(reg)} cf={fmt(cf)}"
          f" vacuous-dropped={dropped}"
          f" -> {'MATCH' if ok else 'MISMATCH'}")

    # ---- 1c: vacuity census at t = 0 ----
    e0 = {nm: (g, c) for (nm, g, c) in slice_entries(F(0))}
    vacW = e0["W"] == (F(0), F(0))
    vacB = e0["B"] == (F(0), F(0))
    vacC = e0["C"] == (F(0), F(0))
    lo0, hi0 = slice_domain(F(0))
    m_kept0, _ = margin_1d(slice_entries(F(0)), lo0, hi0, True)
    m_all0, _ = margin_1d(slice_entries(F(0)), lo0, hi0, False)
    census_ok = vacW and (not vacB) and (not vacC) and m_all0 == F(0) \
        and m_kept0 == F(1, 2)
    P(f"1c t=0 census: W restricted = {e0['W']} -> vacuous={vacW};"
      f" B restricted = {e0['B']} -> vacuous={vacB};"
      f" C restricted = {e0['C']} -> vacuous={vacC};"
      f" margin with ALL entries = {fmt(m_all0)},"
      f" with vacuous dropped = {fmt(m_kept0)}"
      f" -> {'MATCH' if census_ok else 'MISMATCH'}")

    # both closed forms coincide at t = -1/2 (registered remark)
    both = (-F(1, 2) * -1 == F(1, 2)) and \
          ((F(-1, 2) ** 2) / (1 + F(-1, 2)) == F(1, 2))
    P(f"1b extra: at t=-1/2, -t = {-F(1,2)*-1} and"
      f" t^2/(1+t) = {(F(-1,2)**2)/(1+F(-1,2))} ->"
      f" {'MATCH' if both else 'MISMATCH'}")

    # ---- 2: family MC2 ----
    P("MC2 s(t): t | candidates | LP | registered | closed-form | verdict")
    mc2_ok = True
    for t in TS:
        B = (F(0), F(1), -1 - t)                   # b0=1, b1=1
        sc, sl = s_of(t, B, [(F(1), F(1)), (F(1), F(2))])
        reg = REG_S_MC2[t]
        cf = s_mc2_cf(t)
        ok = (sc == sl == reg == cf)
        mc2_ok &= ok
        P(f"  t={fmt(t)}: cand={fmt(sc)} lp={fmt(sl)} reg={fmt(reg)}"
          f" cf={fmt(cf)} -> {'MATCH' if ok else 'MISMATCH'}")

    # ---- 3: family MC2b ----
    P("MC2b s(t): t | candidates | LP | registered | closed-form | verdict")
    mc2b_ok = True
    for t in TS:
        B = (F(0), F(1), -1 - 2 * t)               # b0=1, b1=2
        sc, sl = s_of(t, B, [(F(1), F(1)), (F(1), F(2))])
        reg = REG_S_MC2B[t]
        cf = s_mc2b_cf(t)
        ok = (sc == sl == reg == cf)
        mc2b_ok &= ok
        P(f"  t={fmt(t)}: cand={fmt(sc)} lp={fmt(sl)} reg={fmt(reg)}"
          f" cf={fmt(cf)} -> {'MATCH' if ok else 'MISMATCH'}")

    P("")
    P(f"SUMMARY: VB s {'ALL MATCH' if vb_s_ok else 'MISMATCH'};"
      f" VB t_A {'ALL MATCH' if vb_ta_ok else 'MISMATCH'};"
      f" census {'MATCH' if census_ok else 'MISMATCH'};"
      f" MC2 {'ALL MATCH' if mc2_ok else 'MISMATCH'};"
      f" MC2b {'ALL MATCH' if mc2b_ok else 'MISMATCH'};"
      f" t=-1/2 coincidence {'MATCH' if both else 'MISMATCH'}")
    txt = "\n".join(out)
    print(txt)
    with open("audits/scratch-critic/e28_m007l9l10_recompute-out.txt",
              "w") as f:
        f.write(txt + "\n")
    overall = vb_s_ok and vb_ta_ok and census_ok and mc2_ok and mc2b_ok and both
    print("E28 OVERALL:", "PASS" if overall else "FAIL")

if __name__ == "__main__":
    main()
