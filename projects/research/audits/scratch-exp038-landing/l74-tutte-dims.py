#!/usr/bin/env python3
"""λ74 scratch input, part 2 — classical power-inverse dims from the
Tutte polynomial (Ardila–Postnikov FPSAC 2009 formulas, [C-30]):
  Hilb(C'_{A,0};q)  = q^{n-r} * T_A(1+q, 1)     (Post-Shapiro-Shapiro)
  Hilb(C'_{A,-1};q) = q^{n-r} * T_A(1, 1/q)      (Dahmen-Micchelli)
  Hilb(C'_{A,-2};q) = q^{n-r} * T_A(0, 1/q)      (Holtz-Ron)
r=2 for line arrangements; n = #lines. dims = value at q=1 (after
clearing the prefactor: dim = T(.,.) evaluated with q=1 i.e. the
constant... careful: Hilb is a POLYNOMIAL in q; dim = Hilb(1). The
prefactor q^{n-r} evaluated at q=1 is 1, so dim = T(...)|_{q=1}.
Exact Fractions; matroids U_{2,n} (concurrent toys) verified in
part 1. MEASUREMENT ONLY (classical arithmetic), no adjudication.
"""
from fractions import Fraction as F
from itertools import combinations

def tutte_U2_eval(n, x, y):
    """All-subsets Whitney rank form, evaluated at (x,y)."""
    s = F(0)
    for k in range(n + 1):
        for _ in combinations(range(n), k):
            rS = min(k, 2)
            a, b = 2 - rS, k - rS
            s += (x - 1) ** a * (y - 1) ** b
    return s

def dims(n):
    """dim C'_{A,k} = Hilb(1) = T evaluated per the three formulas
    with q=1: x-arg/y-arg substituted then q^{n-2}*poly(1)=poly(1)."""
    # Hilb(C'_{A,0};q) = q^{n-2} T(1+q, 1): poly in q = T(1+q,1);
    # dim = T(1+1, 1) = T(2, 1)
    d0 = tutte_U2_eval(n, F(2), F(1))
    # Hilb(C'_{A,-1};q) = q^{n-2} T(1, 1/q): dim = T(1, 1)
    dm1 = tutte_U2_eval(n, F(1), F(1))
    # Hilb(C'_{A,-2};q) = q^{n-2} T(0, 1/q): dim = T(0, 1)
    dm2 = tutte_U2_eval(n, F(0), F(1))
    return d0, dm1, dm2

for n, label in [(2, "toy-2-near-parallel (U22: parallel pair)"),
                 (3, "toy-3-concurrent (U23)"),
                 (4, "toy-4-concurrent (U24)")]:
    d0, dm1, dm2 = dims(n)
    print("%s: dim C'_{A,0} = %s | dim C'_{A,-1} = %s | dim C'_{A,-2} = %s"
          % (label, d0, dm1, dm2))

# sanity: dim C'_{A,-1} counts #bounded-type regions for central
# arrangements? For a CENTRAL arrangement in R^2 there are NO
# bounded regions; Dahmen-Micchelli dim C'_{A,-1} for U_{2,n}:
# T(1,1) = #bases = C(n,2). Print alongside.
for n in (2, 3, 4):
    print("  U_{2,%d}: T(1,1) = #bases = C(%d,2) = %d"
          % (n, n, n * (n - 1) // 2))
