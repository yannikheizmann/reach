#!/usr/bin/env python3
"""M007 corroboration: the T1 (gated-extremum/box-exit) and T4
(triple-concurrency) wall types, in one sweep.

PREDICTION (derived BEFORE execution, recorded here first):
Net [2,3,1,1]: level-1 units u1 = x1, u2 = x2, u3 = x1+x2-c
(lines x1=0, x2=0, x1+x2=c); level-2 passthrough z1 = u1; out =
z1. Box B = [-2,2]^2. The structural class (parent dims over the
8 patterns + paths) as a function of c:
- the three level-1 lines are concurrent at the box center iff
  c = 0 (T4): the parent pattern (1,1,0) = {x1>0} cap {x2>0} cap
  {x1+x2<c} is a 2-dim triangle for c>0, a 2-dim wedge for c<0,
  and EMPTY at c=0 (at c=0 it is {x1>0, x2>0, x1+x2<0} = empty)
  -> a class wall at c = 0;
- the anti-diagonal x1+x2 = c exits the box iff |c| >= 4 (T1:
  tangency at the corners (2,2) resp. (-2,-2)) -> class walls at
  c = -4 and c = +4;
- no pairwise coincidences (distinct normals), no zero forms, no
  terminal coincidences (terminals are s1*x1 in {0, x1}, merge
  structure constant in c).
PREDICTED WALL SET on the c-line: exactly {-4, 0, 4}.

Exact Fractions; CPU-only; bisection depth 20; the drift-free
structural key (exp-022's registered instrument).
"""
import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP22 = os.path.normpath(os.path.join(HERE, "..", "experiments",
                                      "exp-022-general-unit-walls"))
sys.path.insert(0, EXP22)

spec = importlib.util.spec_from_file_location("probe",
                                              os.path.join(EXP22, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)
L, rp = P.L, P.rp


def net_conc(c):
    return rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(0), F(1)], [F(1), F(1)]],
         [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def sk(c):
    st = L.structure(net_conc(c))
    return P.struct_key(st), st


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


def main():
    samples = fine(F(-6), F(6), 48)
    keys = [sk(c)[0] for c in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        if keys[i - 1] == keys[i]:
            continue
        klo = keys[i - 1]
        for _ in range(20):
            mid = (lo + hi) / 2
            if sk(mid)[0] == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    pred = {F(-4), F(0), F(4)}
    unmatched_br = [b for b in brackets
                    if not any(b[0] <= p <= b[1] for p in pred)]
    missing = [p for p in pred
               if not any(b[0] <= p <= b[1] for b in brackets)]
    ok = not unmatched_br and not missing
    print("T1/T4 concurrency sweep: brackets "
          f"{[(str(a), str(b)) for (a, b) in brackets]}")
    print(f"predicted walls: {sorted(pred)}; "
          f"unmatched brackets: {unmatched_br}; missing: {missing}")
    print(f"RESULT: {'ALL PASS — walls exactly {-4, 0, 4}' if ok else 'MISMATCH — investigate'}")

    # mechanism witnesses: dims1 at c in {-1, 0, 1} and {-3, -4, -5}
    for c in (F(-1), F(0), F(1)):
        _, st = sk(c)
        d110 = st["dims1"][(1, 1, 0)]
        print(f"  witness: dims1[(1,1,0)] at c={c}: {d110}")
    for c in (F(-5), F(-4), F(-3)):
        _, st = sk(c)
        live = sum(1 for v in st["dims1"].values() if v == 2)
        print(f"  witness: #full-dim parents at c={c}: {live}/8")


if __name__ == "__main__":
    main()
