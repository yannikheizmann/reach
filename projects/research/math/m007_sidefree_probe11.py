#!/usr/bin/env python3
"""M007 §6.7 probe 11 (2026-11-22): the I4-EXTENSION AUDIT to the
quadratic-constant descent class — machine specimens for (λ7).

CONTEXT (the audit being probed; registered only after this run).
Lemma I4 (§6.7(ι); k = 1 firing, matrix case, d = 2) is the
engine of every depth-2 firing in probes 8–10. (λ6)(iii)
flagged the OPEN audit: does I4 survive the QUADRATIC-CONSTANT
class — the node data produced by slicing matrix data at depth
≥ 1 (restricted gradients affine in t; restricted constants
quadratic in t)? The audit's findings, hand-derived BEFORE
this probe and machine-checked here:

  (i) THE PEAK IDENTITY (repairs I4's step-(3) phrasing "the
      peak is a fixed smooth function of the gap"): for a k = 1
      node with two active bracketing entries e_j(w,t) =
      a_j(t)·w + b_j(t) (a₁ > 0 > a₂ near t = 0, both zero at
      w*₀), the tent-peak margin t_N and the pinch GAP g =
      w₂ − w₁ (w_j = −b_j/a_j the zeros) satisfy EXACTLY
          t_N = κ(t)·g,   κ = −a₁a₂/(a₁−a₂) > 0,  κ ≍ 1 near 0,
      an IDENTITY in t (crossing algebra: b_j = −a_jw_j in
      (a₁b₂−a₂b₁)/(a₁−a₂)) — valid whether or not the crossing
      lies inside the region (empty case included). Silence of
      the margin is therefore EQUIVALENT to silence of the
      gap: the registered rigidity ("the two pinch zeros move
      with equal velocity") is identity-based, all cases.
  (ii) ORDER-FREE CHILD FIRING (sharpens I4's step (4)): the
      child (stack a pinch entry; k = 0 evaluation margin)
      fires at the gap's LOWEST NONVANISHING ORDER m ≥ 1:
      the partner's value at the moving child point z₁ = w₁
      is −a₂·g ≢ 0 (g ≡ 0 near would collapse the region to a
      point with t_N ≡ 0, dim locally constant — excluded by
      hypothesis), and m₁(0) = box-only c > 0 (value-based
      vacuity) while m₁(t) ≤ |−a₂·g| → 0: |Δm₁|/|t| → ∞ for
      EVERY m ≥ 1. The k = 0 evaluation convention makes the
      child margin well-defined even when the PARENT region
      empties near θ₀.
  (iii) CONSEQUENCE: I4 extends verbatim-in-conclusion to the
      quadratic-constant descent class (and to any data class
      with nonsingular Cramer parametrizations): steps (1)
      (Lipschitz slices — rational, nonsingular denominators)
      and (2) (geometric taxonomy) survive; rigidity is (i);
      the firing is (ii).

FAMILIES (k = 1 nodes on the slice line w ∈ [−2, 2]; entries
e_j(w,t) = a_j(t)·w + b_j(t); TS = (−1/2, −1/4, 0, 1/4, 1/2)).

Family Q (MATRIX class, MOVING restricted gradients, the
      empty-side specimen: region empty BOTH sides near t = 0,
      t_N silent-NEGATIVE — the regime absent from I4's
      narrative examples, where the identity (i) still holds
      and the child fires by SIGN-FLIP at m = 2):
      e₁ = (1+t)·w + t,  e₂ = −w − t.
  Q0  zeros w₁ = −t/(1+t), w₂ = −t.
  Q1  t_N = −t²/(2+t): (−1/6, −1/28, 0, −1/36, −1/10)
      at t = (−1/2, −1/4, 0, 1/4, 1/2) — SILENT both sides.
  Q1b silence ratios t_N/t = −t/(2+t) = (1/3, 1/7, −1/9,
      −1/5) at t = (−1/2, −1/4, 1/4, 1/2) → 0.
  Q2  dims of R_N = [w₁, w₂] ∩ box = (None, 0, None): the
      region is EMPTY both sides (w₁ > w₂ for t ≠ 0).
  Q3  THE PEAK IDENTITY: t_N = κ·g with κ = (1+t)/(2+t),
      g = −t²/(1+t) — checked EXACTLY at all five t.
  Q4  child point z₁ = w₁ = (1, 1/3, 0, −1/5, −1/3) at
      t = (−1/2, −1/4, 0, 1/4, 1/2).
  Q5  child margins m₁ = min(e₂(z₁), box) = −t²/(1+t):
      (−1/2, −1/12, 2, −1/20, −1/6) — m₁(0) = 2 (both
      entries exactly vacuous at z₁(0) = 0, dropped:
      box-only), SIGN-FLIP from 2 to −t²-law.
  Q5b firing slopes (2 − m₁)/|t| = (5, 25/3, 41/5, 13/3) at
      t = (−1/2, −1/4, 1/4, 1/2) → ∞.
  Q6  vacuity census: at t = 0 both e₁, e₂ vacuous at z₁
      (dropped); at t = 1/4 both kept.

Family Q2 (QUADRATIC-CONSTANT class — the descent specimen:
      quadratic constants t² with affine gradients; region
      NONEMPTY both sides, silent-POSITIVE margin, the child
      fires by the VACUITY-JUMP at m = 2):
      e₁ = (1+t)·w + t²,  e₂ = −(1−t)·w + t².
  R0  zeros w₁ = −t²/(1+t), w₂ = t²/(1−t).
  R1  t_N = t²: (1/4, 1/16, 0, 1/16, 1/4) — SILENT-POSITIVE
      both sides (the (β)-type k = 1 signature, quadratic
      class).
  R1b silence ratios t_N/t = t → 0.
  R2  dims (1, 0, 1): a SILENT dim-FLIP both sides (the
      I4-trigger with quadratic data).
  R3  THE PEAK IDENTITY: κ = (1−t²)/2, g = 2t²/(1−t²),
      t_N = κ·g — checked EXACTLY at all five t.
  R4  child point z₁ = w₁ = (−1/2, −1/12, 0, −1/20, −1/6).
  R5  child margins m₁ = 2t²/(1+t): (1, 1/6, 2, 1/10, 1/3)
      — m₁(0) = 2, the VACUITY-JUMP 2 → 2t²/(1+t).
  R5b firing slopes (2 − m₁)/|t| = (2, 22/3, 38/5, 10/3) → ∞.
  R6  vacuity census: at t = 0 both dropped; at t = 1/4 both
      kept.

Output preserved in m007_sidefree_probe11-output.txt.

Correction records (pre-use, dated 2026-11-22):
  (p11-1) ROOT-LP ROW ENCODING (caught by the machine on run
      1; the run is preserved below): the node-margin LP rows
      were first written ((a, −1), b), which encodes
      v ≤ a·w − b — the b-sign flipped (the probe-8
      correction class). The machine FAILed exactly the t_N
      and PEAK-IDENTITY checks with values the exact negatives
      of the predictions (e.g. Q at t = −1/2: +1/6 vs
      −1/6), while every non-LP check (zeros, dims, child
      points, child margins, slopes, censuses) PASSED —
      isolating the defect to the LP encoding. Corrected to
      the registered probe-7/8 convention ((a, −1), −b)
      (v ≤ a·w + b) and re-run: ALL PASS. The pre-registered
      predictions were correct and stand unchanged.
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
TS = P8.TS   # (−1/2, −1/4, 0, 1/4, 1/2)

BOX = ((F(1), F(0)), F(-2)), ((F(-1), F(0)), F(-2))   # w ∈ [−2, 2]


def entries_Q(t):
    """Family Q: e₁ = (1+t)w + t; e₂ = −w − t. Matrix class,
    moving restricted gradients, empty-side specimen."""
    return (F(1) + t, t), (F(-1), -t)


def entries_Q2(t):
    """Family Q2: e₁ = (1+t)w + t²; e₂ = −(1−t)w + t².
    Quadratic-constant descent specimen."""
    return (F(1) + t, t * t), (F(-1) + t, t * t)


def zeros(a1, b1, a2, b2):
    """w_j = −b_j/a_j."""
    return -b1 / a1, -b2 / a2


def node_margin(a1, b1, a2, b2):
    """t_N = max over w ∈ [−2, 2] of min(e₁, e₂) — the
    registered box-constrained F2 margin at k = 1 (LP in
    (w, v); rows: e_j ≥ v)."""
    cons = [((a1, F(-1)), -b1), ((a2, F(-1)), -b2),
            ((F(1), F(0)), F(-2)), ((F(-1), F(0)), F(-2))]
    return lp_max((F(0), F(1)), cons)


def region_dim(a1, b1, a2, b2):
    """dim of R_N = {e₁ ≥ 0} ∩ {e₂ ≥ 0} ∩ [−2, 2] (1-d: exact
    interval intersection). None if empty, 0 if a point, 1 if
    a proper interval."""
    w1, w2 = zeros(a1, b1, a2, b2)
    # e_j ≥ 0 ⟺ (a_j > 0: w ≥ w_j) else (w ≤ w_j); box [−2, 2].
    ivs = []
    for (a, wj) in ((a1, w1), (a2, w2)):
        ivs.append((wj, None) if a > 0 else (None, wj))
    lo = F(-2)
    hi = F(2)
    for (l, h) in ivs:
        if l is not None and l > lo:
            lo = l
        if h is not None and h < hi:
            hi = h
    if lo > hi:
        return None
    if lo == hi:
        return 0
    return 1


def child_margin(a1, b1, a2, b2, t):
    """k = 0 child (stack e₁): point z₁ = w₁; margin = min of
    KEPT entry values at z₁ (value-based vacuity: value-0
    entries dropped) + box slacks; evaluation convention."""
    w1, w2 = zeros(a1, b1, a2, b2)
    z = w1
    vals = []
    for (a, b) in ((a1, b1), (a2, b2)):
        v = a * z + b
        if v != 0:
            vals.append(v)
    vals.append(z - F(-2))   # w − (−2)
    vals.append(F(2) - z)    # 2 − w
    return min(vals)


def part_Q(fails):
    print("Family Q (matrix class, moving gradients, empty side:")
    print("  silent-negative t_N; sign-flip child firing at m=2)")
    tn_tab = {F(-1, 2): F(-1, 6), F(-1, 4): F(-1, 28), F(0): F(0),
              F(1, 4): F(-1, 36), F(1, 2): F(-1, 10)}
    dim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
               F(1, 4): None, F(1, 2): None}
    z_tab = {F(-1, 2): F(1), F(-1, 4): F(1, 3), F(0): F(0),
             F(1, 4): F(-1, 5), F(1, 2): F(-1, 3)}
    m_tab = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 12), F(0): F(2),
             F(1, 4): F(-1, 20), F(1, 2): F(-1, 6)}
    for t in TS:
        (a1, b1), (a2, b2) = entries_Q(t)
        w1, w2 = zeros(a1, b1, a2, b2)
        fails = check(f"Q0 t={t}: zeros w1={w1} w2={w2}",
                     w1 == -t / (F(1) + t) and w2 == -t, fails)
        tn = node_margin(a1, b1, a2, b2)
        fails = check(f"Q1 t={t}: t_N = {tn} (want {tn_tab[t]})",
                     tn == tn_tab[t], fails)
        fails = check(f"Q2 t={t}: dim = {dim_tab[t]}",
                     region_dim(a1, b1, a2, b2) == dim_tab[t], fails)
        kappa = -(a1 * a2) / (a1 - a2)
        g = w2 - w1
        fails = check(f"Q3 t={t}: PEAK IDENTITY t_N == κ·g",
                     tn == kappa * g, fails)
        z1 = z_tab[t]
        fails = check(f"Q4 t={t}: z1 = {z1}", w1 == z1, fails)
        m = child_margin(a1, b1, a2, b2, t)
        fails = check(f"Q5 t={t}: m1 = {m} (want {m_tab[t]})",
                     m == m_tab[t], fails)
    # Q1b: silence ratios −t/(2+t) → 0
    for t, want in ((F(-1, 2), F(1, 3)), (F(-1, 4), F(1, 7)),
                    (F(1, 4), F(-1, 9)), (F(1, 2), F(-1, 5))):
        (a1, b1), (a2, b2) = entries_Q(t)
        tn = node_margin(a1, b1, a2, b2)
        fails = check(f"Q1b t={t}: t_N/t = {want}", tn / t == want,
                     fails)
    # Q5b: firing slopes (2 − m1)/|t|
    for t, want in ((F(-1, 2), F(5)), (F(-1, 4), F(25, 3)),
                    (F(1, 4), F(41, 5)), (F(1, 2), F(13, 3))):
        (a1, b1), (a2, b2) = entries_Q(t)
        m = child_margin(a1, b1, a2, b2, t)
        fails = check(f"Q5b t={t}: slope {(F(2) - m) / abs(t)} "
                     f"(want {want})",
                     (F(2) - m) / abs(t) == want, fails)
    # Q6: vacuity census at t = 0 (both vacuous) and t = 1/4
    (a1, b1), (a2, b2) = entries_Q(F(0))
    w1, _ = zeros(a1, b1, a2, b2)
    fails = check("Q6 t=0: e1, e2 vacuous at z1",
                 (a1 * w1 + b1 == 0) and (a2 * w1 + b2 == 0),
                 fails)
    (a1, b1), (a2, b2) = entries_Q(F(1, 4))
    w1, _ = zeros(a1, b1, a2, b2)
    fails = check("Q6 t=1/4: e2 kept at z1",
                 (a2 * w1 + b2) != 0, fails)
    return fails


def part_Q2(fails):
    print("Family Q2 (QUADRATIC-CONSTANT descent specimen:")
    print("  silent-positive t_N, dim flip; vacuity-jump child)")
    tn_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
              F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
               F(1, 4): 1, F(1, 2): 1}
    z_tab = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 12), F(0): F(0),
             F(1, 4): F(-1, 20), F(1, 2): F(-1, 6)}
    m_tab = {F(-1, 2): F(1), F(-1, 4): F(1, 6), F(0): F(2),
             F(1, 4): F(1, 10), F(1, 2): F(1, 3)}
    for t in TS:
        (a1, b1), (a2, b2) = entries_Q2(t)
        w1, w2 = zeros(a1, b1, a2, b2)
        fails = check(f"R0 t={t}: zeros w1={w1} w2={w2}",
                     w1 == -(t * t) / (F(1) + t)
                     and w2 == (t * t) / (F(1) - t), fails)
        tn = node_margin(a1, b1, a2, b2)
        fails = check(f"R1 t={t}: t_N = {tn} (want {tn_tab[t]})",
                     tn == tn_tab[t], fails)
        fails = check(f"R2 t={t}: dim = {dim_tab[t]}",
                     region_dim(a1, b1, a2, b2) == dim_tab[t], fails)
        kappa = -(a1 * a2) / (a1 - a2)
        g = w2 - w1
        fails = check(f"R3 t={t}: PEAK IDENTITY t_N == κ·g",
                     tn == kappa * g, fails)
        z1 = z_tab[t]
        fails = check(f"R4 t={t}: z1 = {z1}", w1 == z1, fails)
        m = child_margin(a1, b1, a2, b2, t)
        fails = check(f"R5 t={t}: m1 = {m} (want {m_tab[t]})",
                     m == m_tab[t], fails)
    # R1b: silence ratios t_N/t = t → 0
    for tt in (F(1, 4), F(1, 2), F(-1, 4), F(-1, 2)):
        (a1, b1), (a2, b2) = entries_Q2(tt)
        tn = node_margin(a1, b1, a2, b2)
        fails = check(f"R1b t={tt}: t_N/t = {tt}", tn / tt == tt,
                     fails)
    # R5b: firing slopes (2 − m1)/|t|
    for t, want in ((F(-1, 2), F(2)), (F(-1, 4), F(22, 3)),
                    (F(1, 4), F(38, 5)), (F(1, 2), F(10, 3))):
        (a1, b1), (a2, b2) = entries_Q2(t)
        m = child_margin(a1, b1, a2, b2, t)
        fails = check(f"R5b t={t}: slope {(F(2) - m) / abs(t)} "
                     f"(want {want})",
                     (F(2) - m) / abs(t) == want, fails)
    # R6: vacuity census at t = 0 and t = 1/4
    (a1, b1), (a2, b2) = entries_Q2(F(0))
    w1, _ = zeros(a1, b1, a2, b2)
    fails = check("R6 t=0: e1, e2 vacuous at z1",
                 (a1 * w1 + b1 == 0) and (a2 * w1 + b2 == 0),
                 fails)
    (a1, b1), (a2, b2) = entries_Q2(F(1, 4))
    w1, _ = zeros(a1, b1, a2, b2)
    fails = check("R6 t=1/4: e2 kept at z1",
                 (a2 * w1 + b2) != 0, fails)
    return fails


def main():
    print("M007 §6.7 probe 11: the I4-extension audit — families")
    print("Q (matrix, moving gradients, empty side) and Q2")
    print("(quadratic-constant descent) — pre-registered")
    print("predictions in the module docstring")
    fails = []
    fails = part_Q(fails)
    fails = part_Q2(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
