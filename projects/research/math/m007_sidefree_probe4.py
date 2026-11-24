#!/usr/bin/env python3
"""M007 §6.7(G) probe 4 (2026-11-19): the ZERO-certificate
s-reduction machine-checked — a zero-entry family where the
witnessed dim PAIR flips sides across the wall.

Family Z: [2,2,1,1]; u0 = x1 PINNED; u1 = a*x1 - 3a (a the
only free parameter, in W0 row 2 and its bias).  At a = 0 the
u1-form is IDENTICALLY 0 — a non-structural zero-entry at every
mask hosting u1; the governing bit flip is s1: 1 <-> 0.

Parent masks: (P,(1,1)) and its flip (P,(1,0)) share the base
{x1 >= 0} ∩ box (u0-entry); the u1-entry is the flipped
halfspace.  Predictions:
  Z1 dims of (P,(1,1)) at a in {-1/4, 0, 1/4}: 2, 2, None
     (a>0: {a(x1-3) >= 0} = {x1 >= 3} misses the box);
  Z2 dims of (P,(1,0)) (the flip; carries -u1 >= 0) at the
     same a: None, 2, 2.  (FIRST write-up of this docstring
     said 2, 2, 2 — wrong: at a < 0 the constraint -u1 >= 0
     reads a(x1-3) <= 0, i.e. x1 >= 3 after dividing by the
     negative a — EMPTY against the box.  Corrected pre-use.)
  So the witnessed PAIR (dim R_M, dim R_M') is (2,2) at a=0,
  (2, None) at a=-1/4, (None, 2) at a=1/4: LIVE, sides flip.
  Z3 zero certs: at a = 0 expect 16 = 12 NON-STRUCTURAL
     u1-certs (4 parent + 8 path masks hosting the u1-entry,
     the live ones) + 4 STRUCTURAL z0-certs at parent masks
     s = (0,·) (masked z with NO active parents = b1 ≡ 0 for
     ALL a — inert by Prop 2; the FIRST version of this
     prediction wrongly said "no zero certs at a != 0",
     forgetting these structural empty-mask z-zeros).  At
     a = +-1/4: exactly the 4 structural z0-certs.  Every
     u1-cert involves u1; the z0-certs' form is identically 0
     in a (structural).
  Z4 margins, analytic (no grids): over base {x1 in [0,2]},
     the form f_a(x1) = a(x1-3) is MONOTONE in x1 (slope a),
     so max/min sit at the endpoints x1 = 0, 2:
       f_a(0) = -3a, f_a(2) = -a;
       m_plus  = max(f_a(0), f_a(2))  = -3a (a<0), -a (a>0)
       m_minus = max(-f_a) = -min f_a = a (a<0), 3a (a>0)
     Range identity: m_plus + m_minus = 2|a|.  (The FIRST
     version of this check evaluated max(-f_a) at the SAME
     witness as max(f_a) — wrong endpoint; fixed pre-use.)
     One-sided derivatives at 0: m_plus'+(0;+1) = -1 ≠ 0,
     m_plus'+(0;-1) = 3 ≠ 0: first-order visible both sides.
     Consistency with Z1/Z2: a=-1/4: (m_plus, m_minus) =
     (3/4, -1/4) -> dims (2, None); a=+1/4: (-1/4, 3/4) ->
     dims (None, 2).

Exact Fractions; CPU-only; no randomness. Output preserved in
m007_sidefree_probe4-output.txt.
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


def netZ(a):
    """Zero family: u0 = x1 pinned; u1 = a*x1 - 3a."""
    return rp.Net([2, 2, 1, 1], [
        ([[F(1), F(0)], [F(a), F(0)]], [F(0), F(-3 * a)]),
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


M_ON = ("P", (1, 1))
M_OFF = ("P", (1, 0))


def check(label, ok, fails):
    print(f"   {label}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(label)
    return fails


def dim_at(net, mask, d):
    lists = M.mask_lists(net)
    dim, _ = M.dim_pts(M.to_cons(lists[mask]), d)
    return dim


def part_Z():
    fails = []
    print("Family Z: the zero-certificate dim pair (machinery)")
    for a, want_on, want_off in (
            (F(-1, 4), 2, None), (F(0), 2, 2),
            (F(1, 4), None, 2)):
        net = netZ(a)
        d_on = dim_at(net, M_ON, 2)
        d_off = dim_at(net, M_OFF, 2)
        ok = d_on == want_on and d_off == want_off
        print(f"   Z1/Z2 a={a}: (P,(1,1)) dim {d_on} "
              f"(want {want_on}), (P,(1,0)) dim {d_off} "
              f"(want {want_off}) -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"Z1/Z2 a={a}")
        pair_live = not (want_on == want_off)
        print(f"      witnessed pair at a={a}: "
              f"({want_on}, {want_off})"
              + ("  [flips sides: LIVE]" if pair_live
                 else "  [equal: the degenerate on-point]"))
    # Z3: zero-certificate census, structural/non-structural
    # NB: the path-mask t-component is a 1-TUPLE (0,)/(1,),
    # not the int 0/1 — the first version of this literal
    # wrote (0)/(1) (ints) and the set comparison silently
    # failed shape-wise; same lesson as probe 2's fixed-width
    # cert tuples.  Fixed pre-use.
    Z0_MASKS = {("T", (0, 0), (0,)), ("T", (0, 0), (1,)),
                ("T", (0, 1), (0,)), ("T", (0, 1), (1,))}
    for a, want_u1, want_z0 in ((F(0), 12, 4),
                                 (F(-1, 4), 0, 4),
                                 (F(1, 4), 0, 4)):
        net = netZ(a)
        certs, key, attrs, degmiss, st = M.analyze(net)
        zeros = [c for c in certs if c[0] == "zero"]
        u1z = [c for c in zeros if c[2] == "u1"]
        z0z = [c for c in zeros if c[2] == "z0"]
        oth = [c for c in zeros if c[2] not in ("u1", "z0")]
        ok = (len(u1z) == want_u1 and len(z0z) == want_z0
              and not oth)
        print(f"   Z3 a={a}: {len(u1z)} u1 zero-certs "
              f"(want {want_u1}), {len(z0z)} z0 zero-certs "
              f"(want {want_z0}), {len(oth)} other -> "
              f"{'PASS' if ok else 'FAIL'}")
        if not ok:
            print(f"      zero certs: {zeros}")
            fails.append(f"Z3 a={a}")
        if u1z:
            masks = {c[1] for c in u1z}
            par = [m for m in masks if m[0] == "P"]
            ok_b = (len(masks) == 12 and len(par) == 4
                    and len(masks - set(par)) == 8)
            print(f"      u1-cert masks: {sorted(masks)}")
            fails = check(f"Z3b a={a}: u1-certs = 4 parent "
                          f"+ 8 path masks", ok_b, fails)
        # Z3c: the z0-certs sit exactly at the s=(0,·) path
        # masks (masked z = W1[0][1]*u1 + b1 = 0 pinned, for
        # ALL a: structural) — the same 4 masks at every a.
        ok_c = {c[1] for c in z0z} == Z0_MASKS
        fails = check(f"Z3c a={a}: z0-certs exactly at the "
                      f"s=(0,·) path masks", ok_c, fails)
    print("   Z4 margins (analytic, bound + witness):")
    for a in (F(-1, 4), F(0), F(1, 4)):
        # f_a(x1) = a(x1 - 3) over the base {x1 in [0, 2]}:
        # slope a in x1 => max/min at the endpoints x1 = 0, 2
        f0 = a * (F(0) - 3)
        f2 = a * (F(2) - 3)
        if a > 0:
            m_plus, x_plus = f2, F(2)
            m_minus, x_minus = -f0, F(0)
        elif a < 0:
            m_plus, x_plus = f0, F(0)
            m_minus, x_minus = -f2, F(2)
        else:
            m_plus = m_minus = F(0)
            x_plus = x_minus = F(0)
        # witness values recomputed independently
        ok = (a * (x_plus - 3) == m_plus
              and -(a * (x_minus - 3)) == m_minus)
        if a != 0:
            # range identity: m_plus + m_minus = 2|a|
            ok = ok and (m_plus + m_minus == 2 * abs(a))
            # sign consistency with the machinery dims (Z1/Z2)
            net = netZ(a)
            d_on = dim_at(net, M_ON, 2)
            d_off = dim_at(net, M_OFF, 2)
            ok = ok and ((m_plus > 0) == (d_on == 2)
                         and (m_plus < 0) == (d_on is None)
                         and (m_minus > 0) == (d_off == 2)
                         and (m_minus < 0) == (d_off is None))
        print(f"   Z4 a={a}: m_plus = {m_plus} (witness "
              f"x1={x_plus}), m_minus = {m_minus} (witness "
              f"x1={x_minus})"
              + (f", range 2|a| = {2 * abs(a)}"
                 if a != 0 else "")
              + f" -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"Z4 a={a}")
    print("   Z4 record: m_plus'+(0;+1) = -1, m_plus'+(0;-1) "
          "= 3 — nonzero both sides: first-order visible")
    return fails


def main():
    fails = part_Z()
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
