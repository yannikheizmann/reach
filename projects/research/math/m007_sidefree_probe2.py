#!/usr/bin/env python3
"""M007 §6.7 DRAFT probe 2 (2026-11-18): the CONE example E3 —
the s≡0-stratum liveness channel, machine-checked BEFORE it
enters the note.

Example 3 (stratum channel; first-order s-tests are blind):
  [2,4,1,1]; rows u0 = x1, u1 = x1 (PINNED structural pair),
  u2 = x1 - t*x2, u3 = x1 + t*x2 (t the ONLY free parameter,
  in the W0 rows); PARENT mask s = (1,0,1,1): entries
  (x1,+1), (x1,-1), (x1-t*x2,+1), (x1+t*x2,+1), box.
  R_M(t) = {x1 = 0} ∩ {x1 >= t*x2} ∩ {x1 >= -t*x2} ∩ box:
  at t = 0 the segment {x1 = 0} x [-2,2] (dim 1); at t != 0
  the single point (0,0) (dim 0).  M' = {u2,u3,box}:
  R_M'(t) = {x1 >= |t*x2|} ∩ box is 2-dim for all t, and
  s(t) = sup_{R_M'(t)} min(x1, -x1) = -sup|x1-over... = 0 for
  ALL t (the cone apex (0,0) always touches {x1 = 0}).
  So the structural pair (u0,u1) is LIVE (dim 1 -> 0) with
  s IDENTICALLY 0: no first-order s-criterion can see it.
  PRE-REGISTERED predictions:
  - t in {-1/4, 1/4}: parent dim 0; pairs at parent mask:
    [('u0','u1')] only (u2,u3 not proportional to x1 off 0).
  - t = 0: parent dim 1; pairs: [('u0','u1'), ('u1','u2'),
    ('u1','u3')] ((u0,u2)/(u0,u3)/(u2,u3) have same-sign
    sigma-lambda products: not pairs).
  All other certificates at the mask are PRINTED and recorded
  (not predicted): FD degeneracy at t=0 (all four rows equal
  x1) may register term/grouping certificates.

Exact Fractions; CPU-only; no randomness.  Output preserved in
m007_sidefree_probe2-output.txt.
"""

import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run1", os.path.join(HERE, "m008_d3_scanner.py"))
rp = M.rp


def net3(t):
    """Cone family: u0 = u1 = x1 pinned; u2 = x1 - t*x2;
    u3 = x1 + t*x2."""
    return rp.Net([2, 4, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)],
          [F(1), F(-t)], [F(1), F(t)]],
         [F(0), F(0), F(0), F(0)]),
        ([[F(1), F(0), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


PARENT = ("P", (1, 0, 1, 1))


def main():
    fails = []
    print("M007 §6.7 draft probe 2: the CONE example E3 "
          "(s≡0-stratum channel)")
    for t, want_dim, want_pairs in (
            (F(-1, 4), 0, [("u0", "u1")]),
            (F(0), 1,
             [("u0", "u1"), ("u1", "u2"), ("u1", "u3")]),
            (F(1, 4), 0, [("u0", "u1")])):
        net = net3(t)
        certs, key, attrs, degmiss, st = M.analyze(net)
        lists = M.mask_lists(net)
        dim, _ = M.dim_pts(M.to_cons(lists[PARENT]), 2)
        prs = sorted(set(
            (c[2], c[3]) for c in certs
            if c[0] == "pair" and c[1] == PARENT))
        others = [c for c in certs if c[1] == PARENT
                  and c[0] != "pair"]
        ok = dim == want_dim and prs == want_pairs
        print(f"   E3 parent t={t}: dim {dim} (want {want_dim}), "
              f"pairs {prs} -> {'PASS' if ok else 'FAIL'}")
        print(f"      other certs at mask: {others}")
        if not ok:
            fails.append(f"E3 parent t={t}")

    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
