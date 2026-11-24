#!/usr/bin/env python3
"""M007 §6.7 probe 25 (2026-11-19, session 25, eighteenth
unit): the μ7 TYPE-TABLE corroboration on D4 branch_A —
the k = 2 node's six-regime collapse/departure taxonomy
(the (λ20) closed forms re-derived from the CORNER
IDENTITY B = c₀t + t(x₃+2) − 2(u+2)). Exact Fractions;
imports ONLY registered modules (probe 24's cand_gen, the
probe-22 tables); the type classification, the four hand
families, and the gates are FRESH code. Pre-registered
BEFORE run-1; failures preserved.

MOTIVATION: μ7 Part C/D (§6.7 addendum 15): at t = 0 the
k = 2 node's maximizer sits at face dimension k − r with
the TYPE TRICHOTOMY r = k (corner) / 0 < r < k (riding-
wall) / r = 0 (interior); the SUBTYPE is decided by which
square tie systems stay feasible near 0 — the feasibility
gates are affine in the Cramer values. On D4 branch_A the
hand table (twice-derived; the second pass from the
corner identity; checked vs AM_TAB 20/20 pre-probe):

  t = 0 (all c₀): T1 corner (−2,−2), the release tie
    {B, x₁+2, x₃+2} degenerate (all = 0; F = 0 too).
  UP t > 0, c₀ > −2: T1γ interior departure via
    (B, G, x₁+2), v = J/(3+t), first-order — fires.
  UP t > 0, c₀ = −2: T1β wall ride (B, G) at u+2 = 0,
    v = J/(1+t) < 0, silent (the firing passes below).
  DOWN t < 0, c₀ < 0: T1γ interior release via
    (B, x₁+2, x₃+2), v = c₀t/(3−t) > 0, first-order.
  DOWN t < 0, c₀ = 0: T1α quiet corner — BOTH closed
    forms carry the c₀ factor and vanish (the D1
    t-cancellation mechanism).
  DOWN t < 0, c₀ > 0: T1α′ corner evaluation v = c₀t
    (the release tie infeasible: v < 0 pushes u = v−2
    out of the box).

PRE-REGISTERED LAWS:

P25-1 (t = 0, all c₀): the cand_gen attainer is at the
  corner w = (−2,−2) with r = 2 and active set ⊇
  {B, bx1p, bx3p} (all = 0).
P25-2 (up, c₀ ∈ {0, 2, −1}): r = 0, active ⊇ {B, G,
  bx1p}, v = J/(3+t); AND the WALL family's capped value
  (the x₁+2 slack vanishes on its wall) is strictly
  below the margin (the wall candidate never attains
  when v > 0).
P25-3 (up, c₀ = −2): r = 1, the single tight wall is the
  u+2 wall (grad (1,0)), active = {B, G} exactly, v =
  J/(1+t) < 0 with the cap inactive (bx1p = 0 > v).
P25-4 (down, c₀ = 0): m = 0, r = 2 (the corner), and
  BOTH closed forms vanish at the cell: c₀t/(3−t) = 0
  and the corner c₀t = 0 (the quiet mechanism).
P25-5 (down, c₀ = 2): r = 2, active = {B} exactly,
  m = c₀t; the release family value c₀t/(3−t) < 0 and
  its point is box-INFEASIBLE (u = v−2 < −2).
P25-6 (down, c₀ ∈ {−1, −2}): r = 0, active ⊇ {B, bx1p,
  bx3p}, v = c₀t/(3−t) > 0.
P25-7 (the closed-form table law, all 20 cells): the max
  over the FOUR hand families (up tie / release tie /
  wall tie / corner, each FULLY capped over the live
  entries, each box-feasibility-checked) EQUALS AM_TAB
  and the LP margin — the hand table is COMPLETE (no
  other candidate family ever wins on D4 branch_A);
  PLUS the GATE law: the up-tie and release-tie families
  are box-feasible exactly iff v ≥ 0 (the regime gates
  ARE the feasibility boundaries).
P25-8 (the type census, all 20 cells): the attainer's
  face count r(t) matches the predicted table: t = 0 →
  2; up: c₀ > −2 → 0, c₀ = −2 → 1; down: c₀ < 0 → 0,
  c₀ ≥ 0 → 2.

Honest design record: the hand table was derived TWICE
(the first pass had an algebra slip in the release tie —
v(t−4) instead of v(t−3) — caught against probe 24's
registered attainer data; the second pass derived all
three forms from the corner identity and caught two cap
bugs (the uncapped corner; the wall-tie gate) via the
20-cell AM_TAB check — ALL BEFORE this probe was
written). The probe is the machine pass.

Output preserved in m007_sidefree_probe25-output.txt.
"""
import os
import sys
from fractions import Fraction as F
import importlib.util


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HERE = os.path.dirname(os.path.abspath(__file__))
P24 = _load("m007p24", os.path.join(HERE,
                                    "m007_sidefree_probe24.py"))
