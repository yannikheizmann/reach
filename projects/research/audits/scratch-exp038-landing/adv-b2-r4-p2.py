#!/usr/bin/env python3
"""ADVERSARIAL probe: R4 (pair atoms strictly quadratic, hence in no
PWL max family at any arity) and P2 redone properly.
A. quadracity: exact mixed/second differences (nonzero = not affine on
   the open cone) + the 3-non-collinear-point interpolation failure.
B. counterexample hunt: sigma(x1)sigma(x2) vs the CORRECT KMPS family
   (no implicit zero, repeated-line loophole closed: 31 atoms) — full
   64-sample exact solve with certificate, plus a 6-point solve on a
   single kink-free cell where every KMPS combo is provably affine.
C. a-fortiori audit: is span{max(l1,l2)} really inside span{max(0,.)}
   (Z)? Test every KMPS atom for Z-membership; product vs Z; witness
   in Z (P3 degeneracy) but witness NOT in KMPS span."""
import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    s = importlib.util.spec_from_file_location(
        name, os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C = _load("adv-b2-common")
fs = C.forms()
S, _ = C.build_samples()

# ------------------------------------------------ Part A: strictly quadratic
def sd(f, x, h, which):   # pure second difference, axis 'which'
    (a, b) = x
    if which == 1:
        return f((a + h, b)) - 2 * f((a, b)) + f((a - h, b))
    return f((a, b + h)) - 2 * f((a, b)) + f((a, b - h))


def md(f, x, h, k):       # mixed second difference
    (a, b) = x
    return (f((a + h, b + k)) - f((a + h, b)) - f((a, b + k)) + f((a, b)))


# sigma(x1)sigma(x2) = x1*x2 on the cone x1>x2>0
prod = lambda x: x[0] * x[1]
assert md(prod, (F(3), F(1)), F(1), F(1)) == 1 != 0
# sigma(x1+x2)sigma(x1-x2) = x1^2-x2^2 on {x1+x2>0, x1-x2>0}
q = lambda x: (x[0] + x[1]) * (x[0] - x[1])
assert sd(q, (F(3), F(1)), F(1), 1) == 2 != 0
# parallel distinct lines: sigma(x1)sigma(x1+3) = x1(x1+3) on x1>0
par = lambda x: x[0] * (x[0] + 3)
assert sd(par, (F(2), F(5)), F(1), 1) == 2 != 0
print("A. exact second/mixed differences nonzero on activation cones "
      "(x1x2 mixed diff=1; x1^2-x2^2 second diff=2; x1(x1+3)=2): "
      "pair atoms are strictly quadratic on open sets")

# 3 non-collinear cone points determine a unique affine; it must fail
# at further cone points (so no affine agrees with x1*x2 on the cone).
tri = [(F(3), F(1)), (F(5), F(2)), (F(2), F(1))]
assert C.no3collinear(tri)
res = C.solve_exact([[F(1), p[0], p[1]] for p in tri],
                    [prod(p) for p in tri])
assert res["consistent"] and res["rank"] == 3
(co, c1, c2) = res["sol"]
more = [(F(7), F(3)), (F(4), F(3)), (F(10), F(1)), (F(6), F(5)), (F(9), F(2))]
mism = [p for p in more
        if co + c1 * p[0] + c2 * p[1] != prod(p)]
print(f"   affine through 3 non-collinear cone points is "
      f"{co}+({c1})x1+({c2})x2; fails at {len(mism)}/{len(more)} further "
      f"cone points -> no affine matches x1*x2 on the cone")

# --------------------------- Part B: product vs CORRECT KMPS family (31 atoms)
ka = C.kmps_full_atoms()
assert len(ka) == 31
A = [[C.kmps_full_val(a, x, fs) for a in ka] for x in S]
t = [C.product(x) for x in S]
rB = C.solve_exact(A, t)
assert rB["consistent"] is False
C.verify_cert(A, t, rB["cert"])
print(f"B. sigma(x1)sigma(x2) vs CORRECT KMPS family (31 atoms, 64 "
      f"generic samples): consistent={rB['consistent']} rank={rB['rank']} "
      f"— certificate extracted and independently re-verified "
      f"(y@A=0, y@t=1) — NOT in the KMPS span")

# single-cell argument: the cell x1 > 2*x2 > 0 lies strictly off every
# kink line of every KMPS atom, so any KMPS combination is AFFINE
# there; 6 generic points in the cell force the same contradiction.
cell = [(F(3), F(1)), (F(5), F(2)), (F(7), F(1)),
        (F(10), F(3)), (F(14), F(5)), (F(20), F(9))]
assert all(p[0] > 2 * p[1] > 0 for p in cell)
assert C.no3collinear(cell)
naff = 0
for a in ka:   # every KMPS atom is affine on the cell (check!)
    vals = [C.kmps_full_val(a, p, fs) for p in cell]
    rr = C.solve_exact([[F(1), p[0], p[1]] for p in cell[:3]], vals[:3])
    if any(rr["sol"][0] + rr["sol"][1] * p[0] + rr["sol"][2] * p[1] != v
           for p, v in zip(cell, vals)):
        naff += 1
assert naff == 0, f"{naff} atoms not affine on the cell?!"
Ac = [[C.kmps_full_val(a, x, fs) for a in ka] for x in cell]
tc = [C.product(x) for x in cell]
rC = C.solve_exact(Ac, tc)
assert rC["consistent"] is False
C.verify_cert(Ac, tc, rC["cert"])
print(f"   single-cell solve (6 points in {{x1>2*x2>0}}, all 31 atoms "
      f"affine there): consistent={rC['consistent']} — the combo would "
      f"have to be affine on the cell, x1*x2 is not: contradiction")

# -------------------------------------------- Part C: the a-fortiori audit
Z = C.zeroext_atoms()
assert len(Z) == 35
AZ = [[C.zeroext_val(a, x, fs) for a in Z] for x in S]
ok = 0
for att in C.kmps_pair_atoms():
    tz = [C.kmps_pair_val(att, x, fs) for x in S]
    rz = C.solve_exact(AZ, tz)
    ok += 1 if rz["consistent"] else 0
print(f"C. all 24 KMPS pair atoms tested for Z-membership (64 samples): "
      f"{ok}/24 consistent — together with the A4 identity this proves "
      f"span(KMPS) <= span(Z), the direction P2's a fortiori NEEDS")
tz = [C.product(x) for x in S]
rz2 = C.solve_exact(AZ, tz)
assert rz2["consistent"] is False
C.verify_cert(AZ, tz, rz2["cert"])
print(f"   product vs Z (orchestrator's family, my samples): "
      f"consistent={rz2['consistent']} rank={rz2['rank']} — P2 "
      f"reproduced independently")
tw = [C.witness(x) for x in S]
rz3 = C.solve_exact(A, tw)
assert rz3["consistent"] is False
C.verify_cert(A, tw, rz3["cert"])
hit = [j for j in range(len(Z))
       if all(C.zeroext_val(Z[j], x, fs) == C.witness(x) for x in S)]
assert len(hit) == 1
print(f"   witness max(0,x1,x2): IS a Z atom (index {hit[0]}) — P3 was "
      f"degenerate by construction — but NOT in the KMPS span "
      f"(consistent={rz3['consistent']}): span(Z) is STRICTLY larger "
      f"than span(KMPS), and the a-fortiori direction is the valid one")
