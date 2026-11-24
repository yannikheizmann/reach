#!/usr/bin/env python3
"""ADVERSARIAL probe: R2 identity max(l1,l2) = (l1+l2+sigma(l1-l2)
+sigma(l2-l1))/2 — INDEPENDENT implementation, structured edge cases
+ seeded random; plus the zero-extension BRIDGE identity A4:
max(a,b) = max(0,a,b) + max(0,-a,-b) - sigma(-a) - sigma(-b)
(the missing justification for P2's a-fortiori direction); plus the
sign-closure check of the frozen build_atoms (one stored line must
give both sigma(+l) and sigma(-l) singles)."""
import importlib.util
import os
import random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    s = importlib.util.spec_from_file_location(
        name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C = _load("adv-b2-common")
sigma = C.sigma


def lin(cf, x):
    return cf[0] * x[0] + cf[1] * x[1] + cf[2]


r2_fail = a4_fail = n = 0


def check(a, b, x, note):
    global r2_fail, a4_fail, n
    n += 1
    av, bv = lin(a, x), lin(b, x)
    lhs = max(av, bv)
    r2 = (av + bv + sigma(av - bv) + sigma(bv - av)) / 2
    if lhs != r2:
        r2_fail += 1
        print("R2 FAIL:", a, b, x, note)
    a4 = (max(F(0), av, bv) + max(F(0), -av, -bv)
          - sigma(-av) - sigma(-bv))
    if lhs != a4:
        a4_fail += 1
        print("A4 FAIL:", a, b, x, note)


rng = random.Random(20261120)


def rf():
    return F(rng.randint(-49, 49), rng.randint(1, 9))


for _ in range(300):
    a, b = (rf(), rf(), rf()), (rf(), rf(), rf())
    for _ in range(3):
        check(a, b, (rf(), rf()), "random")

BIG = F(10 ** 18 + 3)
edge = [
    ((1, 0, 0), (1, 0, 0), (5, -7), "l1 == l2 (identical)"),
    ((1, 0, 0), (-1, 0, 0), (5, -7), "l1 == -l2"),
    ((1, 0, 0), (-1, 0, 0), (-5, 7), "l1 == -l2, other side"),
    ((1, 0, 0), (0, 0, 4), (3, -9), "l2 constant"),
    ((1, 0, 0), (0, 0, -4), (-3, 9), "l2 constant negative"),
    ((0, 0, -6), (1, 1, 2), (3, -9), "l1 constant"),
    ((0, 0, 3), (0, 0, -2), (11, 13), "both constant"),
    ((BIG, -BIG, F(1, 10 ** 12)), (-BIG, F(3, 7), -F(1, 10 ** 12)),
     (F(1, 10 ** 9), -7), "huge rationals"),
    ((BIG, -BIG, F(1, 10 ** 12)), (-BIG, F(3, 7), -F(1, 10 ** 12)),
     (-BIG, F(1, 10 ** 15)), "huge, near-tie"),
    ((1, 1, 0), (1, -1, 0), (4, 4), "point ON kink a=b"),
    ((1, 1, 0), (1, -1, 0), (-4, -4), "point ON kink, negated"),
    ((1, 1, 0), (1, -1, 0), (0, 0), "origin, both zero"),
    ((1, 0, 0), (0, 1, 0), (0, 0), "crossing at origin"),
    ((1, 0, 0), (0, 1, 0), (F(10 ** 9), F(10 ** 9)), "far ON kink"),
    ((1, 0, F(1, 3)), (F(1, 3), 0, F(-1, 3)), (-1, F(1, 5)),
     "parallel lines, ON kink"),
    ((1, 0, F(1, 3)), (F(1, 3), 0, F(-1, 3)), (F(-1, 2), F(1, 5)),
     "parallel lines, off kink"),
]
for (a, b, x, note) in edge:
    check(tuple(map(F, a)), tuple(map(F, b)), (F(x[0]), F(x[1])), note)

print(f"R2 identity: {n} instances (random + structured edge cases), "
      f"{r2_fail} failures")
print(f"A4 bridge identity max(a,b)=max(0,a,b)+max(0,-a,-b)-s(-a)-s(-b): "
      f"{n} instances, {a4_fail} failures")

# ---- sign closure of the frozen build_atoms: one stored line yields
# both sigma(+l) and sigma(-l) singles (so ONE difference line in the
# library suffices for sigma(+(l1-l2)) and sigma(-(l1-l2))) ----
ats = C.our_atoms()
singles = [a for a in ats if a["kind"] == "s"]
assert len(singles) == 8
by_cl = {}
for a in singles:
    by_cl.setdefault(a["cl"], set()).add(a["s"])
assert len(by_cl) == 4 and all(v == {1, -1} for v in by_cl.values())
print("sign closure: build_atoms emits s in {+1,-1} per canonical line "
      "(8 singles over 4 lines): VERIFIED")

# ---- the subsumption is LIBRARY-GLOBAL, not crossing-local: explicit
# atom-level R2 decomposition of max(x1,x2), checked far from the
# wall-pair crossing and exactly on the kink ----
fs = C.forms()
dual = [f for f in fs if f["form"] == (F(1), F(-1), F(0))][0]
spos = [a for a in singles if a["cl"] == dual["cl"] and a["s"] == 1][0]
sneg = [a for a in singles if a["cl"] == dual["cl"] and a["s"] == -1][0]


def combo(x):
    return (F(1, 2) * x[0] + F(1, 2) * x[1]
            + F(1, 2) * C.our_val(spos, x) + F(1, 2) * C.our_val(sneg, x))


far = [(F(10 ** 9), F(10 ** 9)), (F(10 ** 9), F(-10 ** 9 + 7)),
       (F(-10 ** 9), F(10 ** 9 - 3)), (F(1, 10 ** 6), F(-1, 10 ** 6)),
       (F(0), F(0)), (F(5, 7), F(5, 7)), (F(2), F(9))]
bad = [x for x in far if combo(x) != max(x[0], x[1])]
print(f"max(x1,x2) via explicit R2 atom decomposition (incl. points 1e9 "
      f"from the crossing, on the kink, at the crossing): "
      f"{len(far)} checked, {len(bad)} mismatches")
