#!/usr/bin/env python3
"""M007 §6.7 probe 9 (2026-11-21): the (β) gap (= H3′(c))
SANDWICH ANALYSIS machine-checked on three designed families.

CONTEXT. Corollary I5 reduced d=2 matrix per-level completeness
to the single (β) configuration: non-proportional pair, s
silent in every direction, s ≥ 0 near θ₀, s > 0 arbitrarily
near θ₀. The sandwich geometry: the wedge opens into R_{M′}
through a contact between the pair's A-edge and an M′-wall
(the riding wall W), the up-sliver capped by a moving cap C,
the down-sliver bounded by the pair's own B-edge. Constants:
h* = crossing height, b₀ = B-edge height at t=0.

THE CORRECTED CROSSING LAW (pre-use correction of the main
agent's OWN earlier hand derivation, caught by re-derivation
before the machine saw it): the down-side reach is attained
at the crossing of A_wall(x₂) = qt(x₂−h*) with B(x₂) =
x₂−b₀−b₁t, whose value is
    v = qt[(b₀−h*) + b₁t]/(1−qt)   — FIRST-ORDER whenever
b₀ < h*. (The buggy derivation dropped the qt(b₀−h*) term
and claimed a "matched velocity" b₁ = q(h*−b₀) silences the
down side; it does NOT.) Consequences, here machine-checked:

Family V (b₀ = 0 < h* = 1; clean): the naive (β) attempt.
  A = x1 + t·x2 − t (σ+1), B = x2 − t (σ+1);
  M′ = {W: x1 ≤ 0} ∩ {C: x2 ≤ 1+t} ∩ box.
  UP side: the sliver is capped by C at first-order distance:
    s(t) = t² — SILENT, s > 0 (the E6/one-binder product).
  DOWN side: the sliver grows down to the B-edge and the
  crossing law gives s(t) = −t EXACTLY — the root FIRES
  (slope −1). So V is NOT a (β)-configuration: the (β)
  attempt fails on the B-edge binder.
  NEW POSITIVE PHENOMENON: on the UP side, where the root is
  silent, the BRANCH M″_A fires by the VACUITY JUMP: W
  (x1 ≤ 0) coincides with the A-edge at t = 0, is
  exactly-vacuous on the branch slice there (dropped),
  giving branch margin t_A(0) = 1/2 (the B/C tent peak); for
  t ≠ 0 W enters at O(t) values and caps the tent:
  t_A(t) = t²/(1+t) → 0: |Δt_A|/|t| → ∞. A FIRING AT A
  CONSTANT-DIM k=1 NODE (dims (1,1,1,1,1)) — not an I4
  flip-trigger; the walk finds it one level below a silent
  root margin.

Family V′ (the second-cap pinch): add C2: x2 ≥ 1+t (the
  same form as C with OPPOSED σ). Now the down sliver is
  capped at first-order distance too and the root achieves
  the FULL (β) SIGNATURE: s(t) = t² BOTH sides (silent,
  positive), dims (1,0,1) dip — but M′ is pinched between
  coincident opposed walls at every t: dim R_{M′} = 1:
  UNCLEAN. The registered (c) obstruction ("both sides
  second-order need two binders; M′-binders on opposed
  sides coincident at θ₀ pinch R_{M′}"), machine-verified.

Family Vc (b₀ = h* = 1; the COLLAPSE route): B = x2 − 1 − t.
  Now the B-edge sits AT the crossing height at t = 0 and
  the down side is silent (crossing value b₁t²/(1−qt)-type,
  second-order) — but the θ₀-locus collapses:
  R_M(0) = {(0,1)}, dims (1,0,1) dip via COLLAPSE, and:
  - the root is QUIET (s ≡ 0: B ≤ 0 on all of R_{M′} since
    x2 ≤ 1+t, so min(A,B) ≤ 0, attained 0);
  - branch M″_B (stack B) has dim FLIP (0,1,0,1,1) with
    SILENT margin t_B(t) = t²/2 (the family-W pattern, now
    with a NON-proportional pair);
  - the apex child (stack {A,B}; the point (−t², 1+t))
    FIRES by the vacuity jump: margin 1 at t = 0 (B, C and
    W all exactly-vacuous there; box-only min = 1) vs t²
    near (W enters) — infinite slope. Lemma I4's
    child-firing, machine-exercised with a non-proportional
    pair.
  - branch M″_A is QUIET (margin ≡ 0: the B/C opposed pair
    on the slice caps the min at 0) with constant dim 0.

THE SANDWICH DICHOTOMY (hand-proved, to be registered in the
note after this run): in the sandwich geometry, down-side
silence forces the down binder to sit at the crossing height
at t = 0; an M′-binder there is coincident-opposed with the
up cap (unclean, V′); the B-binder there collapses the θ₀-
locus (branch flip ⟹ I4 child fires, Vc); any binder strictly
below (box, lower wall, B-edge with b₀ < h*) leaves a
first-order reach (root fires, V). So (β) cannot occur
cleanly in the sandwich world without a firing somewhere.
REMAINING GAP (honest): non-sandwich geometries — multiple
contacts, apex-tangency openings, box-hosted θ₀-loci.

PRE-REGISTERED PREDICTIONS (all hand-derived; TS =
(−1/2, −1/4, 0, 1/4, 1/2)):

Family V:
  V0  frames ok (branch slice {A=0}: x0=(t,0), Z=[(−t,1)]);
  V1  root s: (1/2, 1/4, 0, 1/16, 1/4);
  V1b up-silence ratios s(t)/t at t∈{1/4,1/8}: (1/4, 1/8)
      → 0; down-FIRING ratios at t∈{−1/4,−1/8}: (−1,−1);
  V2  root dims (2,2,1,2,2) — the dip;
  V3  M′ dims (2,2,2,2,2) — clean;
  V4  pair det = 1 at all five t;
  V5  branch dims (1,1,1,1,1) — CONSTANT;
  V6  branch margins (1/2, 1/4, 1/2, 1/20, 1/6);
  V8  branch JUMP slopes (t_A(0)−t_A(t))/t up at
      t∈{1/8,1/4,1/2}: (35/9, 9/5, 2/3) → ∞; down at
      t∈{−1/8,−1/4}: (3, 1) → ∞;
  V9  W-vacuity on the branch slice: vac at t=0, kept at
      t=1/4 (registered value-based test).

Family V′:
  Q1  root s = t²: (1/4, 1/16, 0, 1/16, 1/4);
  Q1b both-sided silence ratios s(t)/t at
      t∈{±1/8, ±1/4}: (1/8, −1/8, 1/4, −1/4) → 0;
  Q2  root dims (1,1,0,1,1);
  Q3  M′ dims (1,1,1,1,1) — UNCLEAN (the pinch);
  Q4  pair det = 1 at all five t.

Family Vc:
  K0  frames ok (branch_A, branch_B, apex-child slices);
  K1  root s ≡ 0 — QUIET;
  K2  root dims (1,1,0,1,1) — the collapse dip;
  K3  M′ dims (2,2,2,2,2) — clean;
  K4  pair det = 1 at all five t;
  K5  branch_A dims (0,0,0,0,0) — constant degenerate;
  K6  branch_A margins (0,0,0,0,0) — QUIET (B/C opposed
      pair on the slice);
  K7  branch_B dims (1,1,0,1,1) — the FLIP;
  K8  branch_B margins (1/8, 1/32, 0, 1/32, 1/8) — silent
      (t²/2);
  K8b silence ratios t_B(t)/t at t∈{±1/4,±1/2}:
      (1/8, −1/8, 1/4, −1/4);
  K9  apex-child dims (0,0,0,0,0);
  K10 apex-child margins (1/4, 1/16, 1, 1/16, 1/4) — the
      VACUITY JUMP (B, C, W all exactly-vacuous at t=0;
      box-only margin 1);
  K10b apex firing slopes (1−t²)/|t| at |t|∈{1/4,1/2}:
      (15/4, 3/2) → ∞.

Output preserved in m007_sidefree_probe9-output.txt.
"""

