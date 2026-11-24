#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
m009-l2lift-preregistration-spotcheck.py — THE
PRE-REGISTRATION SPOT-CHECK for the M009 LEVEL-2 LIFT unit
(queue item 2: the second-level reader-bias wall inventory).
A THROWAWAY instrument (the p51/p52 precedent): it
machine-computes the first-hand-derived wall tables BELOW so
the design draft freezes only machine-confirmed predictions.
NOT the probe engine; the registered engine is written at the
registration commit. Reuses the frozen exp-022 probe.py
machinery READ-ONLY (the registered instrument L.structure /
P.struct_key / the walls_on_line bisection).

THE QUESTION (M009 §7(2)): every registered exp-022 family
freezes the LEVEL-2 READER BIASES at zero — the level-1
dictionary's strength/corner BIAS walls have no level-2 analog
on the books. Does the level-1 dictionary (the
composed-form-extremum degeneracy equations + the five-type
classification) LIFT through the composition to the
second-level reader's OWN bias parameter, or do new wall
types appear? The carrier-relative law (the bridge note §B)
predicts: the walls are the composed masked forms'
extremum-on-the-parent-cell degeneracies — positions
following the composed carriers.

THE FRAME: the registered exp-022 skeleton [2,2,3,1]; box
[−2,2]²; the out row (1,−1,1) bias 0. The level-1 units and
the reader rows per family; THE SWEEP PARAMETER = the first
(or third) reader row's bias d^{(2)}. The structural key =
the registered drift-free key (skof). Walls = the key-change
brackets (exact bisection depth 20).

THE FIRST-HAND TABLES (to be machine-checked here; every
discrepancy = a pre-freeze catch):

  L2-A: level-1 r1=(1,1), r2=(1,-1), d1=d2=0; reader rows
    (1,-1),(1,-1),(0,1) biases (D,0,0); sweep D over [-6,6].
    HAND WALLS {-4, 0, 4}: the per-parent-cell composed
    forms' extrema: cell (1,1): 2x2+D ∈ [-4+D, 4+D] →
    walls at D=-4 (max) / D=4 (min); cell (1,0): (x1+x2)+D ∈
    [0+D, 4+D] → D=-4 (max) / D=0 (min); cell (0,1):
    (x2-x1)+D ∈ [-4+D, 0+D] → D=0 (max) / D=4 (min); cell
    (0,0): the constant D → the zero-form bloom at D=0.
  L2-B: the U3 dead-unit skeleton (axis rows, d1=-3, d2=0;
    reader (1,-n1),(1,-n2),(0,1), n1=1, n2=2; biases (D,0,0)):
    the parent cells (0,0),(0,1); on (0,1): -n1*x2+D ∈
    [D-2n1, D] → walls D=0 (max) / D=2n1 (min); on (0,0): the
    constant D → the bloom at 0. HAND WALLS {0, 2}.
  L2-C: L2-B with n1=1/2 → HAND WALLS {0, 1} — the
    carrier-position law (the wall at 2*n1).
  L2-D: the U1 skeleton; reader biases (0,0,D3); sweep D3
    (the (0,1)-row reads only u2): on the (.,1) cells:
    (x1-x2)+D3 ∈ [0+D3, 4+D3] → walls {-4, 0}; on the (.,0)
    cells: the constant D3 → the bloom at 0. HAND WALLS
    {-4, 0}.
  L2-E: the U1 skeleton with nu=3/2; reader biases (D,0,0):
    cell (1,1): (1-nu)x1+(1+nu)x2+D ∈ [-2nu+D, 4+D]... the
    extremum walls: max 4 at (2,2) → D=-4; min -2*nu*2/... at
    nu=3/2: min -6 → D=6; cell (1,0): [0+D, 4+D] → {-4, 0};
    cell (0,1): -nu(x1-x2)+D ∈ [-4nu+D, 0+D] → {0, 4nu}={0,6};
    cell (0,0): {0}. HAND WALLS {-4, 0, 6} — THE LEVEL-2
    CORNER LAW: the +wall at 4*nu = 2(|1-nu|+|1+nu|), the
    SAME closed form as the registered level-1 corner wall
    (exp-022 S1) — the dictionary LIFTING through the
    composition.

