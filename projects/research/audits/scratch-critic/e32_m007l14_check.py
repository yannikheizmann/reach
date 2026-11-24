#!/usr/bin/env python3
"""E32 independent recompute of M007 (lambda14) d=3 riding-2-face laws.
Exact arithmetic (fractions.Fraction) only; vertex-enumeration LPs; NO repo imports."""
from fractions import Fraction as Fr
from itertools import combinations

TGRID = [Fr(-1, 2), Fr(-1, 4), Fr(0), Fr(1, 4), Fr(1, 2)]
TNAMES = ["-1/2", "-1/4", "0", "1/4", "1/2"]

# Affine form: dict {var_name_or_None: Fraction}; value = const + sum coef*var.
# Constraint meaning throughout: form >= 0.


def is_zero(f):
    return all(v == 0 for v in f.values())


def solve_exact(M, b):
    """Exact Gaussian elimination; solution of M z = b or None if singular."""
    n = len(b)
    M = [list(r) for r in M]
    b = list(b)
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        b[col], b[piv] = b[piv], b[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        b[col] = b[col] / pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * c for a, c in zip(M[r], M[col])]
                b[r] = b[r] - f * b[col]
    return b


def solve_max_min(vars_, entries, region):
    """max v s.t. every live (non-identically-zero) entry >= v and region forms >= 0.
    Vertex enumeration over (vars..., v). Returns (value, argmax point) or (None, None)."""
    live = [e for e in entries if not is_zero(e)]
    if not live:
        return None, None
    cons = []
    for e in live:
        c = dict(e)
        c["v"] = c.get("v", Fr(0)) - 1
        cons.append(c)
    for r in region:
        cons.append(dict(r))
    names = list(vars_) + ["v"]
    d = len(names)
    n = len(cons)
    best = None
    bestpt = None
    for combo in combinations(range(n), d):
        M = [[cons[i].get(nm, Fr(0)) for nm in names] for i in combo]
        rhs = [-cons[i].get(None, Fr(0)) for i in combo]
        sol = solve_exact(M, rhs)
        if sol is None:
            continue
        pt = dict(zip(names, sol))
        ok = True
        for c in cons:
            val = c.get(None, Fr(0))
            for nm, coef in c.items():
                if nm is not None:
                    val += coef * pt[nm]
            if val < 0:
                ok = False
                break
        if ok and (best is None or pt["v"] > best):
            best = pt["v"]
            bestpt = pt
    return best, bestpt


def box3():
    return [
        {"x1": Fr(1), None: Fr(2)},
        {"x1": Fr(-1), None: Fr(2)},
        {"x2": Fr(1), None: Fr(2)},
        {"x2": Fr(-1), None: Fr(2)},
        {"x3": Fr(1), None: Fr(2)},
        {"x3": Fr(-1), None: Fr(2)},
    ]


def capC(t):  # x2 <= 1+t
    return {"x2": Fr(-1), None: 1 + t}


def capC2(t):  # x3 <= 1+t
    return {"x3": Fr(-1), None: 1 + t}


def A_form(t):  # A = x1 + t*x3 - t - 2
    return {"x1": Fr(1), "x3": t, None: -t - 2}


# ---- roots -------------------------------------------------------------

def root_f3a(t):
    B = {"x2": Fr(1), None: -t}
    return solve_max_min(["x1", "x2", "x3"], [A_form(t), B], box3() + [capC(t)])


def root_f3b(t):
    B = {"x2": Fr(1), None: -t}
    return solve_max_min(["x1", "x2", "x3"], [A_form(t), B],
                         box3() + [capC(t), capC2(t)])


def root_f3c(t):
    B = {"x3": Fr(1), None: -1 - t}
    return solve_max_min(["x1", "x2", "x3"], [A_form(t), B],
                         box3() + [capC(t), capC2(t)])


# ---- branch_A: slice A = 0  =>  x1 = 2 + t(1 - x3); vars (x2, x3) ------

def facet_slack(t):  # 2 - x1 = t(x3 - 1)
    return {"x3": t, None: -t}


def x1_lo_slack(t):  # x1 + 2 = 4 + t(1 - x3)
    return {"x3": -t, None: 4 + t}


def box2_region():
    return [
        {"x2": Fr(1), None: Fr(2)},
        {"x2": Fr(-1), None: Fr(2)},
        {"x3": Fr(1), None: Fr(2)},
        {"x3": Fr(-1), None: Fr(2)},
    ]


def branchA_f3a(t):
    B = {"x2": Fr(1), None: -t}
    C = {"x2": Fr(-1), None: 1 + t}
    entries = [B, C, facet_slack(t),
              {"x2": Fr(1), None: Fr(2)}, {"x2": Fr(-1), None: Fr(2)},
              {"x3": Fr(1), None: Fr(2)}, {"x3": Fr(-1), None: Fr(2)},
              x1_lo_slack(t), facet_slack(t)]  # last = 2-x1 (dup of facet slack)
    return solve_max_min(["x2", "x3"], entries, box2_region())