import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


P8 = _load("m007p8", os.path.join(HERE, "m007_sidefree_probe8.py"))
P7 = P8.P7

check = P8.check
lp_max = P8.lp_max
restrict = P8.restrict
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box
BOX2 = P8.BOX2
TS = P8.TS
TSX = TS + (F(1, 8), F(-1, 8))


# ---- the forms ---------------------------------------------------------

def Aform(t):
    """A = x1 + t·x2 − t."""
    return (F(1), t, F(-t))


def Bform(t, b0):
    """B = x2 − b0 − t."""
    return (F(0), F(1), F(-b0 - t))


def Wform():
    """W: x1 ≤ 0 (form x1, σ −1)."""
    return (F(1), F(0), F(0))


def Cform(t):
    """C: x2 ≤ 1+t (form x2−1−t, σ −1)."""
    return (F(0), F(1), F(-1 - t))


# ---- root machinery ----------------------------------------------------

def root_s(t, b0, pinch):
    """s = max over R_{M′}(t) of min(A, B). LP over (x1, x2, v),
    constraint convention c·y ≥ k (probe 7/8 row pattern)."""
    cons = [
        ((F(1), t, F(-1)), F(t)),            # A − v ≥ 0
        ((F(0), F(1), F(-1)), F(b0 + t)),    # B − v ≥ 0
        ((F(-1), F(0), F(0)), F(0)),         # x1 ≤ 0
        ((F(0), F(-1), F(0)), F(-1 - t)),    # x2 ≤ 1+t
        ((F(1), F(0), F(0)), F(-2)),         # x1 ≥ −2
        ((F(-1), F(0), F(0)), F(-2)),         # x1 ≤ 2
        ((F(0), F(1), F(0)), F(-2)),          # x2 ≥ −2
        ((F(0), F(-1), F(0)), F(-2)),         # x2 ≤ 2
    ]
    if pinch:
        cons.append(((F(0), F(1), F(0)), F(1 + t)))  # x2 ≥ 1+t
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries(t, b0, pinch):
    es = [("A", Aform(t), F(1)), ("B", Bform(t, b0), F(1)),
          ("W", Wform(), F(-1)), ("C", Cform(t), F(-1))]
    if pinch:
        es.append(("C2", Cform(t), F(1)))     # opposed σ, same form
    return es + BOX2