ALSO MEASURED (recorded, not primary): the wall-point keys
(the spike/through/bloom classification inputs) and the
flank-class census per wall.
"""

import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "experiments", "exp-022-general-unit-walls")
HERE = os.path.abspath(HERE)
sys.path.insert(0, HERE)

spec = importlib.util.spec_from_file_location(
    "probe", os.path.join(HERE, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)
L, rp = P.L, P.rp


def net_l2(r1, r2, d1, d2, nus, dbias, which, nu_out=(F(1), F(-1), F(1))):
    """The exp-022 skeleton with the reader-bias parameter.
    which=0: biases (dbias, 0, 0); which=2: (0, 0, dbias)."""
    biases = [F(0), F(0), F(0)]
    biases[which] = dbias
    return rp.Net([2, 2, 3, 1], [
        ([[F(r1[0]), F(r1[1])], [F(r2[0]), F(r2[1])]],
         [F(d1), F(d2)]),
        ([[F(1), F(-nus[0])], [F(1), F(-nus[1])], [F(0), F(1)]],
         biases),
        ([list(nu_out)], [F(0)]),
    ])


def key_at(net):
    st = L.structure(net)
    return P.struct_key(st)


def walls_on_line(samples, net_at, depth=20):
    keys = [net_at(x) for x in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = net_at(mid)
            if km == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    return brackets


def sweep(name, samples, net_at, hand_walls):
    """hand_walls: the ordered list of expected bracket
    midpoints — a position listed TWICE = a double event
    (two brackets). The count AND positions must match."""
    brs = walls_on_line(samples, net_at)
    say("--", name)
    say("   brackets:", [tuple(str(x) for x in br) for br in brs])
    got = [((br[0] + br[1]) / 2) for br in brs]
    ok = len(got) == len(hand_walls)
    if ok:
        for g, w in zip(got, hand_walls):
            if abs(g - w) > F(1, 1000):
                ok = False
    say("   hand brackets:", [str(w) for w in hand_walls],
        "MATCH" if ok else "CATCH")
    # the wall-point keys (the classification input)
    if ok:
        for w in sorted(set(hand_walls)):
            kl = net_at(w - F(1, 64))
            kw = net_at(w)
            kr = net_at(w + F(1, 64))
            cls = "SPIKE" if kw not in (kl, kr) else (
                "THROUGH" if kl != kr else "SHADOWED-POINT")
            say("   wall %s: %s (left==right? %s)"
                % (str(w), cls, str(kl == kr)))
    return brs, ok


def say(*a):
    print(*a, flush=True)


def main():
    say("M009 LEVEL-2 LIFT — the pre-registration spot-check")
    ncatch = 0
    S33 = [F(-6) + F(12) * F(i, 32) for i in range(33)]

    # L2-A: U1 skeleton, nu=1, sweep the first reader bias
    # [refined after the v1 catch: the wall at 0 is a DOUBLE
    # event — the bloom + the branch deaths coincide]
    brs, ok = sweep("L2-A (generic skeleton, nu=1, D1 sweep)",
                    S33,
                    lambda D: key_at(net_l2(
                        (1, 1), (1, -1), 0, 0, (F(1), F(1)),
                        D, 0)),
                    [F(-4), F(0), F(0), F(4)])
    ncatch += 0 if ok else 1

    # L2-B: the U3 dead-unit skeleton, n1=1, n2=2
    brs, ok = sweep("L2-B (dead-unit, n1=1, n2=2, D1 sweep)",
                    S33,
                    lambda D: key_at(net_l2(
                        (1, 0), (0, 1), -3, 0,
                        (F(1), F(2)), D, 0)),
                    [F(0), F(0), F(2)])
    ncatch += 0 if ok else 1

    # L2-C: n1=1/2 — the carrier-position law
    brs, ok = sweep("L2-C (dead-unit, n1=1/2, n2=2, D1 sweep)",
                    S33,
                    lambda D: key_at(net_l2(
                        (1, 0), (0, 1), -3, 0,
                        (F(1, 2), F(2)), D, 0)),
                    [F(0), F(0), F(1)])
    ncatch += 0 if ok else 1

    # L2-D: the U1 skeleton, the third reader row's bias
    # [CORRECTED after the v1 catch: the -2 wall — a NON-FD
    # joint death (the dupe-line joint {t1!=t2} on cell
    # (1,1): the segment {x2=0, x1 in [0,2]} dies at
    # D3 = -2 on the t3=1 side) — the first hand pass missed
    # it (it tracked only the FD-relevant branch deaths, not
    # the full dims table in the registered key)]
    brs, ok = sweep("L2-D (generic skeleton, nu=1, D3 sweep)",
                    S33,
                    lambda D: key_at(net_l2(
                        (1, 1), (1, -1), 0, 0, (F(1), F(1)),
                        D, 2)),
                    [F(-4), F(-2), F(0), F(0)])
    ncatch += 0 if ok else 1

    # L2-E: the U1 skeleton with nu=3/2 — the corner lift
    brs, ok = sweep("L2-E (generic skeleton, nu=3/2, D1 sweep)",
                    S33,
                    lambda D: key_at(net_l2(
                        (1, 1), (1, -1), 0, 0,
                        (F(3, 2), F(3, 2)), D, 0)),
                    [F(-4), F(0), F(0), F(6)])
    ncatch += 0 if ok else 1

    say("TOTAL FAMILY CATCHES:", ncatch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
