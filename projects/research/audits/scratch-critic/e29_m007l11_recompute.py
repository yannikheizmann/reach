#!/usr/bin/env python3
"""E29: independent exact recompute of the M007 §6.7 (lambda11) apex-tangency laws.

Families T, T', T'' ; box [-2,2]^2 ; t in {-1/2,-1/4,0,1/4,1/2}.
Exact arithmetic only (fractions.Fraction). No repo probe modules imported.
"""
from fractions import Fraction
from itertools import combinations

TS = [Fraction(-1, 2), Fraction(-1, 4), Fraction(0, 1), Fraction(1, 4), Fraction(1, 2)]


def solve2(a11, a12, b1, a21, a22, b2):
    """Solve the 2x2 system a11 x + a12 y = b1 ; a21 x + a22 y = b2 exactly.
    Return (x, y) or None if singular."""
    det = a11 * a22 - a12 * a21
    if det == 0:
        return None
    return ((b1 * a22 - a12 * b2) / det, (a11 * b2 - b1 * a21) / det)


def solve3(rows, rhs):
    """Solve a 3x3 exact linear system; return solution tuple or None if singular.
    Gaussian elimination with Fractions."""
    m = [list(r) + [b] for r, b in zip(rows, rhs)]
    n = 3
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [v / pv for v in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                fac = m[r][col]
                m[r] = [a - fac * b for a, b in zip(m[r], m[col])]
    return tuple(m[i][n] for i in range(n))


def lp_max_min(eA, eB, lo=Fraction(-2), hi=Fraction(2)):
    """Exact LP: maximize v s.t. eA(x) >= v, eB(x) >= v, lo <= x1 <= hi, lo <= x2 <= hi.
    Lifted 3-variable LP over (x1, x2, v); full vertex enumeration.
    eA, eB are functions x -> Fraction. Returns (max v, argmax list)."""
    # Constraints in the form  A (x1,x2,v)^T >= b :
    cons = [
        (Fraction(1), Fraction(0), Fraction(0), lo),    # x1 >= lo
        (Fraction(-1), Fraction(0), Fraction(0), -hi),  # -x1 >= -hi
        (Fraction(0), Fraction(1), Fraction(0), lo),    # x2 >= lo
        (Fraction(0), Fraction(-1), Fraction(0), -hi),  # -x2 >= -hi
    ]
    # eA(x) - v >= 0 and eB(x) - v >= 0 are affine in (x1,x2,v):
    # write eA(x) = a*x1 + b*x2 + c  =>  a*x1 + b*x2 - v >= -c
    probe = Fraction(0), Fraction(0)
    # determine affine coefficients of eA by evaluation
    def affine(f):
        c = f(Fraction(0), Fraction(0))
        a = f(Fraction(1), Fraction(0)) - c
        b = f(Fraction(0), Fraction(1)) - c
        assert f(Fraction(3), Fraction(-5)) == a * 3 + b * -5 + c, "not affine"
        return a, b, c
    aA, bA, cA = affine(eA)
    aB, bB, cB = affine(eB)
    cons.append((aA, bA, Fraction(-1), -cA))   # eA - v >= 0
    cons.append((aB, bB, Fraction(-1), -cB))   # eB - v >= 0

    best = None
    arg = []
    for triple in combinations(range(len(cons)), 3):
        rows = [cons[i][:3] for i in triple]
        rhs = [cons[i][3] for i in triple]
        sol = solve3(rows, rhs)
        if sol is None:
            continue
        x1, x2, v = sol
        # feasibility check against ALL constraints
        ok = all(A[0] * x1 + A[1] * x2 + A[2] * v >= A[3] for A in cons)
        if not ok:
            continue
        # confirm the true objective min(eA,eB) at this vertex equals v
        # (v is a lower bound; at a feasible vertex of the lifted LP it is attained)
        true_obj = min(eA(x1, x2), eB(x1, x2))
        if true_obj < v:
            continue  # infeasible in the true (nonlinear-min) sense; cannot happen here
        if best is None or v > best:
            best, arg = v, [(x1, x2)]
        elif v == best:
            arg.append((x1, x2))
    return best, arg


def fmt(fr):
    return str(fr)


print("=" * 72)
print("E29 independent exact recompute — M007 (lambda11) apex-tangency laws")
print("box = [-2,2]^2, exact arithmetic (fractions.Fraction)")
print("=" * 72)

ts_str = "-1/2, -1/4, 0, 1/4, 1/2"

# ---------------------------------------------------------------- Family T
print("\n[1] FAMILY T: e_A = (1+t)(x1-x2) - 2 - 4t ; e_B = -(x1+x2) - 2 + 2t")
reg_sT = {Fraction(-1, 2): Fraction(1, 3), Fraction(-1, 4): Fraction(1, 14),
          Fraction(0): Fraction(0), Fraction(1, 4): Fraction(1, 18),
          Fraction(1, 2): Fraction(1, 5)}
ok1 = True
for t in TS:
    eA = lambda x1, x2, t=t: (1 + t) * (x1 - x2) - 2 - 4 * t
    eB = lambda x1, x2, t=t: -(x1 + x2) - 2 + 2 * t
    # (a) analytic route: optimum on x2 = -2 (both entries strictly decrease in x2)
    decA = -(1 + t)   # d eA / d x2
    decB = Fraction(-1)
    assert decA < 0 and decB < 0, "monotonicity in x2 must be strict for these t"
    # on the line x2 = -2 (u = x2+2 = 0):
    #   eA = (1+t) x1 + (1+t)*2 - 2 - 4t = (1+t) x1 - 2t
    #   eB = -x1 + 2 - 2 + 2t        = -x1 + 2t
    cross = solve2(1 + t, Fraction(0), 2 * t, Fraction(-1), Fraction(0), -2 * t)  # (1+t)x1=2t ; -x1=-2t
    x1_star = 4 * t / (2 + t)
    v_star = -x1_star + 2 * t
    # tongue interval on the line: eA>=0 -> x1 >= 2t/(1+t) ; eB>=0 -> x1 <= 2t
    lo_t, hi_t = 2 * t / (1 + t), 2 * t
    in_tongue = lo_t <= x1_star <= hi_t
    # (b) exact LP vertex enumeration
    lp_val, lp_arg = lp_max_min(eA, eB)
    reg = reg_sT[t]
    reg_formula = 2 * t * t / (2 + t)
    match = (v_star == reg == reg_formula == lp_val) and in_tongue
    ok1 &= match
    print(f"  t = {fmt(t):>4}: tongue=[{fmt(lo_t)}, {fmt(hi_t)}], x1*={fmt(x1_star)} "
          f"in-tongue={in_tongue}; analytic s={fmt(v_star)}; LP s={fmt(lp_val)} "
          f"(arg={[(fmt(a),fmt(b)) for a,b in lp_arg]}); registered={fmt(reg)} "
          f"formula 2t^2/(2+t)={fmt(reg_formula)} -> {'MATCH' if match else 'MISMATCH'}")

# ---------------------------------------------------------------- Family T apex
print("\n[2] FAMILY T apex (intersection of the two zero lines):")
ok2 = True
for t in TS:
    # (1+t)(x1-x2) = 2+4t ; (x1+x2) = -2+2t
    # substitute s := x1+x2 = -2+2t, d := x1-x2 = (2+4t)/(1+t)
    S = -2 + 2 * t
    D = (2 + 4 * t) / (1 + t)
    x1, x2 = (S + D) / 2, (S - D) / 2
    reg_x1 = t * (2 + t) / (1 + t)
    reg_x2 = -2 + t * t / (1 + t)
    # sanity: both zero lines hold exactly
    eA0 = (1 + t) * (x1 - x2) - 2 - 4 * t
    eB0 = -(x1 + x2) - 2 + 2 * t
    match = (x1 == reg_x1 and x2 == reg_x2 and eA0 == 0 and eB0 == 0)
    ok2 &= match
    print(f"  t = {fmt(t):>4}: solved apex=({fmt(x1)}, {fmt(x2)}); "
          f"registered=({fmt(reg_x1)}, {fmt(reg_x2)}); zero-check eA={fmt(eA0)}, eB={fmt(eB0)} "
          f"-> {'MATCH' if match else 'MISMATCH'}")

# ---------------------------------------------------------------- Family T'
print("\n[3] FAMILY T' (control): e_A = x1-x2-2+t ; e_B = -x1-x2-2+t ; registered s = t:")
ok3 = True
for t in TS:
    eA = lambda x1, x2, t=t: x1 - x2 - 2 + t
    eB = lambda x1, x2, t=t: -x1 - x2 - 2 + t
    lp_val, lp_arg = lp_max_min(eA, eB)
    reg = t
    match = (lp_val == reg)
    ok3 &= match
    print(f"  t = {fmt(t):>4}: LP s={fmt(lp_val)} (arg={[(fmt(a),fmt(b)) for a,b in lp_arg]}); "
          f"registered={fmt(reg)} -> {'MATCH' if match else 'MISMATCH'}")

# ---------------------------------------------------------------- Family T''
print("\n[4] FAMILY T'' (control): e_A = x1-x2-2+2t ; e_B = -x1-x2-2-2t ; registered s = 0:")
ok4 = True
for t in TS:
    eA = lambda x1, x2, t=t: x1 - x2 - 2 + 2 * t
    eB = lambda x1, x2, t=t: -x1 - x2 - 2 - 2 * t
    lp_val, lp_arg = lp_max_min(eA, eB)
    reg = Fraction(0)
    match = (lp_val == reg)
    ok4 &= match
    print(f"  t = {fmt(t):>4}: LP s={fmt(lp_val)} (arg={[(fmt(a),fmt(b)) for a,b in lp_arg]}); "
          f"registered={fmt(reg)} -> {'MATCH' if match else 'MISMATCH'}")

print("\n" + "=" * 72)
print(f"ITEM1 Family T s(t)=2t^2/(2+t) table : {'ALL MATCH' if ok1 else 'MISMATCH PRESENT'}")
print(f"ITEM2 Family T apex coordinates      : {'ALL MATCH' if ok2 else 'MISMATCH PRESENT'}")
print(f"ITEM3 Family T' s = t                : {'ALL MATCH' if ok3 else 'MISMATCH PRESENT'}")
print(f"ITEM4 Family T'' s = 0               : {'ALL MATCH' if ok4 else 'MISMATCH PRESENT'}")
print("=" * 72)
print("OVERALL:", "PASS" if (ok1 and ok2 and ok3 and ok4) else "FAIL")