def mp_entries(t, pinch):
    es = [("W", Wform(), F(-1)), ("C", Cform(t), F(-1))]
    if pinch:
        es.append(("C2", Cform(t), F(1)))
    return es + BOX2


def pair_det(t):
    return Aform(t)[0] * Bform(t, F(0))[1] \
        - Aform(t)[1] * Bform(t, F(0))[0]


# ---- branch machinery (stack A) ---------------------------------------

def branch_frame(t):
    """Slice {A = 0}: x0 = (t, 0), Z = [(−t, 1)]."""
    return (t, F(0)), ((F(-t), F(1)),)


def branch_margin_entries(t, b0):
    """Node M″_A: stack {A}; remaining entries B, W, C, box."""
    return [("B", Bform(t, b0), F(1)), ("W", Wform(), F(-1)),
            ("C", Cform(t), F(-1))] + BOX2


def branch_dim_entries(t, b0):
    return ([("g", Aform(t), F(1)), ("g", Aform(t), F(-1))]
            + branch_margin_entries(t, b0))


# ---- Vc: branch B and the apex child ----------------------------------

def branchB_frame(t):
    """Slice {B = 0}: x0 = (0, 1+t), Z = [(1, 0)]."""
    return (F(0), F(1) + t), ((F(1), F(0)),)


def branchB_margin_entries(t):
    """Node M″_B: stack {B}; remaining entries A, W, C, box."""
    return [("A", Aform(t), F(1)), ("W", Wform(), F(-1)),
            ("C", Cform(t), F(-1))] + BOX2


def branchB_dim_entries(t):
    return ([("g", Bform(t, F(1)), F(1)),
             ("g", Bform(t, F(1)), F(-1))]
            + branchB_margin_entries(t))


def apex_point(t):
    """{A = 0} ∩ {B = 0} with b0 = 1: x2 = 1+t, x1 = −t²."""
    return (-(t * t), F(1) + t)


def apex_margin_entries(t):
    """Node M″_{A,B}: stack {A,B}; remaining W, C, box."""
    return [("W", Wform(), F(-1)), ("C", Cform(t), F(-1))] + BOX2


