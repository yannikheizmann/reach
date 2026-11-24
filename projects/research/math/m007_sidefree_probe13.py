#!/usr/bin/env python3
"""M007 §6.7 probe 13 (2026-11-22): the MULTI-CAP riding
case — machine specimens for (λ10) (the (λ8c)(β) residue).

CONTEXT (the resolution being probed; registered only after
this run). The (λ8c)(β) residue: κ's crossing law was
derived per single crossing/cap; do several caps binding
simultaneously admit a clean (β)? The reduction being
tested: the effective cap cap(t) = min_i (h_i + γ_i t) is
a finite min of affine forms — piecewise affine in t,
hence AFFINE near 0 on each side — so κ's case analysis
applies PER SIDE with the per-side binding cap:
  (a) a cap strictly BELOW the crossing height (h_i < h*)
      empties the up side entirely (the up-sliver lives
      only above h*): s⁺ < 0: no (β). Closed form at the
      corner: s⁺ = −t/2 family MC0 (attained at the
      cap-facet corner); the down side fires |t|.
  (b) SLACK caps (above the crossing height, or tying but
      slack on a given side) contribute constant-order
      positive values and never bind the peaks for small
      |t| — family MC1: root and branch laws = VB verbatim
      at t = ±1/4; HONEST TS-boundary note: at t = −1/2
      the doubled-motion cap descends onto the tent and
      engages (branch margin 1/4, not VB's 1/2) — the
      slack-cap claim is a SMALL-|t| claim, and the TS
      endpoint shows the engagement mechanism.
  (c) TYING caps (h_i = h*): the per-side binding cap is
      the per-side min. The two-sided collapse (quiet both
      sides) requires b₁ = γ_bind on BOTH signs; a motion
      switch (γ_i ≠ γ_j) makes γ_bind non-constant across
      0, so ONE side empties with the exact closed form
      s = (γ_bind − b₁)·t on that side (machine: MC2 down
      side s = t < 0; MC2b up side s = −t < 0) — the (β)
      is EXCLUDED. If all tying caps share one motion they
      are effectively a single cap (κ verbatim).

FAMILIES (box [−2,2]²; riding wall = the right box facet
x₁ ≤ 2 (the box entry 2−x₁); A_t = x₁ + t·x₂ − t − 2 (σ+1;
edge x₁ = 2+t−t·x₂ rides the facet at t = 0; h* = a₁/q = 1
for all families); B_t = x₂ − b₀ − b₁t (σ+1); caps C_i:
x₂ ≤ h_i + γ_i·t (σ+1 entries, values h_i+γ_i t − x₂);
TS = (−1/2, −1/4, 0, 1/4, 1/2)).

Family MC0 (b₀ = 0, b₁ = 1; caps [(1/2, 0)] — a FIXED cap
  strictly BELOW the crossing height):
  M0-1 root s: up side EMPTIES: s⁺ = −t/2 (attained at the
      cap-facet corner (2, 1/2)); down side FIRES: s⁻ = −t:
      tab (1/2, 1/4, 0, −1/8, −1/4).
  M0-2 root dims: (2, 2, 1, None, None) — the up side
      empty (dim None), t = 0 the riding segment [0, 1/2].

Family MC1 (b₀ = 0, b₁ = 1; caps [(1, 1), (1, 2)] — one
  binding cap, one doubled-motion cap TIED at the crossing
  height; the (γ₂=1)-side analysis):
  M1-1 root s = t² up / −t down (the binding cap C₁ for
      t > 0; the crossing law below): tab
      (1/2, 1/4, 0, 1/16, 1/4) — identical to VB.
  M1-2 root dims (2, 2, 1, 2, 2).
  M1-3 branch_A slice {A = 0}: x0 = (2+t, 0), Z = [(−t, 1)];
      branch dims CONSTANT (1,1,1,1,1) (the branch region
      x₂ ∈ [t, min-cap(t)], nonempty at all five t).
  M1-4 branch_A margins: t_A(0) = 1/2 (B/C tent peak, the
      facet slack dropped); t_A(t) = t²/(1+t) up (the
      W∩C₁ crossing, C₂ slack); t_A(t) = −t down at
      t = −1/4 (the B∩W crossing at x₂ = 0, C₂ = 1/2
      slack there); AT t = −1/2 THE C₂ CAP ENGAGES: C₂ =
      −x₂ cuts the tent, the peak moves to the B∩C₂
      crossing x₂ = −1/4: t_A(−1/2) = 1/4 (NOT VB's 1/2 —
      pre-registered as such): tab (1/4, 1/4, 1/2, 1/20,
      1/6). Jump slopes at ±1/4: 1 and 9/5 (→ ∞).
  M1-5 vacuity census: at t = 0 the facet slack (2−x₁) ≡ 0
      on the slice (dropped); C₁ and C₂ BOTH = 1−x₂ there
      (kept, not vacuous); at t = 1/4 the facet slack kept.

Family MC2 (b₀ = h* = 1, b₁ = 1; caps [(1, 1), (1, 2)] —
  the collapse case with a MOTION SWITCH: up side binds C₁
  (γ=1=b₁, matched: quiet), down side binds C₂ (γ=2≠b₁:
  MISMATCHED: empties)):
  M2-1 root s: up: s⁺ = 0 (the matched collapse strip);
      down: s⁻ = (γ_bind − b₁)t = t < 0 (the exact
      closed form, attained at the down binding cap):
      tab (−1/2, −1/4, 0, 0, 0).
  M2-2 root dims: (None, None, 0, 1, 1) — the down side
      empty, the up side the quiet 1-dim strip.

Family MC2b (b₀ = h* = 1, b₁ = 2; caps [(1, 1), (1, 2)] —
  the MIRRORED switch: down side binds C₂ (γ=2=b₁,
  matched: quiet), up side binds C₁ (γ=1≠b₁: empties)):
  M2b-1 root s: down: 0 (the matched collapse strip);
      up: s⁺ = (γ_bind − b₁)t = −t < 0: tab
      (0, 0, 0, −1/4, −1/2).
  M2b-2 root dims: (1, 1, 0, None, None).

Output preserved in m007_sidefree_probe13-output.txt.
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
restrict = P7.restrict
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX2 = P8.BOX2
TS = P8.TS   # (−1/2, −1/4, 0, 1/4, 1/2)


def vac(form, x0, Z):
    grad, const = restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


def Aform(t):
    # A = x1 + t·x2 − t − 2 (σ+1); edge rides the right facet at t=0
    return (F(1), t, -t - F(2))


def Bform(t, b0, b1):
    return (F(0), F(1), -b0 - b1 * t)


def Cform(t, h0, g):
    # cap value h0 + γ t − x2 (σ+1)
    return (F(0), F(-1), h0 + g * t)


def root_s(t, b0, b1, caps):
    """s = max over region (box ∩ all caps) of min(A, B)."""
    cons = [((F(1), t, F(-1)), t + F(2)),            # A ≥ v
            ((F(0), F(1), F(-1)), b0 + b1 * t)]      # B ≥ v
    for (h0, g) in caps:
        cons.append(((F(0), F(-1), F(0)), -(h0 + g * t)))
    cons = cons + [((F(1), F(0), F(0)), F(-2)),
                   ((F(-1), F(0), F(0)), F(-2)),
                   ((F(0), F(1), F(0)), F(-2)),
                   ((F(0), F(-1), F(0)), F(-2))]
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries(t, b0, b1, caps):
    es = [("A", Aform(t), F(1)), ("B", Bform(t, b0, b1), F(1))]
    for (h0, g) in caps:
        es.append(("C", Cform(t, h0, g), F(1)))
    return es + BOX2


def branch_A_entries(t, b0, b1, caps):
    es = [("B", Bform(t, b0, b1), F(1))]
    for (h0, g) in caps:
        es.append(("C", Cform(t, h0, g), F(1)))
    return es + BOX2


def family(name, b0, b1, caps, s_tab, dim_tab, fails, label):
    print(f"Family {name} ({label})")
    for t in TS:
        s = root_s(t, b0, b1, caps)
        fails = check(f"{name} t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        d = dim_of(root_entries(t, b0, b1, caps), 2)
        fails = check(f"{name} t={t}: root dim (want {dim_tab[t]})",
                     d == dim_tab[t], fails)
    return fails


def main():
    print("M007 §6.7 probe 13: the MULTI-CAP riding case — families")
    print("MC0, MC1, MC2, MC2b (pre-registered predictions in the")
    print("docstring)")
    fails = []

    # ---- MC0: fixed cap below the crossing height ----------------
    s_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(0),
             F(1, 4): F(-1, 8), F(1, 2): F(-1, 4)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
               F(1, 4): None, F(1, 2): None}
    fails = family("M0", F(0), F(1), [(F(1, 2), F(0))],
                   s_tab, dim_tab, fails,
                   "b0=0, b1=1, fixed cap BELOW h*: up empties")

    # ---- MC1: tying caps, one doubled motion ---------------------
    s_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
               F(1, 4): 2, F(1, 2): 2}
    ta_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 4), F(0): F(1, 2),
              F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    caps1 = [(F(1), F(1)), (F(1), F(2))]
    print("Family M1 (b0=0, b1=1, caps (1,1)+(1,2): slack-cap laws)")
    for t in TS:
        Af = Aform(t)
        x0A = (F(2) + t, F(0))
        ZA = ((F(-t), F(1)),)
        fails = check(f"M1 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        s = root_s(t, F(0), F(1), caps1)
        fails = check(f"M1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        fails = check(f"M1 t={t}: root dim (want {dim_tab[t]})",
                     dim_of(root_entries(t, F(0), F(1), caps1), 2)
                     == dim_tab[t], fails)
        bA = branch_A_entries(t, F(0), F(1), caps1)
        fails = check(f"M1 t={t}: branch_A dim (want 1)",
                     dim_of([("g", Af, F(1)), ("g", Af, F(-1))] + bA, 2)
                     == 1, fails)
        ma = node_margin_box(bA, x0A, ZA)
        fails = check(f"M1 t={t}: branch_A margin {ma} "
                     f"(want {ta_tab[t]})", ma == ta_tab[t], fails)
    for t, want in ((F(1, 4), F(9, 5)), (F(-1, 4), F(1))):
        x0A = (F(2) + t, F(0))
        ZA = ((F(-t), F(1)),)
        ma = node_margin_box(branch_A_entries(t, F(0), F(1), caps1),
                            x0A, ZA)
        fails = check(f"M1 t={t}: slope {(F(1, 2) - ma) / abs(t)} "
                     f"(want {want})",
                     (F(1, 2) - ma) / abs(t) == want, fails)
    # M1-5 census: facet slack vacuous at 0, kept at 1/4; C1, C2 kept
    x0A0 = (F(2), F(0))
    ZA0 = ((F(0), F(1)),)
    fails = check("M1 t=0: facet slack VACUOUS on slice",
                 vac((F(-1), F(0), F(2)), x0A0, ZA0), fails)
    fails = check("M1 t=0: C1, C2 kept on slice",
                 not vac(Cform(F(0), F(1), F(1)), x0A0, ZA0)
                 and not vac(Cform(F(0), F(1), F(2)), x0A0, ZA0),
                 fails)
    x0A1 = (F(2) + F(1, 4), F(0))
    ZA1 = ((F(-1, 4), F(1)),)
    fails = check("M1 t=1/4: facet slack KEPT on slice",
                 not vac((F(-1), F(0), F(2)), x0A1, ZA1), fails)

    # ---- MC2: collapse + down-side switch kill -------------------
    s_tab = {F(-1, 2): F(-1, 2), F(-1, 4): F(-1, 4), F(0): F(0),
             F(1, 4): F(0), F(1, 2): F(0)}
    dim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
               F(1, 4): 1, F(1, 2): 1}
    fails = family("M2", F(1), F(1), [(F(1), F(1)), (F(1), F(2))],
                   s_tab, dim_tab, fails,
                   "b0=1, b1=1: up matched quiet, down EMPTIES (s=t)")

    # ---- MC2b: mirrored switch -----------------------------------
    s_tab = {F(-1, 2): F(0), F(-1, 4): F(0), F(0): F(0),
             F(1, 4): F(-1, 4), F(1, 2): F(-1, 2)}
    dim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
               F(1, 4): None, F(1, 2): None}
    fails = family("M2b", F(1), F(2), [(F(1), F(1)), (F(1), F(2))],
                   s_tab, dim_tab, fails,
                   "b0=1, b1=2: down matched quiet, up EMPTIES (s=-t)")

    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