P22 = P24.P22

check = P22.check
BOX3 = P22.BOX3
TS = P22.TS
C0S = P22.C0S
AM_TAB = P22.AM_TAB
restrict = P22.restrict
cand_gen = P24.cand_gen
d4_forms = P24.d4_forms
dot = P24.dot

X0A = (F(0), F(0), F(0))
ZA = ((F(1), F(1), F(0)), (F(0), F(0), F(1)))


def live_fids(entries, x0, Z):
    """The live signed restricted entries WITH fids, in
    cand_gen's order (same drop rule)."""
    out = []
    for (fid, form, sg) in entries:
        g, c = restrict(form, x0, Z)
        if any(v != 0 for v in g) or c != 0:
            out.append((fid, tuple(sg * v for v in g), sg * c))
    return out


def in_box(w):
    return all(F(-2) <= v <= F(2) for v in w)


def main():
    print("M007 §6.7 probe 25: the mu7 type-table "
          "corroboration on D4 branch_A (pre-registered)")
    fails = []
    for c0 in C0S:
        print(f"--- c0 = {c0} ---")
        for t in TS:
            Af, Bf, Ff, Gf = d4_forms(c0, t)
            entA = [("B", Bf, F(1)), ("F", Ff, F(1)),
                    ("G", Gf, F(1))] + BOX3
            m_LP = P22.node_margin_box(entA, X0A, ZA)
            m, att, live, walls = cand_gen(entA, X0A, ZA)
            lf = live_fids(entA, X0A, ZA)
            w = att['w'] if att else None
            r = sum(1 for (g, c) in walls
                    if w is not None and dot(g, w) + c == 0)
            active = set(fid for (fid, g, c) in lf
                         if w is not None
                         and dot(g, w) + c == m)
            J = t * (2 + c0 - t)
            lab = f"c0={c0} t={t}"

            # the four hand families (fully capped)
            fams = []
            v_up = J / (3 + t)
            pt_up = (v_up - F(2), -t - v_up)
            feas_up = in_box(pt_up)
            cap_up = (min(dot(g, pt_up) + c
                          for (fid, g, c) in lf)
                      if feas_up and lf else None)
            v_rel = c0 * t / (3 - t)
            pt_rel = (v_rel - F(2), v_rel - F(2))
            feas_rel = in_box(pt_rel)
            cap_rel = (min(dot(g, pt_rel) + c
                           for (fid, g, c) in lf)
                       if feas_rel and lf else None)
            v_wal = J / (1 + t)
            pt_wal = (F(-2), -t - v_wal)
            feas_wal = in_box(pt_wal)
            cap_wal = (min(dot(g, pt_wal) + c
                           for (fid, g, c) in lf)
                       if feas_wal and lf else None)
            pt_cor = (F(-2), F(-2))
            cap_cor = (min(dot(g, pt_cor) + c
                           for (fid, g, c) in lf) if lf
                       else None)
            for (nm, cap) in (("up", cap_up), ("rel", cap_rel),
                              ("wal", cap_wal),
                              ("cor", cap_cor)):
                if cap is not None:
                    fams.append((cap, nm))
            pred, which = max(fams, key=lambda p: p[0])

            if t == 0:
                # P25-1
                fails = check(
                    f"P25-1 {lab}: att at the corner, r=2, "
                    f"active ⊇ {{B, bx1p, bx3p}} "
                    f"(att w={w}, r={r}, active={sorted(active)})",
                    w == (F(-2), F(-2)) and r == 2
                    and {"B", "bx1p", "bx3p"} <= active, fails)
            elif t > 0 and c0 > F(-2):
                # P25-2
                fails = check(
                    f"P25-2 {lab}: r=0, active ⊇ {{B,G,bx1p}}, "
                    f"v=J/(3+t)={v_up} (r={r}, "
                    f"active={sorted(active)}, att v={att['v']})",
                    r == 0
                    and {"B", "G", "bx1p"} <= active
                    and att['v'] == v_up, fails)
                fails = check(
                    f"P25-2 {lab}: the WALL family capped "
                    f"{cap_wal} < m {m} (never attains, v>0)",
                    cap_wal is not None and cap_wal < m, fails)
            elif t > 0:
                # P25-3 (c0 = -2)
                twalls = [g for (g, c) in walls
                          if dot(g, w) + c == 0]
                fails = check(
                    f"P25-3 {lab}: r=1, tight wall = u+2 "
                    f"(grad (1,0)), active={{B,G}}, v=J/(1+t)"
                    f"={v_wal} < 0, cap inactive (bx1p=0>v)",
                    r == 1 and twalls == [(F(1), F(0))]
                    and active == {"B", "G"}
                    and att['v'] == v_wal and v_wal < 0
                    and dot((F(1), F(0)), w) + F(2) == 0, fails)
            elif t < 0 and c0 == 0:
                # P25-4
                fails = check(
                    f"P25-4 {lab}: quiet corner m=0, r=2, "
                    f"both forms vanish (c0t/(3-t)={v_rel}, "
                    f"c0t={c0 * t})",
                    m == 0 and r == 2 and v_rel == 0
                    and c0 * t == 0, fails)
            elif t < 0 and c0 > 0:
                # P25-5
                fails = check(
                    f"P25-5 {lab}: corner r=2, active={{B}}, "
                    f"m=c0t={c0 * t}; release {v_rel} < 0 "
                    f"box-infeasible (u={pt_rel[0]})",
                    r == 2 and active == {"B"}
                    and m == c0 * t and v_rel < 0
                    and not feas_rel and pt_rel[0] < F(-2),
                    fails)
            else:
                # P25-6 (down, c0 < 0)
                fails = check(
                    f"P25-6 {lab}: r=0, active ⊇ "
                    f"{{B,bx1p,bx3p}}, v=c0t/(3−t)={v_rel} > 0 "
                    f"(r={r}, active={sorted(active)})",
                    r == 0
                    and {"B", "bx1p", "bx3p"} <= active
                    and att['v'] == v_rel and v_rel > 0, fails)

            # P25-7: the closed-form table law + the gates
            fails = check(
                f"P25-7 {lab}: the four-family hand table "
                f"max {pred} ({which}) == AM_TAB "
                f"{AM_TAB[c0][t]} == LP {m_LP}",
                pred == AM_TAB[c0][t] == m_LP, fails)
            fails = check(
                f"P25-7g {lab}: the GATE law — up-tie "
                f"feasible iff v≥0 (feas={feas_up}, "
                f"v={v_up}); release likewise "
                f"(feas={feas_rel}, v={v_rel})",
                feas_up == (v_up >= 0)
                and feas_rel == (v_rel >= 0), fails)

            # P25-8: the type census
            if t == 0:
                want_r = 2
            elif t > 0:
                want_r = 0 if c0 > F(-2) else 1
            else:
                want_r = 0 if c0 < 0 else 2
            fails = check(
                f"P25-8 {lab}: the attainer face count "
                f"r={r} matches the predicted type table "
                f"({want_r})",
                r == want_r, fails)

    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