def apex_dim_entries(t):
    return ([("gA", Aform(t), F(1)), ("gA", Aform(t), F(-1)),
             ("gB", Bform(t, F(1)), F(1)),
             ("gB", Bform(t, F(1)), F(-1))]
            + apex_margin_entries(t))


# ---- the parts ---------------------------------------------------------

def part_V(fails):
    print("Family V (clean (β)-attempt: up silent, down fires, "
          "branch jump)")
    b0 = F(0)
    s_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 2, F(-1, 4): 2, F(0): 1,
               F(1, 4): 2, F(1, 2): 2}
    bm_tab = {F(-1, 2): F(1, 2), F(-1, 4): F(1, 4), F(0): F(1, 2),
              F(1, 4): F(1, 20), F(1, 2): F(1, 6)}
    for t in TS:
        x0, Z = branch_frame(t)
        fails = check(f"V0 t={t}: frame", frame_ok([Aform(t)], x0, Z),
                      fails)
        s = root_s(t, b0, False)
        fails = check(f"V1 t={t}: s = {s} (want {s_tab[t]})",
                      s == s_tab[t], fails)
        fails = check(f"V2 t={t}: root dim (want {dim_tab[t]})",
                      dim_of(root_entries(t, b0, False), 2)
                      == dim_tab[t], fails)
        fails = check(f"V3 t={t}: M′ dim 2",
                      dim_of(mp_entries(t, False), 2) == 2, fails)
        fails = check(f"V4 t={t}: det = 1", pair_det(t) == 1, fails)
        fails = check(f"V5 t={t}: branch dim 1",
                      dim_of(branch_dim_entries(t, b0), 2) == 1,
                      fails)
        bm = node_margin_box(branch_margin_entries(t, b0), x0, Z)
        fails = check(f"V6 t={t}: branch margin {bm} "
                      f"(want {bm_tab[t]})", bm == bm_tab[t], fails)
    # V1b: up silence / down firing ratios
    for tt, want in ((F(1, 4), F(1, 4)), (F(1, 8), F(1, 8)),
                     (F(-1, 4), F(-1)), (F(-1, 8), F(-1))):
        r = root_s(tt, b0, False) / tt
        fails = check(f"V1b t={tt}: ratio {r} (want {want})",
                      r == want, fails)
    # V8: branch jump slopes (t_A(0) − t_A(t))/t
    m0 = F(1, 2)
    for tt, want in ((F(1, 8), F(35, 9)), (F(1, 4), F(9, 5)),
                     (F(1, 2), F(2, 3)), (F(-1, 8), F(3)),
                     (F(-1, 4), F(1))):
        x0, Z = branch_frame(tt)
        me = node_margin_box(branch_margin_entries(tt, b0), x0, Z)
        sl = (m0 - me) / abs(tt)
        fails = check(f"V8 t={tt}: jump slope {sl} (want {want})",
                      sl == want, fails)
    # V9: W vacuity on the branch slice (value-based test)
    x0, Z = branch_frame(F(0))
    grad, const = restrict(Wform(), x0, Z)
    fails = check("V9 t=0: W vacuous on slice "
                  f"(grad {grad}, const {const})",
                  not any(grad) and const == 0, fails)
    x0, Z = branch_frame(F(1, 4))
    grad, const = restrict(Wform(), x0, Z)
    fails = check("V9 t=1/4: W kept on slice "
                  f"(grad {grad}, const {const})",
                  (grad, const) == ((F(-1, 4),), F(1, 4)), fails)
    return fails


def part_Q(fails):
    print("Family V′ (the second-cap pinch: (β) signature, "
          "unclean)")
    b0 = F(0)
    s_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    dim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
               F(1, 4): 1, F(1, 2): 1}
    for t in TS:
        s = root_s(t, b0, True)
        fails = check(f"Q1 t={t}: s = {s} (want {s_tab[t]})",
                      s == s_tab[t], fails)
        fails = check(f"Q2 t={t}: root dim (want {dim_tab[t]})",
                      dim_of(root_entries(t, b0, True), 2)
                      == dim_tab[t], fails)
        fails = check(f"Q3 t={t}: M′ dim 1 (UNCLEAN)",
                      dim_of(mp_entries(t, True), 2) == 1, fails)
        fails = check(f"Q4 t={t}: det = 1", pair_det(t) == 1, fails)
    # Q1b: both-sided silence ratios
    for tt, want in ((F(1, 8), F(1, 8)), (F(-1, 8), F(-1, 8)),
                     (F(1, 4), F(1, 4)), (F(-1, 4), F(-1, 4))):
        r = root_s(tt, b0, True) / tt
        fails = check(f"Q1b t={tt}: ratio {r} (want {want})",
                      r == want, fails)
    return fails


