#!/usr/bin/env python3
"""λ61 MECHANISM INVESTIGATION at ν=1/4, δ₁=−7/2 (the refuted-candidate
wall), plus CORROBORATION: the first hand's own Step-3b L2-law functions
(exp025_step3b.py, copied VERBATIM with provenance) run at the OFF-GRID
ν values. Pre-registered expectations (PREREGISTRATION.md):
  - at ν=1/4, δ₁=−7/2: the key change is the (1,1)-parent's t₁=1-pocket
    BIRTH (paths of ((1,1), t) with t₁=1 flip None/0 -> 2; m₁ extremal
    crossing at the region vertex (2,2), m₁(2,2) = δ₁+4−2ν = 0 there).
  - the first hand's law code at ν ∈ {1/4, 1/3, 3/4} yields
    L2 = {−7/2, 3}, {−10/3, 3}, {−3, 9/2} respectively.
Machinery VERBATIM imports as in scan.py.
"""
import importlib.util
import itertools
import os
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


# ---- Part 1: mechanism dump around δ₁ = −7/2 at ν = 1/4 ---------------------

EPS = F(1, 100)
NU = F(1, 4)
D1 = F(-7, 2)

print("== mechanism dump: nu=1/4, d1 = −7/2 ± eps ==", flush=True)
sts = {}
for tag, d1 in (("below", D1 - EPS), ("at", D1), ("above", D1 + EPS)):
    st = L.structure(net_T3(d1, NU))
    sts[tag] = st
    p11 = {t: st["paths"].get(((1, 1), t)) for t in
           itertools.product((0, 1), repeat=3)}
    print("\n-- d1 = %s (%s) --" % (d1, tag), flush=True)
    print("   dims1: %s" % {s: st["dims1"][s] for s in st["dims1"]},
          flush=True)
    print("   p11 paths dims: %s" %
          {str(t): p11[t] for t in sorted(p11) if p11[t] is not None},
          flush=True)
    print("   p11 FD joints: %s" %
          sorted(str(p) for p in st["fd"] if p[0] == (1, 1)), flush=True)
    print("   full FD joint count: %d ; p10 paths dims: %s" % (
        len(st["fd"]),
        {str(t): st["paths"].get(((1, 0), t))
         for t in itertools.product((0, 1), repeat=3)
         if st["paths"].get(((1, 0), t)) is not None}), flush=True)

ka = struct_key(sts["below"])
k0 = struct_key(sts["at"])
kp = struct_key(sts["above"])
print("\nstruct_key equal across the locus? below==at: %s, at==above: %s"
      % (ka == k0, k0 == kp), flush=True)

# the m₁ extremal crossing witness: m₁(2,2) at the three points
for tag, d1 in (("below", D1 - EPS), ("at", D1), ("above", D1 + EPS)):
    m1_22 = (1 - 2 * NU) * 2 + (1 + NU) * 2 + d1
    print("m1(2,2) at d1=%s (%s): %s" % (d1, tag, m1_22), flush=True)

# no-wall witness at 3/2 = 6ν (R-1's phantom):
k_lo = struct_key(L.structure(net_T3(F(3, 2) - EPS, NU)))
k_mid = struct_key(L.structure(net_T3(F(3, 2), NU)))
k_hi = struct_key(L.structure(net_T3(F(3, 2) + EPS, NU)))
print("\nno-wall check at 3/2 (=6ν, nu=1/4): "
      "k(3/2−eps)==k(3/2): %s ; k(3/2)==k(3/2+eps): %s"
      % (k_lo == k_mid, k_mid == k_hi), flush=True)


# ---- Part 2: the FIRST HAND'S OWN Step-3b law code, VERBATIM ---------------
# (copied unchanged from exp025_step3b.py; provenance intact; only the
# driver loop at the end is new — run at the OFF-GRID nu values)

BOXC = [(F(1), F(0), F(2)), (F(-1), F(0), F(2)),
        (F(0), F(1), F(2)), (F(0), F(-1), F(2))]


def verts_of(cons):                                   # VERBATIM
    pts = set()
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cons, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x1 = (b1 * c2 - b2 * c1) / det
        x2 = (a2 * c1 - a1 * c2) / det
        if all(a * x1 + b * x2 + c >= 0 for a, b, c in cons):
            pts.add((x1, x2))
    return pts


