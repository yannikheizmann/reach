#!/usr/bin/env python3
"""M007 §6.7 probe 15 (2026-11-22): the MULTI-PARAMETER (β) —
machine specimens for (λ12) (the last d = 2 item).

CONTEXT (pre-registered predictions; the hand architecture is
the cycles-log sketch, session-24 continuation 4). (λ11c) closed
the ONE-PARAMETER d = 2 (λ5). The multi-parameter question: a
(β) silent in EVERY direction (s = o(|θ−θ₀|)) with s ≥ 0 near
and s > 0 arbitrarily near — does it fire at depth ≤ 2?

THE ARCHITECTURE UNDER TEST (three pieces):
(A) NO-THIRD-ORDER (LP bases): θ-affine data ⟹ every
    directional germ is (degree ≤ 2 poly)/(poly nonzero at 0)
    per basis piece ⟹ leading order 1, 2, or ≡ 0.
(B) UNIFORM JET IDENTITIES: silence in every direction forces
    the rigid/collapse jet identities identically; the
    directional t²-coefficient c(d) is 2-HOMOGENEOUS and
    piecewise-quadratic (NOT necessarily a single quadratic
    form — the Z″ specimen below EXHIBITS the piecewise case:
    a correction to the sketch's "Q is a quadratic form"),
    with c(d) ≥ 0 (s ≥ 0 along lines).
(C) VANISHING + UNIFORM RADIAL BOUND: if c ≡ 0 every line is
    ≡ 0 (by (A)) on an initial segment; semialgebraicity +
    compactness give a uniform radial bound ⟹ s ≡ 0 near ⟹
    contradicts positivity. So c ≢ 0: a direction d₀ with
    c(d₀) > 0 exists: its slice is a 1-parameter (β):
    (λ11c) fires it.

FAMILY Z″ (2-PARAMETER corner (β) — the genuine specimen:
s depends on both parameters, not any one combination):
  region {x₂ ≥ t₁, x₁ ≥ t₂} ∩ box (MOVING M′ walls, each with
  its own parameter); A = (1−t₁)x₂ − t₁, B = (1−t₂)x₁ − t₂,
  σ_a = σ_b = −1 (wedge sides −A = t₁ − (1−t₁)x₂, −B =
  t₂ − (1−t₂)x₁). On the region: −A ≤ t₁² (attained on the
  F-wall), −B ≤ t₂² ⟹
  Z-1  s(t₁,t₂) = min(t₁², t₂²) EXACTLY (|tᵢ| ≤ 1/2):
       silent (O(|θ|²)), ≥ 0, positive iff BOTH nonzero:
       the (β) root signature; the directional coefficient
       c(d) = min(d₁², d₂²) is PIECEWISE-quadratic (the
       sketch's "single quadratic form" is corrected hereby).
  Z-2  the AXES are KERNEL directions: s ≡ 0 along t₁ = 0
       and along t₂ = 0 (quiet lines) — the all-lines-quiet
       cusp pathology CANNOT occur (positivity lives off the
       axes and every off-axis line is positive).
  Z-3  root dims: 0 at (0,0); 1 on the axes (exactly one
       zero — the sliver [t₂, t₂/(1−t₂)] × [t₁, t₁/(1−t₁)]
       degenerates to a segment); 2 when both ≠ 0: the
       multi-parameter STRATUM structure (2 → 1 → 0).
  Z-4  det = −(1−t₁)(1−t₂) ≠ 0; M′ dims (2, ..., 2) — clean.
  Z-5  pair apex = (t₂/(1−t₂), t₁/(1−t₁)) (the sliver's far
       corner); branch_A slice {A = 0}: x₂ = t₁/(1−t₁),
       x0 = (t₂, t₁/(1−t₁)), Z = [(1,0)]; branch_B mirror.
  Z-6  branch_A dims: 1 iff t₂ ≠ 0, else 0 (governed by the
       x₁-side parameter); branch_B: 1 iff t₁ ≠ 0.
  Z-7  branch_A margin: the x₁-tent t₂²/(2−t₂) crossed with
       the CONSTANT F-slack t₁²/(1−t₁):
       t₁ = 0: t₂²/(2−t₂) (F vacuous: ≡ 0 on the slice,
       dropped); else min(t₂²/(2−t₂), t₁²/(1−t₁)).
       (Mirror for branch_B.) All margins SILENT (t²-laws).
  Z-8  apex child (k = 0 at the pair apex, entries F, G,
       box): F-val = t₁²/(1−t₁), G-val = t₂²/(1−t₂), box
       slacks ≥ 1: margin = min of the kept ones;
       (0,0): BOTH vacuous (values 0, dropped): box-only
       margin 2 — THE DOUBLE-VACUITY JUMP (Z′'s R9 twin):
       the walk FIRES at depth 2 along every c(d) > 0
       direction.
  Z-9  census: at (0,0) the child's F, G dropped; at
       (1/4, 1/4) both kept (values 1/12).

FAMILY T₂ (2-parameter tangency (β); T reparametrized by
  s := t₁ − t₂ — honest: algebraically a reparametrization;
  its role is to exhibit the RANK-1 QUADRATIC-FORM coefficient
  c(d) = (d₁−d₂)² and the QUIET DIAGONAL kernel):
  e_A = (1+s)(x₁−x₂) − 2 − 4s; e_B = −(x₁+x₂) − 2 + 2s;
  M′ = box.
  T2-1 s-val = 2s²/(2+s) EXACTLY (T's law with t → s):
       silent-positive both signs of s; ≡ 0 on the diagonal.
  T2-2 dims: 2 if s ≠ 0, 0 on the diagonal (R_M = the apex).
  T2-3 apex = (s(2+s)/(1+s), −2 + s²/(1+s)); det = −2(1+s).
  T2-4 child margin: s²/(1+s) if s ≠ 0, else 2 (the facet-
       slack vacuity jump, T's T-7 twin) — fires at depth 2.

FAMILY T₃ (INDEFINITE control — the (β) positivity
  constraint c(d) ≥ 0 is load-bearing):
  e_A = (1+t₁)(x₁−x₂) − 2 − 4t₁ + 2t₂; e_B = −(x₁+x₂) − 2
  + 2t₁ − 2t₂. The apex lift u = t₁(t₁−t₂)/(1+t₁):
  c(d) = d₁(d₁−d₂) INDEFINITE.
  T3-1 s = 2t₁(t₁−t₂)/(2+t₁) EXACTLY (both signs of the
       product; the u = 0 optimum, the interior crossing
       x₁* = 4(t₁−t₂)/(2+t₁)).
  T3-2 dims: 2 on the cone {t₁(t₁−t₂) > 0}; 0 on its
       boundary; None on {t₁(t₁−t₂) < 0} (the wedge dips
       below the facet: R_M = ∅).
  T3-3 s < 0 arbitrarily near θ₀ (e.g. along (1, 2)):
       NOT a (β) — the c ≥ 0 constraint excludes it.

Output preserved in m007_sidefree_probe15-output.txt.
"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))
P7 = P8.P7

check = P8.check
lp_max = P8.lp_max
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX2 = P8.BOX2

G5 = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
GRID = [(a, b) for a in G5 for b in G5]          # 25 points
SUB9 = [(a, b) for a in (F(-1, 2), F(0), F(1, 2))
        for b in (F(-1, 2), F(0), F(1, 2))]      # 9 corners


def box_rows():
    return [((F(1), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0)), F(-2)),
            ((F(0), F(-1), F(0)), F(-2))]


def root_s_box(eA, eB):
    """s over the box only (T2/T3): max min(eA, eB)."""
    cons = [((eA[0], eA[1], F(-1)), -eA[2]),
            ((eB[0], eB[1], F(-1)), -eB[2])] + box_rows()
    return lp_max((F(0), F(0), F(1)), cons)


# ---- family Z″ ------------------------------------------------------------

def eA_Z(t1, t2):
    return (F(0), F(1) - t1, -t1)


def eB_Z(t1, t2):
    return (F(1) - t2, F(0), -t2)


def FW_Z(t1, t2):
    return (F(0), F(1), -t1)


def GW_Z(t1, t2):
    return (F(1), F(0), -t2)


def apex_Z(t1, t2):
    return (t2 / (F(1) - t2), t1 / (F(1) - t1))


def root_s_Z(t1, t2):
    """s over {x2 >= t1, x1 >= t2} ∩ box of min(−A, −B)."""
    cons = [((F(0), t1 - F(1), F(-1)), -t1),   # −A ≥ v
            ((t2 - F(1), F(0), F(-1)), -t2),   # −B ≥ v
            ((F(0), F(1), F(0)), t1),          # x2 ≥ t1
            ((F(1), F(0), F(0)), t2)] + box_rows()
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries_Z(t1, t2):
    return ([("A", eA_Z(t1, t2), F(-1)), ("B", eB_Z(t1, t2), F(-1)),
             ("F", FW_Z(t1, t2), F(1)), ("G", GW_Z(t1, t2), F(1))]
            + BOX2)


def branchA_margin_Z(t1, t2):
    x0 = (t2, t1 / (F(1) - t1))
    Z = ((F(1), F(0)),)
    ent = ([("P", eB_Z(t1, t2), F(-1)), ("F", FW_Z(t1, t2), F(1)),
            ("G", GW_Z(t1, t2), F(1))] + BOX2)
    return node_margin_box(ent, x0, Z), x0, Z


def branchB_margin_Z(t1, t2):
    x0 = (t2 / (F(1) - t2), t1)
    Z = ((F(0), F(1)),)
    ent = ([("P", eA_Z(t1, t2), F(-1)), ("F", FW_Z(t1, t2), F(1)),
            ("G", GW_Z(t1, t2), F(1))] + BOX2)
    return node_margin_box(ent, x0, Z), x0, Z


def child_margin_Z(t1, t2):
    ent = ([("F", FW_Z(t1, t2), F(1)), ("G", GW_Z(t1, t2), F(1))]
           + BOX2)
    return node_margin_box(ent, apex_Z(t1, t2), [])


def pred_marginA(t1, t2):
    tent = t2 * t2 / (F(2) - t2)
    if t1 == 0:
        return tent
    fsl = t1 * t1 / (F(1) - t1)
    return min(tent, fsl)


def pred_marginB(t1, t2):
    tent = t1 * t1 / (F(2) - t1)
    if t2 == 0:
        return tent
    gsl = t2 * t2 / (F(1) - t2)
    return min(tent, gsl)


def pred_child(t1, t2):
    f = t1 * t1 / (F(1) - t1)
    g = t2 * t2 / (F(1) - t2)
    if t1 == 0 and t2 == 0:
        return F(2)
    if t1 == 0:
        return g
    if t2 == 0:
        return f
    return min(f, g)


def part_Zpp(fails):
    print("Family Z\" (2-parameter corner (β): s = min(t1², t2²))")
    for (t1, t2) in GRID:
        s = root_s_Z(t1, t2)
        want_s = min(t1 * t1, t2 * t2)
        fails = check(f"Z1 ({t1},{t2}): s = {s} (want {want_s})",
                     s == want_s, fails)
        # root dims: 0 at origin; 1 on axes; 2 off
        if t1 == 0 and t2 == 0:
            want_d = 0
        elif t1 == 0 or t2 == 0:
            want_d = 1
        else:
            want_d = 2
        d = dim_of(root_entries_Z(t1, t2), 2)
        fails = check(f"Z3 ({t1},{t2}): root dim {d} (want {want_d})",
                     d == want_d, fails)
        # margins
        mA, _, _ = branchA_margin_Z(t1, t2)
        wA = pred_marginA(t1, t2)
        fails = check(f"Z7 ({t1},{t2}): bA margin {mA} (want {wA})",
                     mA == wA, fails)
        mB, _, _ = branchB_margin_Z(t1, t2)
        wB = pred_marginB(t1, t2)
        fails = check(f"Z7 ({t1},{t2}): bB margin {mB} (want {wB})",
                     mB == wB, fails)
        mC = child_margin_Z(t1, t2)
        wC = pred_child(t1, t2)
        fails = check(f"Z8 ({t1},{t2}): child margin {mC} (want {wC})",
                     mC == wC, fails)
    for (t1, t2) in SUB9:
        eA, eB = eA_Z(t1, t2), eB_Z(t1, t2)
        det = eA[0] * eB[1] - eA[1] * eB[0]
        fails = check(f"Z4 ({t1},{t2}): det {det} ≠ 0", det != 0,
                     fails)
        mp = dim_of([("F", FW_Z(t1, t2), F(1)),
                     ("G", GW_Z(t1, t2), F(1))] + BOX2, 2)
        fails = check(f"Z4 ({t1},{t2}): M′ dim {mp} (want 2)",
                     mp == 2, fails)
        _, x0A, ZA = branchA_margin_Z(t1, t2)
        fails = check(f"Z5 ({t1},{t2}): branch_A frame",
                     frame_ok([eA], x0A, ZA), fails)
        _, x0B, ZB = branchB_margin_Z(t1, t2)
        fails = check(f"Z5 ({t1},{t2}): branch_B frame",
                     frame_ok([eB], x0B, ZB), fails)
        want_dA = 1 if t2 != 0 else 0
        dA = dim_of([("g", eA, F(1)), ("g", eA, F(-1)),
                     ("P", eB, F(-1)), ("F", FW_Z(t1, t2), F(1)),
                     ("G", GW_Z(t1, t2), F(1))] + BOX2, 2)
        fails = check(f"Z6 ({t1},{t2}): bA dim {dA} (want {want_dA})",
                     dA == want_dA, fails)
        want_dB = 1 if t1 != 0 else 0
        dB = dim_of([("g", eB, F(1)), ("g", eB, F(-1)),
                     ("P", eA, F(-1)), ("F", FW_Z(t1, t2), F(1)),
                     ("G", GW_Z(t1, t2), F(1))] + BOX2, 2)
        fails = check(f"Z6 ({t1},{t2}): bB dim {dB} (want {want_dB})",
                     dB == want_dB, fails)
    # Z9 census: child F, G vacuous at (0,0); kept at (1/4, 1/4)
    p0 = apex_Z(F(0), F(0))
    fails = check("Z9 (0,0): child F val 0 at apex",
                 FW_Z(F(0), F(0))[0] * p0[0] + FW_Z(F(0), F(0))[1]
                 * p0[1] + FW_Z(F(0), F(0))[2] == 0, fails)
    fails = check("Z9 (0,0): child G val 0 at apex",
                 GW_Z(F(0), F(0))[0] * p0[0] + GW_Z(F(0), F(0))[1]
                 * p0[1] + GW_Z(F(0), F(0))[2] == 0, fails)
    p1 = apex_Z(F(1, 4), F(1, 4))
    fv = (FW_Z(F(1, 4), F(1, 4))[0] * p1[0]
          + FW_Z(F(1, 4), F(1, 4))[1] * p1[1]
          + FW_Z(F(1, 4), F(1, 4))[2])
    fails = check("Z9 (1/4,1/4): child F val 1/12 (kept)",
                 fv == F(1, 12), fails)
    return fails


# ---- family T₂ ------------------------------------------------------------

def eA_T2(t1, t2):
    s = t1 - t2
    return (F(1) + s, -(F(1) + s), -F(2) - F(4) * s)


def eB_T2(t1, t2):
    s = t1 - t2
    return (F(-1), F(-1), -F(2) + F(2) * s)


def apex_T2(t1, t2):
    s = t1 - t2
    return (s * (F(2) + s) / (F(1) + s),
            -F(2) + s * s / (F(1) + s))


T2_PTS = [(F(1, 2), F(0)), (F(1, 4), F(-1, 4)), (F(0), F(-1, 2)),
          (F(1, 4), F(0)), (F(1, 2), F(1, 4)), (F(0), F(-1, 4)),
          (F(0), F(0)), (F(1, 4), F(1, 4)), (F(-1, 2), F(-1, 2)),
          (F(1, 2), F(1, 2)), (F(0), F(1, 4)), (F(1, 4), F(1, 2)),
          (F(-1, 4), F(0)), (F(0), F(1, 2)), (F(-1, 4), F(1, 4)),
          (F(-1, 2), F(0))]


def part_T2(fails):
    print("Family T2 (2-param tangency (β): T with s = t1 − t2)")
    for (t1, t2) in T2_PTS:
        s = t1 - t2
        eA, eB = eA_T2(t1, t2), eB_T2(t1, t2)
        val = root_s_box(eA, eB)
        want = F(2) * s * s / (F(2) + s)
        fails = check(f"T2-1 ({t1},{t2}): s = {val} (want {want})",
                     val == want, fails)
        want_d = 2 if s != 0 else 0
        d = dim_of([("A", eA, F(1)), ("B", eB, F(1))] + BOX2, 2)
        fails = check(f"T2-2 ({t1},{t2}): dim {d} (want {want_d})",
                     d == want_d, fails)
        det = eA[0] * eB[1] - eA[1] * eB[0]
        fails = check(f"T2-3 ({t1},{t2}): det {det} ≠ 0",
                     det != 0, fails)
        m = node_margin_box(BOX2, apex_T2(t1, t2), [])
        if s == 0:
            want_m = F(2)
        else:
            want_m = s * s / (F(1) + s)
        fails = check(f"T2-4 ({t1},{t2}): child {m} (want {want_m})",
                     m == want_m, fails)
    return fails


# ---- family T₃ (indefinite control) ---------------------------------------

def eA_T3(t1, t2):
    return (F(1) + t1, -(F(1) + t1),
            -F(2) - F(4) * t1 + F(2) * t2)


def eB_T3(t1, t2):
    return (F(-1), F(-1), -F(2) + F(2) * t1 - F(2) * t2)


def apex_T3(t1, t2):
    return ((t1 - t2) * (F(2) + t1) / (F(1) + t1),
            -F(2) + t1 * (t1 - t2) / (F(1) + t1))


T3_PTS = [(F(1, 4), F(-1, 4)), (F(1, 2), F(0)), (F(1, 4), F(0)),
          (F(0), F(-1, 2)), (F(-1, 2), F(-1, 4)), (F(-1, 4), F(-1, 2)),
          (F(1, 4), F(1, 2)), (F(-1, 4), F(-1, 4)), (F(0), F(1, 4)),
          (F(1, 4), F(1, 4)), (F(0), F(0))]


def part_T3(fails):
    print("Family T3 (indefinite control: NOT a (β))")
    for (t1, t2) in T3_PTS:
        eA, eB = eA_T3(t1, t2), eB_T3(t1, t2)
        val = root_s_box(eA, eB)
        want = F(2) * t1 * (t1 - t2) / (F(2) + t1)
        fails = check(f"T3-1 ({t1},{t2}): s = {val} (want {want})",
                     val == want, fails)
        prod = t1 * (t1 - t2)
        if prod > 0:
            want_d = 2
        elif prod == 0:
            want_d = 0
        else:
            want_d = None
        d = dim_of([("A", eA, F(1)), ("B", eB, F(1))] + BOX2, 2)
        fails = check(f"T3-2 ({t1},{t2}): dim {d} (want {want_d})",
                     d == want_d, fails)
        det = eA[0] * eB[1] - eA[1] * eB[0]
        fails = check(f"T3 det ({t1},{t2}): {det} ≠ 0", det != 0,
                     fails)
    return fails


def main():
    print("M007 §6.7 probe 15: the MULTI-PARAMETER (β) — families")
    print("Z\", T2, T3 (pre-registered predictions in the docstring)")
    fails = []
    fails = part_Zpp(fails)
    fails = part_T2(fails)
    fails = part_T3(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
