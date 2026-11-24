"""Derivation audit: closed-form reconstruction of the FULL canonical
KEY 2 of the nu-family net_wnu(w, d, nu), derived by hand from the
machinery definitions (tropics.py + run_fb1b.py semantics), audited
against the machinery at every point ever adjudicated.

Every formula below is a HAND DERIVATION from:
  - masked forms: z1|s = u1_part - nu*u2_part (per parent s), z3|s = u2_part;
  - small box [−2,2]^2;  W = |w|;
  - parent small-box presence: {u1 <= 0} resp {u1 >= 0} full-dim on the
    box iff d < 2W resp d > −2W (strict; at |d| = 2W the region is a
    box-edge line, not full-dim);
  - L_A cut: the wedge {0 <= u1 < nu*x2} has box interior points iff
    nu > 0 and −2W < d < 2W + 2*nu (strict at both ends; at d = 2W+2nu
    L_A exits through the box corner (−2,2) and the open wedge misses
    the box);
  - monomial survival (pruned_hull): a subset-sum monomial survives iff
    its >=-region against all other monomials is dim-2 within
    parent ∩ certified box;
  - glue counts: cells keyed by term; two cells glue iff equal keys AND
    their region intersection is dim >= 1.  The only equal-key pairs
    sharing a boundary in this family (verified by region algebra):
      P-side:  (0,1)-cell ~ (1,1)wedge-cell   [both term x2; share the
               u1-line segment {u1=0, x2>0}; needs both parents + cut]
               (1,0)-cell ~ (1,1){z1>=0}-cell [terms wx1+d and
               wx1+d+(1-nu)x2 coincide iff nu=1; share {x2=0, u1>=0}]
      Q-side:  (0,0)-cell ~ (0,1)-cell        [terms 0=0 iff nu>=0
               (at nu=0 z2| (0,1) is a zero form, still term 0); share
               {x2=0, u1<=0}]
               (0,1)-cell ~ (1,1)wedge-cell   [terms 0=0, iff nu>0]
               (1,0)-cell ~ (1,1){z2>=0}-cell [terms wx1+d and
               wx1+d-nu*x2 coincide iff nu=0; share {x2=0, u1>=0}]
      ref/f live-side analogous (see formulas).
    f_B (live cells keyed by term, z1-z2 cancel) = 2 identically.

Surviving-class derivations (per parent; bits over P-rows (z1,z3) or
Q-row (z2); classes = subsets with equal monomial):
  (0,0): all forms zero -> single merged class, survives.
  (1,0): z3 zero -> classes {00,01}->0, {10,11}->z1; z1 survives.
  (0,1): monomials 0, −nu*x2, x2, (1−nu)*x2:
     nu>0: x2 survives only  -> {{01}}
     nu=0: classes {00,10}, {01,11}; x2-class survives -> {{01,11}}
     nu<0: (1−nu)x2 dominates -> {{11}}
     Q: nu>0: 0 survives; nu=0: merged {01} survives; nu<0: {1}.
  (1,1): monomials 0, (w,−nu,d), x2, (w,1−nu,d):
     P: nu>0: {z3, z1+z3} survive -> {{01},{11}}
        nu<=0: only z1+z3 (z3's region {u1<=nu*x2} is dim<=1) -> {{11}}
     Q: monomials 0 and (w,−nu,d): nu>0: both survive; nu<=0: only z2.
"""
import importlib.util
import sys
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E013 = "/Users/yannikheizmann/github/research/experiments/exp-013-nu-family-phase-diagram"
sys.path.insert(0, E026)
spec = importlib.util.spec_from_file_location("fb1b", E026 + "/run_fb1b.py")
fb = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(fb)
except SystemExit:
    pass
e13 = fb.e13
canon = fb._canon_classes


# ------------------------------------------------ presence / cut ------
def presence(d, W, big=False):
    """(p0, p1): (0,·) resp (1,·) parents full-dim on the box."""
    if big:
        return True, True          # certified box contains the u1-line
    return (d < 2 * W), (d > -2 * W)


def cut(d, nu, W, big=False):
    """L_A wedge {0 <= u1 < nu*x2} meets the box interior."""
    if big:
        return nu > 0
    return nu > 0 and -2 * W < d < 2 * W + 2 * nu


# ------------------------------------------------ surv canons ---------
def surv_canons(w, d, nu):
    """(survP, survQ) canon per parent, as frozenset-class canons."""
    out = {}
    # (0,0): everything zero
    c00P = canon(frozenset({((0, 0), (0, 1), (1, 0), (1, 1))}))
    c00Q = canon(frozenset({((0,), (1,))}))
    out[(0, 0)] = (c00P, c00Q)
    # (1,0): z3 zero-form
    c10P = canon(frozenset({((1, 0), (1, 1))}))
    c10Q = canon(frozenset({((1,),)}))
    out[(1, 0)] = (c10P, c10Q)
    # (0,1)
    if nu > 0:
        c01P = canon(frozenset({((0, 1),)}))
        c01Q = canon(frozenset({((0,),)}))
    elif nu == 0:
        c01P = canon(frozenset({((0, 1), (1, 1))}))
        c01Q = canon(frozenset({((0,), (1,))}))
    else:
        c01P = canon(frozenset({((1, 1),)}))
        c01Q = canon(frozenset({((1,),)}))
    out[(0, 1)] = (c01P, c01Q)
    # (1,1)
    if nu > 0:
        c11P = canon(frozenset({((0, 1),), ((1, 1),)}))
        c11Q = canon(frozenset({((0,),), ((1,),)}))
    else:
        c11P = canon(frozenset({((1, 1),)}))
        c11Q = canon(frozenset({((1,),)}))
    out[(1, 1)] = (c11P, c11Q)
    return out