def alive2(cons):                                     # VERBATIM
    vs = verts_of(cons)
    if len(vs) < 3:
        return False
    vs = list(vs)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            for k in range(j + 1, len(vs)):
                (x1, y1), (x2, y2), (x3, y3) = vs[i], vs[j], vs[k]
                if (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1) != 0:
                    return True
    return False


def region_cons(s, d1):                              # VERBATIM
    cons = list(BOXC)
    if s[0] == 1:
        cons.append((F(1), F(1), d1))
    else:
        cons.append((F(-1), F(-1), -d1))
    if s[1] == 1:
        cons.append((F(2), F(-1), F(0)))
    else:
        cons.append((F(-2), F(1), F(0)))
    return cons


def reader_form_at(s, which, nu, d1):                # VERBATIM
    w1, w2 = (F(1), -nu) if which == 1 else (F(0), F(1))
    a = b = c = F(0)
    if s[0] == 1:
        a += w1
        b += w1
        c += w1 * d1
    if s[1] == 1:
        a += 2 * w2
        b -= w2
    return (a, b, c)


def sign_pair(s, which, nu, d1):                     # VERBATIM
    cons = region_cons(s, d1)
    if not alive2(cons):
        return None
    vs = verts_of(cons)
    a, b, c = reader_form_at(s, which, nu, d1)
    vals = [a * x + b * y + c for (x, y) in vs]
    mx, mn = max(vals), min(vals)
    return (1 if mx > 0 else -1, 1 if mn < 0 else -1)


def extremal_value(s, which, nu, d1, use_max):       # VERBATIM
    cons = region_cons(s, d1)
    vs = verts_of(cons)
    a, b, c = reader_form_at(s, which, nu, d1)
    vals = [a * x + b * y + c for (x, y) in vs]
    return max(vals) if use_max else min(vals)


def l2_loci(nu, d1_lo, d1_hi, n, depth=24):          # VERBATIM
    grid = [d1_lo + (d1_hi - d1_lo) * F(i, n) for i in range(n + 1)]
    loci = set()
    attrib = []
    warns = []
    for s in itertools.product((0, 1), repeat=2):
        for which in (1, 3):
            prev_d = None
            prev_sig = None
            for d1 in grid:
                sig = sign_pair(s, which, nu, d1)
                if prev_sig is not None and sig is not None \
                        and sig != prev_sig:
                    lo, hi = prev_d, d1
                    s0 = prev_sig
                    for _ in range(depth):
                        mid = (lo + hi) / 2
                        m = sign_pair(s, which, nu, mid)
                        if m == s0:
                            lo = mid
                        else:
                            hi = mid
                    for comp, use_max in ((0, True), (1, False)):
                        if s0[comp] == sig[comp]:
                            continue
                        f1 = extremal_value(s, which, nu, hi, use_max)
                        m2 = (lo + hi) / 2
                        f2 = extremal_value(s, which, nu, m2, use_max)
                        if f1 == f2:
                            loci.add(hi)
                            attrib.append((s, which, hi))
                            warns.append(
                                "flat extremal at %s/%s, bracket %s-%s"
                                % (s, which, lo, hi))
                            continue
                        slope = (f2 - f1) / (m2 - hi)
                        root = hi - f1 / slope
                        if lo <= root <= hi:
                            loci.add(root)
                            attrib.append((s, which, root))
                        else:
                            loci.add(hi)
                            attrib.append((s, which, hi))
                            warns.append(
                                "root %s outside bracket %s-%s (%s/%s)"
                                % (root, lo, hi, s, which))
                prev_d, prev_sig = d1, sig
    return loci, attrib, warns


print("\n== FIRST HAND'S OWN Step-3b L2 law at OFF-GRID nu ==", flush=True)
SCAN_LO, SCAN_HI, SCAN_N = F(-6), F(7), 52   # their registered constants
for nu in (F(1, 4), F(1, 3), F(3, 4), F(1, 2), F(5, 4)):
    l2, attrib, warns = l2_loci(nu, SCAN_LO, SCAN_HI, SCAN_N)
    print("nu=%s: L2 = %s ; attributions (region, form, locus): %s ; "
          "warns: %s" % (nu, sorted(l2),
                         [(s, w, str(l)) for s, w, l in sorted(attrib)],
                          warns), flush=True)