def branchA_f3b(t):
    B = {"x2": Fr(1), None: -t}
    C = {"x2": Fr(-1), None: 1 + t}
    C2 = {"x3": Fr(-1), None: 1 + t}
    entries = [B, C, C2, facet_slack(t),
              {"x2": Fr(1), None: Fr(2)}, {"x2": Fr(-1), None: Fr(2)},
              {"x3": Fr(1), None: Fr(2)}, {"x3": Fr(-1), None: Fr(2)},
              x1_lo_slack(t), facet_slack(t)]
    return solve_max_min(["x2", "x3"], entries, box2_region())


def branchA_f3c(t):
    B = {"x3": Fr(1), None: -1 - t}
    C = {"x2": Fr(-1), None: 1 + t}
    C2 = {"x3": Fr(-1), None: 1 + t}
    entries = [B, C, C2, facet_slack(t),
              {"x2": Fr(1), None: Fr(2)}, {"x2": Fr(-1), None: Fr(2)},
              {"x3": Fr(1), None: Fr(2)}, {"x3": Fr(-1), None: Fr(2)},
              x1_lo_slack(t), facet_slack(t)]
    return solve_max_min(["x2", "x3"], entries, box2_region())


# ---- branch_B lines -----------------------------------------------------

def branchB_f3c(t):
    """Line {A=0, B=0}: x3 = 1+t, x1 = 2 - t^2, x2 free in [-2, 1+t].
    Entries: C, x2 box slacks, constants: facet slack t^2, x3 slacks 3+t, 1-t, x1+2 = 4-t^2.
    B (=0) and C2 (=0) identically zero on the line -> dropped by is_zero."""
    entries = [
        {"x2": Fr(-1), None: 1 + t},            # C = 1+t-x2
        {"x2": Fr(1), None: Fr(2)},             # x2+2
        {"x2": Fr(-1), None: Fr(2)},            # 2-x2
        {None: t * t},                          # facet slack 2-x1 = t^2
        {None: 3 + t},                          # x3+2
        {None: 1 - t},                          # 2-x3
        {None: 4 - t * t},                      # x1+2
        {None: Fr(0)},                          # B on line (identically 0 -> dropped)
        {None: Fr(0)},                          # C2 on line (identically 0 -> dropped)
    ]
    region = [{"x2": Fr(1), None: Fr(2)}, {"x2": Fr(-1), None: 1 + t}]
    return solve_max_min(["x2"], entries, region)


def branchB_f3b(t):
    """Line {A=0, B=0}: x2 = t, x1 = 2+t(1-x3), x3 free in [-2,2].
    Entries: C = 1 (const), C2 = 1+t-x3, facet slack t(x3-1), box (incl. x1 slacks)."""
    entries = [
        {None: Fr(1)},                          # C = 1+t-x2 = 1
        {"x3": Fr(-1), None: 1 + t},            # C2
        {"x3": t, None: -t},                    # facet slack = 2-x1
        {"x3": Fr(1), None: Fr(2)},             # x3+2
        {"x3": Fr(-1), None: Fr(2)},            # 2-x3
        {None: 2 + t},                          # x2+2
        {None: 2 - t},                          # 2-x2
        {"x3": -t, None: 4 + t},                # x1+2
        {"x3": t, None: -t},                    # 2-x1 (dup of facet slack)
    ]
    region = [{"x3": Fr(1), None: Fr(2)}, {"x3": Fr(-1), None: Fr(2)}]
    return solve_max_min(["x3"], entries, region)


# ---- run ----------------------------------------------------------------

REG = {
    "1 F3a root s(t)":        (root_f3a, [Fr(1), Fr(3, 4), Fr(0), Fr(1, 4), Fr(1, 2)]),
    "2 F3b root s(t)":        (root_f3b, [Fr(1), Fr(3, 4), Fr(0), Fr(1, 16), Fr(1, 4)]),
    "3 F3c root s(t)":        (root_f3c, [Fr(0)] * 5),
    "4 F3a branch_A margin":  (branchA_f3a, [Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 5), Fr(1, 3)]),
    "5 F3b branch_A margin":  (branchA_f3b, [Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 20), Fr(1, 6)]),
    "6 F3c branch_A margin":  (branchA_f3c, [Fr(0)] * 5),
    "7 F3c branch_B margin":  (branchB_f3c, [Fr(1, 4), Fr(1, 16), Fr(1), Fr(1, 16), Fr(1, 4)]),
    "8 F3b branch_B margin":  (branchB_f3b, [Fr(1), Fr(3, 5), Fr(1), Fr(1, 20), Fr(1, 6)]),
}

all_ok = True
for label, (fn, reg) in REG.items():
    computed = []
    pts = []
    for t in TGRID:
        val, pt = fn(t)
        computed.append(val)
        pts.append(pt)
    ok = computed == reg
    all_ok = all_ok and ok
    print(f"== {label}: {'MATCH' if ok else 'MISMATCH'}")
    for i, t in enumerate(TGRID):
        print(f"   t={TNAMES[i]:>4}  computed={computed[i]}  registered={reg[i]}"
              + ("" if computed[i] == reg[i] else "   <-- DIFF"))
        if pts[i] is not None:
            pt = {k: v for k, v in pts[i].items() if k != "v"}
            print(f"        argmax: {pt}")
print("OVERALL:", "ALL MATCH" if all_ok else "MISMATCH FOUND")
