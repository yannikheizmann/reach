#!/usr/bin/env python3
"""exp-025 Step-3 verification probe (exploratory; pre-questioned):
WHICH key component changes at the ±3 walls, and is the (1,0)/
(0,1) PARENT-DEATH mechanism the carrier?

HYPOTHESIS UNDER TEST (hand-derived this session, from the region
geometry): at δ₁ = −3 the (1,0)-parent region {u₁ ≥ 0} ∩ {u₂ ≤ 0}
dies (max of u₁ = x₁+x₂+δ₁ over {x₂ ≤ 2x₁} ∩ box is 3+δ₁, attained
at the u₂-line/box-edge point (1,2)); mirror at +3 for the (0,1)-
parent; ±4 remain the (1,1)/(0,0) box-corner deaths. If so, the
±3 walls are PARENT-DEATH walls (u₁'s region-CONSTRAINED extremal
degeneracies — the tilt-SPLIT strength walls), NOT m₁ crossings;
the probe README's F-T3-A attribution (m₁@(1,2)) would be a
value-coincidence misattribution to be corrected.

Checks (machine, exact):
  H1: at ν ∈ {0, 1/2, 3/2} (ν-independence claim):
      dims1[(1,0)] = 2 at δ₁ = −3+ε, None at δ₁ = −3−ε.
  H2: dims1[(1,1)] = 2 through δ₁ = −3±ε, dies only at −4±ε.
  H3: mirror: dims1[(0,1)] dies at +3±ε; dims1[(0,0)] at +4±ε.
  H4: at ν = 0, δ₁ = −3±ε: the FULL structural key change is
      accounted for by the dims1 change (the parent death) —
      i.e. the mystery ν=0 ±3 mechanism IS the parent death
      (no separate W2 mechanism needed).
  H5: the key change at −3 is a dims1 change for ALL probed ν
      (the same component changes — confirming the carrier).
"""

import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/yannikheizmann/github/research"
E22 = os.path.join(ROOT, "experiments", "exp-022-general-unit-walls")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("e22probe", os.path.join(E22, "probe.py"))
L, rp = P.L, P.rp
struct_key = P.struct_key

EPS = F(1, 100)


def net_T3(d1, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(2), F(-1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def full(d1, nu):
    st = L.structure(net_T3(d1, nu))
    return st, struct_key(st)


results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print("[%s] %s%s" % ("PASS" if ok else "FAIL", name,
                         (" — " + detail) if detail else ""), flush=True)


PARENTS = [(0, 0), (1, 0), (0, 1), (1, 1)]

for nu in (F(0), F(1, 2), F(3, 2)):
    print("\n==== nu = %s ====" % nu, flush=True)
    # H1/H2: the -3 and -4 deaths
    st_p, _ = full(F(-3) + EPS, nu)
    st_m, _ = full(F(-3) - EPS, nu)
    check("H1 nu=%s: (1,0) alive(2) at -3+eps, dead(None) at -3-eps"
          % nu,
          st_p["dims1"][(1, 0)] == 2 and st_m["dims1"][(1, 0)] is None,
          "dims1 +eps: %s / -eps: %s"
          % (st_p["dims1"][(1, 0)], st_m["dims1"][(1, 0)]))
    check("H2 nu=%s: (1,1) alive(2) at BOTH -3±eps" % nu,
          st_p["dims1"][(1, 1)] == 2 and st_m["dims1"][(1, 1)] == 2)
    st_p4, _ = full(F(-4) + EPS, nu)
    st_m4, _ = full(F(-4) - EPS, nu)
    check("H2 nu=%s: (1,1) dies only at -4 (2 at -4+eps, not 2 at "
          "-4-eps)" % nu,
          st_p4["dims1"][(1, 1)] == 2 and st_m4["dims1"][(1, 1)] != 2,
          "dims1 +eps: %s / -eps: %s"
          % (st_p4["dims1"][(1, 1)], st_m4["dims1"][(1, 1)]))
    # H3: the +3/+4 mirrors
    st_p3, _ = full(F(3) + EPS, nu)
    st_m3, _ = full(F(3) - EPS, nu)
    check("H3 nu=%s: (0,1) alive(2) at 3-eps, dead at 3+eps" % nu,
          st_m3["dims1"][(0, 1)] == 2 and st_p3["dims1"][(0, 1)] is None,
          "dims1 -eps: %s / +eps: %s"
          % (st_m3["dims1"][(0, 1)], st_p3["dims1"][(0, 1)]))
    st_p4b, _ = full(F(4) + EPS, nu)
    st_m4b, _ = full(F(4) - EPS, nu)
    check("H3 nu=%s: (0,0) dies only at +4" % nu,
          st_m4b["dims1"][(0, 0)] == 2 and st_p4b["dims1"][(0, 0)] != 2)

    # H4/H5: the key-change decomposition at -3
    ka = full(F(-3) - EPS, nu)[1]
    kb = full(F(-3) + EPS, nu)[1]
    sta = full(F(-3) - EPS, nu)[0]
    stb = full(F(-3) + EPS, nu)[0]
    same_dims_rest = all(sta["dims1"][s] == stb["dims1"][s]
                         for s in PARENTS if s != (1, 0))
    # paths restricted to surviving parents identical?
    pa = {k: v for k, v in sta["paths"].items() if k[0] != (1, 0)}
    pb = {k: v for k, v in stb["paths"].items() if k[0] != (1, 0)}
    # fd sets restricted similarly
    fda = {p for p in sta["fd"] if p[0] != (1, 0)}
    fdb = {p for p in stb["fd"] if p[0] != (1, 0)}
    check("H4/H5 nu=%s: key change at -3 == exactly the (1,0) "
          "parent death (other parents' dims, their paths, fd sets "
          "unchanged)" % nu,
          same_dims_rest and pa == pb and fda == fdb and ka != kb,
          "dims_rest=%s paths_equal=%s fd_equal=%s keys_differ=%s"
          % (same_dims_rest, pa == pb, fda == fdb, ka != kb))
    n_dead_side = sum(1 for k in sta["paths"] if k[0] == (1, 0))
    n_alive_side = sum(1 for k in stb["paths"] if k[0] == (1, 0))
    print("   (1,0)-parent paths: dead-side %d entries, alive-side "
          "%d entries" % (n_dead_side, n_alive_side), flush=True)

npass = sum(1 for _, ok in results if ok)
print("\nSUMMARY: %d/%d checks PASS" % (npass, len(results)),
      flush=True)
for name, ok in results:
    if not ok:
        print("  FAILED:", name, flush=True)
