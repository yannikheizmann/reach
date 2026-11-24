#!/usr/bin/env python3
"""M007 §6.7 probe 8 (2026-11-20/21): the matrix-case k=1
firing lemma (Lemma I4) machine-exercised on two DESIGNED
families — and family W′, the first s < 0 second-order
departure, which REFUTES CONJECTURE H3 AS WRITTEN.

Pre-registered predictions below, all derived by hand before
the run.

FAMILIES (parameter t; all forms affine in (x, t) jointly =
θ-affine data, matrix perturbations present; box [−2,2]²):

Family W (the SILENT DIM DIP + vacuity-jump child firing):
  pair: A = x1 − t (σ+1), B = x1 − t (σ−1) — a PARALLEL
        persistent pair; the stratum {x1 = t} slides at
        velocity 1;
  M′ = {e ≥ 0} + box, e_t(x) = −x2 − 2 + (1+t)x1 − t.
  The boundary line ℓ_e has height t² − 2 at x1 = t (the
  bilinear t·x1 term composed with the moving stratum): the
  stratum ∩ M′ = [−2, t²−2] — a segment for t ≠ 0, the single
  wall point (0,−2) at t = 0. RIGID WALL-PINCH: ℓ_e's height
  at the MOVING stratum has zero first-order drift at t = 0,
  matched to the FIXED wall x2 = −2 (the (η) mechanism one
  level up, in its bilinear guise).

Family W′ (the ISOLATED-POINT wall + the H3 refutation):
  same pair; e_t(x) = −x2 − 2 + (1−t)x1 − t.
  Now the boundary height at x1 = t is −t² − 2: the stratum
  MISSES M′ by margin t² for t ≠ 0 (quadratic miss). The
  root margin s(t) = max over R_{M′} of min(x1−t, t−x1)
  = −|x1* − t| with the closest feasible x1* = t/(1−t):
  s(t) = −t²/(1−t) EXACTLY, both sides, silent in every
  direction — while dim R_M flips (None, 0, None) and M′
  stays clean (dim 2 at all probe t). H3's conclusion
  ("some direction w has s′₊(θ₀; w) ≠ 0") FAILS. H3's scope
  as registered has NO pair-proportionality exclusion, so
  this refutes H3 AS WRITTEN; the mechanism is the
  parallel-pair (persistent-stratum) degeneracy, and the
  NON-proportional case (H3′) remains open.

PRE-REGISTERED PREDICTIONS (hand-derived; t ∈
{−1/2, −1/4, 0, 1/4, 1/2}):

Family W:
  W0  frames ok (branch {x1 = t}; e-child {x1 = t, e = 0};
      wall-child {x1 = t, x2 = −2}) at all five t;
  W1  root margin s ≡ 0 (quiet root — stratum meets M′);
  W2  root dims (1, 1, 0, 1, 1) — a silent DIM DIP;
  W3  M′ dims (2,2,2,2,2) — clean throughout;
  W4  A-branch (k=1) margin t_A = t²/2:
      (1/8, 1/32, 0, 1/32, 1/8); SILENT: t_A(ε)/ε = ε/2
      (at ε=1/4: 1/8; at ε=1/2: 1/4 → 0);
  W5  A-branch dims (1, 1, 0, 1, 1);
  W6  e-child (stack {A, e}, k=0) margin: 2 at t=0 (the
      pinch entries e and x2+2 are EXACTLY VACUOUS there,
      dropped; kept positive constants give 2) vs t² near:
      (1/4, 1/16, 2, 1/16, 1/4) — the VACUITY JUMP: firing
      slope magnitudes |Δ|/|t| = (2−t²)/|t|: at |t|=1/4:
      31/4; at |t|=1/2: 7/2 (→ ∞);
  W7  e-child dims (0,0,0,0,0) — CONSTANT: the child fires
      while its own dim never moves (Lemma I4's jump mode);
  W8  wall-child (stack {A, x2+2}) margin: same jump
      (1/4, 1/16, 2, 1/16, 1/4) (e's value at (t,−2) is t²);
      dims (0,0,0,0,0).

Family W′:
  P0  frames ok at all five t;
  P1  root margin s = −t²/(1−t): (−1/6, −1/20, 0, −1/12,
      −1/2); closed form s·(1−t) = −t² checked at each t
      and at t = ±1/8 (s(1/8) = −1/56, s(−1/8) = −1/72);
  P1b BOTH-SIDED SILENCE (the H3 refutation): one-sided
      ratios s(t)/t: at 1/8: −1/7; at 1/4: −1/3; at −1/8:
      +1/9; at −1/4: +1/5 — magnitudes → 0 on both sides;
  P2  root dims (None, None, 0, None, None) — the
      isolated-point wall;
  P3  M′ dims (2,2,2,2,2) — clean throughout (H3 scope);
  P4  A-branch margin t_A = −t² (attained at the wall point
      x2 = −2): (−1/4, −1/16, 0, −1/16, −1/4) — silent;
  P4b silence ratios t_A(t)/t = −t at t ∈ {±1/4, ±1/2}:
      (−1/4, −1/2, 1/4, 1/2);
  P5  A-branch dims (None, None, 0, None, None);
  P6  e-child margin: 2 at t=0 (e and x2+2 exactly vacuous
      there) vs −t² near (the slice point leaves the box):
      (−1/4, −1/16, 2, −1/16, −1/4) — sign-flip-from-
      positive firing, slopes (2+t²)/|t|: at |t|=1/4: 33/4;
      at |t|=1/2: 9/2 (→ ∞);
  P7  e-child dims (None, None, 0, None, None) — a GENUINE
      dim flip AND firing (Lemma I4's sign-flip mode);
  P8  wall-child margin (−1/4, −1/16, 2, −1/16, −1/4) (e's
      value at (t,−2) is −t²); dims (None, None, 0, None,
      None).

Part C0 (margin-convention distinction, registered F2
  definition vs probe 7's node_margin implementation):
  The registered F2 margin is max over slice∩BOX of the
  min; probe 7's node_margin LP leaves the domain
  unconstrained (box slacks act only through the min).
  Sign-at-0 the two are ALWAYS equal (any point with
  min ≥ 0 is in the box, because the slacks are entries),
  so the three-way taxonomy is convention-independent; the
  VALUES differ only in the empty regime:
  C0a W′ branch at t ∈ {1/4, 1/2}: box-constrained
      (−1/16, −1/4) vs unconstrained (−1/32, −1/8) — the
      unconstrained maximizer w* = −2 − t²/2 lies OUTSIDE
      the box; both negative (sign agreement);
  C0b W branch at t ∈ {1/4, 1/2}: both conventions agree
      (1/32, 1/8) — the tent crossing w* = −2 + t²/2 lies
      INSIDE the box.
  Probe 7's own value checks are convention-robust: B1's
  −1/4 at t=−1/4 is attained on an interval meeting the box
  interior; part C used box-constrained LPs throughout;
  part D is k=0 evaluation.

PRE-USE CORRECTIONS (before the first run, caught by
first-hand re-derivation against probe 7's part-E row
pattern — the machine never saw the buggy versions):
  1. root_s v1 negated e's CONSTANT into a v-coefficient
     and appended to_cons box rows (a·x ≤ b) as ≥ rows
     without negating. Both fixed: direct rows, all four
     box rows with rhs −2.
  2. node_margin convention decided: probe 8's k ≥ 1
     margins use the REGISTERED box-constrained definition
     (box rows as domain constraints); k = 0 stays
     evaluation (probe 7 part-D convention; taxonomy-safe
     since slacks are entries). Part C0 registers the
     distinction.

(η)-SCOPE NOTE: the restricted forms here are NOT affine in
(w, t) — the bilinear t·x1 term composed with the moving
stratum yields exact t² terms — so remark (η)'s closed
formula (whose hypothesis is affine-in-(w,t) restricted
forms) does not apply verbatim; all values above are direct
computations. The (η) MECHANISM (rigid common-velocity
pinch ⟹ second-order gap ⟹ silent margin) is exactly what
both families instantiate, one level up at the pair.

Interpretation (to be registered after the run):
  - W′ refutes H3 AS WRITTEN and resolves the H3(d) open
    item (first s < 0 second-order departure — both-sided,
    via the rigid quadratic miss of a parallel pair).
    H3′ (non-proportional pairs) stays open.
  - Both families confirm Lemma I4 (k=1 firing, matrix
    case, d=2): a silent k=1 dim flip forces a child
    firing — vacuity-jump mode (W, child dim CONSTANT) or
    sign-flip mode (W′, child dim flips).
  - Per-level completeness SURVIVES both families: the
    firing lives at depth 2, not the root.

Output preserved in m007_sidefree_probe8-output.txt.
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


P7 = _load("m007p7", os.path.join(HERE, "m007_sidefree_probe7.py"))

check = P7.check
lp_max = P7.lp_max
restrict = P7.restrict
frame_ok = P7.frame_ok
node_margin_unc = P7.node_margin   # probe 7's unconstrained variant
dim_of = P7.dim_of
BOX2 = P7.M.box_entries(2)

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
ZB = [(F(0), F(1))]


# ---- the families -------------------------------------------------------

def e_form(sign, t):
    """e_t(x) = −x2 − 2 + (1 + sign·t)x1 − t (sign=+1: W,
    sign=−1: W′)."""
    return (F(1) + sign * t, F(-1), F(-2) - t)


def a_form(t):
    return (F(1), F(0), F(-t))


def root_s(sign, t):
    """s = max over R_{M′}(t) of min(x1−t, t−x1). LP over
    (x1, x2, v); box rows as domain constraints (rhs −2)."""
    e = e_form(sign, t)
    cons = [
        ((F(1), F(0), F(-1)), t),        # x1 − t ≥ v
        ((F(-1), F(0), F(-1)), -t),      # t − x1 ≥ v
        ((e[0], e[1], F(0)), -e[2]),     # e ≥ 0
        ((F(1), F(0), F(0)), F(-2)),     # x1 ≥ −2
        ((F(-1), F(0), F(0)), F(-2)),    # x1 ≤ 2
        ((F(0), F(1), F(0)), F(-2)),     # x2 ≥ −2
        ((F(0), F(-1), F(0)), F(-2)),     # x2 ≤ 2
    ]
    return lp_max((F(0), F(0), F(1)), cons)


def root_entries(sign, t):
    return [("A", a_form(t), F(1)), ("B", a_form(t), F(-1)),
            ("e", e_form(sign, t), F(1))] + BOX2


def mp_entries(sign, t):
    return [("e", e_form(sign, t), F(1))] + BOX2


def branch_dim_entries(sign, t):
    return [("g", a_form(t), F(1)), ("g", a_form(t), F(-1)),
            ("e", e_form(sign, t), F(1)),
            ("B", a_form(t), F(-1))] + BOX2


def branch_margin_entries(sign, t):
    return [("e", e_form(sign, t), F(1)),
            ("B", a_form(t), F(-1))] + BOX2


def echild_point(sign, t):
    """The 0-d slice {x1 = t, e_t = 0}: x2 = sign·t² − 2."""
    return (t, sign * t * t - F(2))


# [Pre-use correction 3, from the probe-8 run: the dim entry
# lists must include ALL the node's entries (probe 7's sysD
# pattern), not just the stack ± box. The first version
# omitted e and B from the child dim lists; omitting B is
# harmless exactly because −(x1−t) ≥ 0 is implied by the stack
# pair, but omitting e materially ENLARGES the W′ wall-child
# region ({(t,−2)} instead of empty at t ≠ 0) — the machine
# caught it (P9 FAIL); the pre-registered PREDICTION was
# correct.]


def echild_dim_entries(sign, t):
    e = e_form(sign, t)
    return [("g", a_form(t), F(1)), ("g", a_form(t), F(-1)),
            ("e", e, F(1)), ("e", e, F(-1)),
            ("B", a_form(t), F(-1))] + BOX2


def wallchild_point(t):
    return (t, F(-2))


def wallchild_dim_entries(sign, t):
    w = (F(0), F(1), F(2))   # x2 + 2
    return [("g", a_form(t), F(1)), ("g", a_form(t), F(-1)),
            ("w", w, F(1)), ("w", w, F(-1)),
            ("e", e_form(sign, t), F(1)),
            ("B", a_form(t), F(-1))] + BOX2


def frames_ok(sign, t):
    p = echild_point(sign, t)
    wp = wallchild_point(t)
    return (frame_ok([a_form(t)], (t, F(0)), ZB)
            and frame_ok([a_form(t), e_form(sign, t)], p, [])
            and frame_ok([a_form(t), (F(0), F(1), F(2))], wp, []))


# ---- registered F2 margin (box-constrained) ----------------------------

def node_margin_box(entries, x0, Z):
    """Registered F2 margin: max over slice∩BOX of min over
    non-vacuous σ-signed entries (value-based vacuity).
    k ≥ 1: box rows as DOMAIN constraints. k = 0: evaluation
    at the point (probe 7 part-D convention; taxonomy-safe:
    slacks are entries, so an out-of-box point keeps a
    negative σ-slack in the min)."""
    k = len(Z)
    d = len(x0)
    nv = []
    for (fid, form, sg) in entries:
        grad, const = restrict(form, x0, Z)
        if any(g != 0 for g in grad) or const != 0:
            nv.append((fid, sg, grad, const))
    if not nv:
        return None
    cons = []
    for (fid, sg, grad, const) in nv:
        coef = tuple(sg * g for g in grad) + (F(-1),)
        cons.append((coef, -sg * const))
    if k >= 1:
        for j in range(d):
            rowp = tuple(Z[i][j] for i in range(k)) + (F(0),)
            cons.append((rowp, F(-2) - x0[j]))       # x_j ≥ −2
            rown = tuple(-Z[i][j] for i in range(k)) + (F(0),)
            cons.append((rown, x0[j] - F(2)))        # x_j ≤ 2
    obj = tuple([F(0)] * k) + (F(1),)
    return lp_max(obj, cons)


# ---- the parts ----------------------------------------------------------

def run_family(sign, tag, s_tab, dim_tab, bm_tab, cm_tab,
               cdim_tab, wm_tab, wdim_tab, fails):
    for t in TS:
        fails = check(f"{tag}0 t={t}: frames", frames_ok(sign, t),
                      fails)
        s = root_s(sign, t)
        fails = check(f"{tag}1 t={t}: s = {s} (want {s_tab[t]})",
                      s == s_tab[t], fails)
        fails = check(f"{tag}2 t={t}: root dim "
                      f"(want {dim_tab[t]})",
                      dim_of(root_entries(sign, t), 2) == dim_tab[t],
                      fails)
        fails = check(f"{tag}3 t={t}: M′ dim 2",
                      dim_of(mp_entries(sign, t), 2) == 2, fails)
        bm = node_margin_box(branch_margin_entries(sign, t),
                             (t, F(0)), ZB)
        fails = check(f"{tag}4 t={t}: branch margin {bm} "
                      f"(want {bm_tab[t]})",
                      bm == bm_tab[t], fails)
        fails = check(f"{tag}5 t={t}: branch dim "
                      f"(want {dim_tab[t]})",
                      dim_of(branch_dim_entries(sign, t), 2)
                      == dim_tab[t], fails)
        p = echild_point(sign, t)
        cm = node_margin_box(branch_margin_entries(sign, t), p, [])
        fails = check(f"{tag}6 t={t}: e-child margin {cm} "
                      f"(want {cm_tab[t]})",
                      cm == cm_tab[t], fails)
        fails = check(f"{tag}7 t={t}: e-child dim "
                      f"(want {cdim_tab[t]})",
                      dim_of(echild_dim_entries(sign, t), 2)
                      == cdim_tab[t], fails)
        wp = wallchild_point(t)
        wm = node_margin_box(branch_margin_entries(sign, t), wp, [])
        fails = check(f"{tag}8 t={t}: wall-child margin {wm} "
                      f"(want {wm_tab[t]})",
                      wm == wm_tab[t], fails)
        fails = check(f"{tag}9 t={t}: wall-child dim "
                      f"(want {wdim_tab[t]})",
                      dim_of(wallchild_dim_entries(sign, t), 2)
                      == wdim_tab[t], fails)
    return fails


def part_W(fails):
    print("Family W (silent dim dip + vacuity-jump child)")
    s_tab = {t: F(0) for t in TS}
    dim_tab = {F(-1, 2): 1, F(-1, 4): 1, F(0): 0,
               F(1, 4): 1, F(1, 2): 1}
    zero_tab = {t: 0 for t in TS}
    bm_tab = {F(-1, 2): F(1, 8), F(-1, 4): F(1, 32), F(0): F(0),
              F(1, 4): F(1, 32), F(1, 2): F(1, 8)}
    cm_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(2),
              F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    fails = run_family(F(1), "W", s_tab, dim_tab, bm_tab, cm_tab,
                       zero_tab, cm_tab, zero_tab, fails)
    # W4b: silence ratios t_A(ε)/ε = ε/2
    for eps in (F(1, 4), F(1, 2)):
        r = node_margin_box(branch_margin_entries(F(1), eps),
                            (eps, F(0)), ZB) / eps
        fails = check(f"W4b ε={eps}: ratio {r} (want {eps / 2})",
                      r == eps / 2, fails)
    # W6: firing slopes (2 − t²)/|t| at the e-child
    m0 = node_margin_box(branch_margin_entries(F(1), F(0)),
                         echild_point(F(1), F(0)), [])
    for tt, want in ((F(1, 4), F(31, 4)), (F(1, 2), F(7, 2))):
        me = node_margin_box(branch_margin_entries(F(1), tt),
                             echild_point(F(1), tt), [])
        sl = (m0 - me) / tt
        fails = check(f"W6 slope |t|={tt}: {sl} (want {want})",
                      sl == want, fails)
    return fails


def part_P(fails):
    print("Family W′ (isolated point + the H3 refutation)")
    s_tab = {F(-1, 2): F(-1, 6), F(-1, 4): F(-1, 20), F(0): F(0),
             F(1, 4): F(-1, 12), F(1, 2): F(-1, 2)}
    dim_tab = {F(-1, 2): None, F(-1, 4): None, F(0): 0,
               F(1, 4): None, F(1, 2): None}
    bm_tab = {F(-1, 2): F(-1, 4), F(-1, 4): F(-1, 16), F(0): F(0),
              F(1, 4): F(-1, 16), F(1, 2): F(-1, 4)}
    cm_tab = {F(-1, 2): F(-1, 4), F(-1, 4): F(-1, 16), F(0): F(2),
              F(1, 4): F(-1, 16), F(1, 2): F(-1, 4)}
    fails = run_family(F(-1), "P", s_tab, dim_tab, bm_tab, cm_tab,
                       dim_tab, cm_tab, dim_tab, fails)
    # P1: closed form s·(1−t) = −t² at the five t and ±1/8
    for t in TS + (F(1, 8), F(-1, 8)):
        s = root_s(F(-1), t)
        fails = check(f"P1 t={t}: closed form s(1−t) = −t² "
                      f"[s = {s}]",
                      s * (F(1) - t) == -t * t, fails)
    # P1b: both-sided silence — one-sided ratios s(t)/t
    for tt, want in ((F(1, 8), F(-1, 7)), (F(1, 4), F(-1, 3)),
                     (F(-1, 8), F(1, 9)), (F(-1, 4), F(1, 5))):
        r = root_s(F(-1), tt) / tt
        fails = check(f"P1b t={tt}: ratio {r} (want {want})",
                      r == want, fails)
    # P4b: silence ratios t_A(t)/t = −t
    for tt, want in ((F(1, 4), F(-1, 4)), (F(1, 2), F(-1, 2)),
                     (F(-1, 4), F(1, 4)), (F(-1, 2), F(1, 2))):
        r = node_margin_box(branch_margin_entries(F(-1), tt),
                            (tt, F(0)), ZB) / tt
        fails = check(f"P4b t={tt}: ratio {r} (want {want})",
                      r == want, fails)
    # P6: firing slopes (2 + t²)/|t| at the e-child
    m0 = node_margin_box(branch_margin_entries(F(-1), F(0)),
                         echild_point(F(-1), F(0)), [])
    for tt, want in ((F(1, 4), F(33, 4)), (F(1, 2), F(9, 2))):
        me = node_margin_box(branch_margin_entries(F(-1), tt),
                             echild_point(F(-1), tt), [])
        sl = (m0 - me) / tt
        fails = check(f"P6 slope |t|={tt}: {sl} (want {want})",
                      sl == want, fails)
    return fails


def part_C0(fails):
    print("Part C0: F2-margin convention distinction "
          "(box-constrained vs probe 7's unconstrained)")
    # C0a: W′ branch — values differ in the empty regime
    for tt, want_box, want_unc in (
            (F(1, 4), F(-1, 16), F(-1, 32)),
            (F(1, 2), F(-1, 4), F(-1, 8))):
        mb = node_margin_box(branch_margin_entries(F(-1), tt),
                             (tt, F(0)), ZB)
        mu = node_margin_unc(branch_margin_entries(F(-1), tt),
                             (tt, F(0)), ZB)
        fails = check(
            f"C0a t={tt}: box {mb} vs unc {mu} "
            f"(want {want_box} / {want_unc}; both < 0)",
            mb == want_box and mu == want_unc
            and mb < 0 and mu < 0, fails)
    # C0b: W branch — both conventions agree (crossing in-box)
    for tt, want in ((F(1, 4), F(1, 32)), (F(1, 2), F(1, 8))):
        mb = node_margin_box(branch_margin_entries(F(1), tt),
                             (tt, F(0)), ZB)
        mu = node_margin_unc(branch_margin_entries(F(1), tt),
                             (tt, F(0)), ZB)
        fails = check(
            f"C0b t={tt}: box = unc = {mb} (want {want})",
            mb == mu == want, fails)
    return fails


def main():
    print("M007 §6.7 probe 8: the k=1 firing-lemma families "
          "W and W′ (pre-registered predictions in the module "
          "docstring)")
    fails = []
    fails = part_W(fails)
    fails = part_P(fails)
    fails = part_C0(fails)
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
