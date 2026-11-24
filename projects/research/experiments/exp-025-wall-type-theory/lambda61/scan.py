#!/usr/bin/env python3
"""λ61 SECOND-HAND SPOT-CHECK SCAN. Pre-registered in l61/PREREGISTRATION.md
BEFORE this run. Census-style wall scan of the T3 family at ν OUTSIDE the
first hand's grid {−3/2,−1,0,1/2,1,3/2,2}: ν ∈ {−1/4, 1/4, 1/3, 3/4, 5/4,
5/2, −5/2}.

Machinery VERBATIM: exp-022 probe.py via importlib (struct_key, L, rp;
probe.py itself loads exp-015 run_exp015.py → exp-007 → exp-004 → rp).
Scan helpers (walls_on_line, bracket_matches, fine) VERBATIM from
exp-025 probe.py (provenance: exp-022 run_exp022.py). Exact Fractions.
δ₁ grid [−6,7] step 1/4; bisection depth 20.
"""
import importlib.util
import os
import time
from fractions import Fraction as F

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


def net_T3(d1, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(2), F(-1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def key_at(d1, nu):
    return struct_key(L.structure(net_T3(d1, nu)))


# ---- VERBATIM from exp-025 probe.py (provenance: exp-022 run_exp022.py) ----

def walls_on_line(samples, key_at_nu, depth=20):
    keys = [key_at_nu(x) for x in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = key_at_nu(mid)
            if km == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    return brackets


def bracket_matches(br, p):
    lo, hi = br
    return lo <= p <= hi


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# ---- pre-registered predicted sets (see PREREGISTRATION.md) ----------------

L1 = {F(-4), F(-3), F(3), F(4)}
MINE = {
    F(-1, 4): set(L1),
    F(1, 4): L1 | {F(-7, 2)},
    F(1, 3): L1 | {F(-10, 3)},
    F(3, 4): L1 | {F(9, 2)},
    F(5, 4): set(L1),
    F(5, 2): set(L1),
    F(-5, 2): set(L1),
}
REG = {  # R-1-literal: L1 ∪ {6ν if ν>0 and −6≤6ν≤7} ∪ {−3,+3 if ν≥1/2}
    F(-1, 4): set(L1),
    F(1, 4): L1 | {F(3, 2)},
    F(1, 3): L1 | {F(2)},
    F(3, 4): L1 | {F(9, 2)},
    F(5, 4): set(L1),
    F(5, 2): set(L1),
    F(-5, 2): set(L1),
}
NUS = [F(-1, 4), F(1, 4), F(1, 3), F(3, 4), F(5, 4), F(5, 2), F(-5, 2)]
SAMPLES = fine(F(-6), F(7), 52)   # step 1/4
EPS = F(1, 100)

t0 = time.time()
print("λ61 scan: nu in %s ; d1 grid [-6,7] step 1/4 ; depth 20"
      % [str(n) for n in NUS], flush=True)

verdicts = []
for nu in NUS:
    print("\n== nu = %s ==" % nu, flush=True)
    brackets = walls_on_line(SAMPLES, lambda d, nu=nu: key_at(d, nu))
    for br in brackets:
        print("   measured wall bracket: (%s, %s)" % (br[0], br[1]),
              flush=True)
    mine, reg = MINE[nu], REG[nu]
    # every bracket must match a predicted locus; each locus >=1 bracket
    bad_m = [br for br in brackets
             if not any(bracket_matches(br, p) for p in mine)]
    bad_r = [br for br in brackets
             if not any(bracket_matches(br, p) for p in reg)]
    hit_m = {p for p in mine if any(bracket_matches(br, p) for br in brackets)}
    hit_r = {p for p in reg if any(bracket_matches(br, p) for br in brackets)}
    ok_m = (not bad_m) and hit_m == mine
    ok_r = (not bad_r) and hit_r == reg
    print("   measured loci (dedup): %s" % sorted(hit_m | hit_r), flush=True)
    print("   [MATCH-MINE=%s] mine=%s hit=%s" % (ok_m, sorted(mine),
                                                 sorted(hit_m)), flush=True)
    print("   [MATCH-R1  =%s] r1  =%s hit=%s" % (ok_r, sorted(reg),
                                                  sorted(hit_r)), flush=True)
    verdicts.append((nu, ok_m, ok_r))
    # on-wall key checks around every locus either prediction names
    for p in sorted(mine | reg):
        km = key_at(p - EPS, nu)
        k0 = key_at(p, nu)
        kp = key_at(p + EPS, nu)
        wall = (km != k0) or (k0 != kp)
        print("   key check @%s: change-at/across locus: %s "
              "(k(-eps)!=k(0): %s, k(0)!=k(+eps): %s)"
              % (p, wall, km != k0, k0 != kp), flush=True)

print("\n== scan verdict ==", flush=True)
for nu, ok_m, ok_r in verdicts:
    tag = ("MINE" if ok_m and not ok_r else
           "R1" if ok_r and not ok_m else
           "BOTH" if ok_m and ok_r else "NEITHER")
    print("   nu=%s: matches %s" % (nu, tag), flush=True)
print("wall-clock %.1f s" % (time.time() - t0), flush=True)