# ------------------------------------------------ glue counts ---------
def small_glob_cf(w, d, nu):
    W = abs(w)
    p0, p1 = presence(d, W)
    ct = cut(d, nu, W)
    nP = (2 if p0 else 0) + ((2 + ct) if p1 else 0)
    mP = (1 if (p0 and ct) else 0) + (1 if (nu == 1 and p1) else 0)
    P_B = nP - mP
    nQ = (2 if p0 else 0) + ((2 + ct) if p1 else 0)
    mQ = ((1 if nu >= 0 else 0) if p0 else 0) + (1 if (p0 and ct) else 0) \
        + (1 if (nu == 0 and p1) else 0)
    Q_B = nQ - mQ
    nref = (2 if p0 else 0) + ((2 + ct) if p1 else 0)
    mref = 1 if (nu > 0 and p0 and ct) else 0
    ref_B = nref - mref
    f_B = 2
    return (P_B, Q_B, ref_B, f_B)


def big_glob_cf(w, d, nu):
    ct = nu > 0
    P_B = 4 + ct - (1 if ct else 0) - (1 if nu == 1 else 0)   # = 4 - [nu==1]
    Q_B = 4 + ct - (1 if nu >= 0 else 0) - (1 if ct else 0) \
        - (1 if nu == 0 else 0)
    ref_B = 4 + ct - (1 if ct else 0)                          # = 4
    f_B = 2
    return (P_B, Q_B, ref_B, f_B)


# ------------------------------------------------ full key -----------
def predicted_key(w, d, nu):
    W = abs(w)
    p0, p1 = presence(d, W)
    ct = cut(d, nu, W)
    sur = surv_canons(w, d, nu)
    per = {}
    for s in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        if s in ((0, 0), (0, 1)):
            cells = (1, 1) if p0 else (-1, -1)
        elif s == (1, 0):
            cells = (1, 1) if p1 else (-1, -1)
        else:
            cells = (1 + ct, 1 + ct) if p1 else (-1, -1)
        per[s] = {"survP": sur[s][0], "survQ": sur[s][1], "cells": cells}
    return {"per": per,
            "small_glob": small_glob_cf(w, d, nu),
            "big_glob": big_glob_cf(w, d, nu)}


def canon_of(pred):
    per = tuple((s, v["survP"], v["survQ"], v["cells"])
                for s, v in sorted(pred["per"].items()))
    return (per, pred["small_glob"], pred["big_glob"])


# ------------------------------------------------ audit --------------
if __name__ == "__main__":
    import time
    t0 = time.time()
    pts = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
    assert len(pts) == 408
    WS2 = [F(3), F(1, 2), F(-1, 2), F(-3)]
    for w in WS2:
        W = abs(w)
        for nu in [F(1, 3), F(3), F(4)]:
            pts += [(w, d, nu) for d in
                    [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W),
                     F(0), 2 * nu + 2 * W + 3]]
        nu = F(-1, 3)
        pts += [(w, d, nu) for d in
                [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W),
                 F(0), 2 * W + 3]]
        nu = F(0)
        pts += [(w, d, nu) for d in [-2 * W, 2 * W, F(0), 3 * W, 4 * W + 1]]
        nu = F(1)
        pts += [(w, d, nu) for d in
                [-2 * W, 2 * W, 2 + 2 * W, -(2 + 2 * W), F(0), -3 * W, 4 * W + 2]]
    print(f"audit universe: 408 in-grid + {len(pts) - 408} fresh = {len(pts)}")
    bad = []
    for n, (w, d, nu) in enumerate(pts):
        k_mach = fb.canonical(fb.key_at(w, d, nu))
        k_pred = canon_of(predicted_key(w, d, nu))
        if k_mach != k_pred:
            bad.append(((str(w), str(d), str(nu)), k_mach, k_pred))
        if (n + 1) % 100 == 0:
            print(f"  ... {n + 1}/{len(pts)} ({time.time() - t0:.0f}s, {len(bad)} bad)",
                  flush=True)
    print(f"\nAUDIT: {len(pts) - len(bad)}/{len(pts)} exact, {len(bad)} mismatches")
    for b in bad[:12]:
        print("  MISMATCH at", b[0])
        for label, km, kp in zip(("per", "small", "big"), b[1], b[2]):
            if km != kp:
                print(f"    {label}: mach {km}")
                print(f"    {label}: pred {kp}")
    print(f"({time.time() - t0:.0f}s total)")