def part_K(fails):
    print("Family Vc (collapse route: quiet root, branch flip, "
          "apex child jump)")
    b0 = F(1)
    dim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
               F(1, 4): 1, F(1, 2): 1}
    bmB_tab = {F(-1, 2): F(1, 8), F(-1, 4): F(1, 32), F(0): F(0),
               F(1, 4): F(1, 32), F(1, 2): F(1, 8)}
    apex_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(1),
                F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    for t in TS:
        x0A, ZA = branch_frame(t)
        x0B, ZB = branchB_frame(t)
        pa = apex_point(t)
        fails = check(
            f"K0 t={t}: frames",
            frame_ok([Aform(t)], x0A, ZA)
            and frame_ok([Bform(t, b0)], x0B, ZB)
            and frame_ok([Aform(t), Bform(t, b0)], pa, []),
            fails)
        s = root_s(t, b0, False)
        fails = check(f"K1 t={t}: s = {s} (want 0)", s == 0, fails)
        fails = check(f"K2 t={t}: root dim (want {dim_tab[t]})",
                      dim_of(root_entries(t, b0, False), 2)
                      == dim_tab[t], fails)
        fails = check(f"K3 t={t}: M′ dim 2",
                      dim_of(mp_entries(t, False), 2) == 2, fails)
        fails = check(f"K4 t={t}: det = 1", pair_det(t) == 1, fails)
        fails = check(f"K5 t={t}: branch_A dim 0",
                      dim_of(branch_dim_entries(t, b0), 2) == 0,
                      fails)
        bmA = node_margin_box(branch_margin_entries(t, b0), x0A, ZA)
        fails = check(f"K6 t={t}: branch_A margin {bmA} (want 0)",
                      bmA == 0, fails)
        fails = check(f"K7 t={t}: branch_B dim (want {dim_tab[t]})",
                      dim_of(branchB_dim_entries(t), 2)
                      == dim_tab[t], fails)
        bmB = node_margin_box(branchB_margin_entries(t), x0B, ZB)
        fails = check(f"K8 t={t}: branch_B margin {bmB} "
                      f"(want {bmB_tab[t]})", bmB == bmB_tab[t],
                      fails)
        fails = check(f"K9 t={t}: apex dim 0",
                      dim_of(apex_dim_entries(t), 2) == 0, fails)
        am = node_margin_box(apex_margin_entries(t), pa, [])
        fails = check(f"K10 t={t}: apex margin {am} "
                      f"(want {apex_tab[t]})", am == apex_tab[t],
                      fails)
    # K8b: branch_B silence ratios t_B(t)/t = t/2
    for tt, want in ((F(1, 4), F(1, 8)), (F(-1, 4), F(-1, 8)),
                     (F(1, 2), F(1, 4)), (F(-1, 2), F(-1, 4))):
        x0B, ZB = branchB_frame(tt)
        r = node_margin_box(branchB_margin_entries(tt), x0B, ZB) / tt
        fails = check(f"K8b t={tt}: ratio {r} (want {want})",
                     r == want, fails)
    # K10b: apex firing slopes (1 − t²)/|t|
    for tt, want in ((F(1, 4), F(15, 4)), (F(1, 2), F(3, 2)),
                     (F(-1, 4), F(15, 4)), (F(-1, 2), F(3, 2))):
        am = node_margin_box(apex_margin_entries(tt),
                             apex_point(tt), [])
        sl = (F(1) - am) / abs(tt)
        fails = check(f"K10b t={tt}: slope {sl} (want {want})",
                     sl == want, fails)
    return fails


def main():
    print("M007 §6.7 probe 9: the (β)-gap sandwich analysis — "
          "families V, V′, Vc (pre-registered predictions in the "
          "module docstring)")
    fails = []
    fails = part_V(fails)
    fails = part_Q(fails)
    fails = part_K(fails)
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
