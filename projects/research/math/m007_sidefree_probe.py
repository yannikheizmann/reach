#!/usr/bin/env python3
"""M007 §6.7 DRAFT probe (2026-11-18): machine-check the two
side-free-liveness examples BEFORE they enter the note.

Example 1 (emptiness mechanism; structural pair can be live):
  [2,2,1,1]; rows PINNED u0 = x1, u1 = x1; z = u0 + a (b1 = a,
  the ONLY free parameter); mask s=(1,0), t=(1): entries
  (x1,+1), (x1,-1), (x1+a,+1), box.
  Claims: dim(path mask) = 1 at a >= 0, None at a < 0; at a=0
  the mask hosts pairs (u0,u1) [STRUCTURAL] and (u1,z0)
  [non-structural]; at a != 0 only (u0,u1) persists; at the
  PARENT mask (P,(1,0)) dim = 1 at ALL a (z absent) and the
  structural pair there is never live (dim constant).

Example 2 (wedge recovery; refutes fixed-witness criteria):
  [2,2,1,1]; rows u0 = x1 PINNED, u1 = x1 + c (c free);
  z = u0 + a (a free); same mask.
  Claims: dim(path mask) at (a,c)=(0,0) is 1 with pairs
  (u0,u1) and (u1,z0); at (a,c)=(1/4,-1/4) dim = 2 (recovery,
  both pairs broken); at (a,c)=(-1/4,1/4) dim = None
  (emptiness flip the other way).

Exact Fractions; CPU-only; no randomness.  Output preserved in
m007_sidefree_probe-output.txt.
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


def net1(a):
    """Example 1: rows pinned equal; z = u0 + a."""
    return rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)]], [F(0), F(0)]),
        ([[F(1), F(0)]], [F(a)]),
        ([[F(1)]], [F(0)]),
    ])


def net2(a, c):
    """Example 2: u1 = x1 + c free; z = u0 + a free."""
    return rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(1), F(0)]], [F(0), F(c)]),
        ([[F(1), F(0)]], [F(a)]),
        ([[F(1)]], [F(0)]),
    ])


PATH = ("T", (1, 0), (1,))
PARENT = ("P", (1, 0))


def pairs_at(certs, mask):
    return sorted(set(
        (c[2], c[3]) for c in certs
        if c[0] == "pair" and c[1] == mask))


def dims_and_pairs(net, mask):
    certs, key, attrs, degmiss, st = M.analyze(net)
    lists = M.mask_lists(net)
    dim, _ = M.dim_pts(M.to_cons(lists[mask]), 2)
    return dim, pairs_at(certs, mask)


def main():
    fails = []
    print("M007 §6.7 draft probe: the two side-free-liveness examples")

    # ---------------- Example 1 ----------------
    for a, want_dim in ((F(-1, 4), None), (F(0), 1), (F(1, 4), 1)):
        dim, prs = dims_and_pairs(net1(a), PATH)
        want_pairs = ([("u0", "u1"), ("u1", "z0")] if a == 0
                      else [("u0", "u1")])
        ok = dim == want_dim and prs == want_pairs
        print(f"   E1 path a={a}: dim {dim} (want {want_dim}), "
              f"pairs {prs} -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"E1 path a={a}")
    for a in (F(-1, 4), F(0), F(1, 4)):
        dim, prs = dims_and_pairs(net1(a), PARENT)
        ok = dim == 1 and prs == [("u0", "u1")]
        print(f"   E1 parent a={a}: dim {dim} (want 1, constant), "
              f"pairs {prs} -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"E1 parent a={a}")

    # ---------------- Example 2 ----------------
    for (a, c), want_dim, want_pairs in (
            ((F(0), F(0)), 1, [("u0", "u1"), ("u1", "z0")]),
            ((F(1, 4), F(-1, 4)), 2, []),
            ((F(-1, 4), F(1, 4)), None, [])):
        dim, prs = dims_and_pairs(net2(a, c), PATH)
        ok = dim == want_dim and prs == want_pairs
        print(f"   E2 path (a,c)=({a},{c}): dim {dim} "
              f"(want {want_dim}), pairs {prs} -> "
              f"{'PASS' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"E2 path (a,c)=({a},{c})")

    print()
    print("RESULT: " + ("ALL PASS" if not fails else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
