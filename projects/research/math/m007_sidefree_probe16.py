#!/usr/bin/env python3
"""M007 §6.7 probe 16 (2026-11-22): the d = 3 (β) — the FIRST
d ≥ 3 machine specimens (the (λ5) d ≥ 3 scope; the (λ13)
pre-registration).

CONTEXT. (λ12c) closed the FULL d = 2 (λ5); the residue is
d ≥ 3 only. The d = 3 locus-shape dichotomy (the (λ8a)
lift, hand): L = argmax over R_{M′}(θ₀) of min(σ_aA⁰, σ_bB⁰)
is CONVEX (concave min over a convex region); L ⊆ the union
of the two zero PLANES; a convex set meeting both planes'
exclusive parts would have interior points with both
entries > 0 (min > 0, contradiction), so L lies in ONE
plane or in the intersection LINE; dim 3 is impossible
(interior witnesses ⟹ s(θ₀) > 0). Shapes: 2-FACE (the
plane supports the region along L — the riding case),
SEGMENT (a thin riding face-piece, or on the dihedral line
with end-clamps), POINT (line clamped/tangent, in-plane
isolated, or a region vertex). The pair at d = 3
intersects in a LINE (generically): the d=2 "apex point"
becomes the APEX LINE; the d=2 corner/tangency analyses
lift along it.

FAMILY P3 (the PRODUCT baseline: Z′ × free line — the
first question the d=3 scope must answer: does the d=2
firing machinery carry, at what depth, with which dims?):
  region {x₁ ≥ t, x₃ ≥ t} ∩ box[−2,2]³; x₂ FREE;
  A = (1−t)·x₃ − t, B = (1−t)·x₁ − t, σ_a = σ_b = −1;
  walls F: x₃ ≥ t, G: x₁ ≥ t (σ +1).
  P3-1 s(t) = t² EXACTLY (Z′'s law verbatim; the x₂
       direction never enters the values): (1/4, 1/16, 0,
       1/16, 1/4) — the (β) at d = 3 REAL (product type),
       silent-positive both sides.
  P3-2 root dims (3, 3, 1, 3, 3): the dip is to 1, not 0
       — at θ₀ R_M is the APEX LINE {x₁ = x₃ = 0} ×
       x₂ ∈ [−2,2]: the d=3 stratum structure.
  P3-3 M′ dims (3,3,3,3,3) — clean; the pair's zero-plane
       cross product ∇A × ∇B = (0, (1−t)², 0) ≠ 0.
  P3-4 branch_A (slice {A = 0}: x₀ = (t, 0, t/(1−t)),
       Z = [(1,0,0), (0,1,0)] — a 2-dim slice): dims
       (2, 2, 1, 2, 2): the SILENT 2→1 dim flip (I4's
       d=2 analog does NOT apply verbatim — the flip is
       one dimension higher); margins = min(t²/(2−t),
       t²/(1−t)) = t²/(2−t): (1/10, 1/36, 0, 1/28, 1/6)
       — Z′'s R6 table verbatim (the F-const t²/(1−t)
       never binds; vacuous at t = 0, dropped).
  P3-5 the child (pin B: the APEX LINE node: x₀ =
       (t/(1−t), 0, t/(1−t)), Z = [(0,1,0)]): dims
       (1,1,1,1,1) CONSTANT (no dim flip at the firing
       node); margins = max over the line of min(F-val =
       G-val = t²/(1−t), box) = t²/(1−t) near vs 2 at
       t = 0 (F, G both VACUOUS there, dropped: box-only,
       attained at x₂ = 0): (1/6, 1/20, 2, 1/12, 1/2) —
       Z′'s R9 table verbatim: THE DOUBLE-VACUITY JUMP,
       slopes 39/5 and 23/3 at ±1/4 → ∞: THE WALK FIRES AT
       DEPTH 2 — the SAME depth as d = 2 (the free
       direction never needs pinning: the jump happens AT
       the line node).
  P3-6 census: F, G vacuous on the child line at t = 0;
       kept at t = 1/4 (values 1/12).

FAMILY C3 (GENUINE d = 3: all three coordinates engaged —
  B depends on x₂; the dihedral-line locus with a
  crossing wall):
  region {x₁ ≥ t, x₃ ≥ t, x₂ ≥ 0} ∩ box; A = (1−t)x₃ − t,
  B = (1−t)x₁ + t·x₂ − t, σ_a = σ_b = −1; walls F: x₃ ≥ t,
  G₁: x₁ ≥ t, G₂: x₂ ≥ 0.
  C3-1 s(t) = t² EXACTLY both sides: −A ≤ t² on x₃ ≥ t
       (caps the min); −B = t − (1−t)x₁ − t·x₂ ≤ t² −
       t·x₂ on x₁ ≥ t; attained at (t, 0, t): (1/4, 1/16,
       0, 1/16, 1/4) — a GENUINE d = 3 silent-positive
       (β) (the x₂-coupling is load-bearing in B's motion).
  C3-2 root dims (3, 3, 1, 3, 3): at θ₀ the locus is the
       SEGMENT {x₁ = x₃ = 0} × x₂ ∈ [0, 2] (the apex line
       clamped by the crossing wall G₂ at one end, the box
       at the other) — the d=3 dihedral-edge locus shape.
  C3-3 M′ dims 3 throughout (clean); ∇A × ∇B =
       (−t(1−t), (1−t)², 0) ≠ 0.
  C3-4 branch_A (slice x₃ = t/(1−t), 2-dim): dims (2, 2,
       1, 2, 2) — the silent 2→1 flip; margins [(p16-3)
       corrected per-side law]: UP side (t > 0): the
       THREE-WAY tent: max over (x₁, x₂) of min(−B, x₁−t,
       x₂) at the triple crossing −B = x₁−t = x₂ = t²/2
       (interior), min with the F-const t²/(1−t): margin =
       t²/2: (0, 1/32, 1/8) at (0, 1/4, 1/2) — a NEW
       d=3-SPECIFIC coefficient (the three-affine tent:
       the d=2 tents were two-way): SILENT. DOWN side
       (t < 0): −B's x₂-coefficient (−t) flips POSITIVE:
       −B increases in x₂ ⟹ x₂ runs to the box cap 2; the
       tent is TWO-WAY (crossing x₁ = 0, value −t ≥ 1/4),
       the F-const t²/(1−t) BINDS: margin = t²/(1−t):
       (1/6, 1/20) at (−1/2, −1/4). SILENT both sides.
  C3-5 the child (pin B: the apex-line node {x₃ =
       t/(1−t), (1−t)x₁ + t x₂ = t}; x₀ = (t+t², t²,
       t/(1−t)), Z = [(t, t−1, 0)]): dims (1,1,1,1,1)
       constant; margins: t > 0: max_w min(G₁ = t²+tw
       increasing, G₂ = x₂ decreasing, box) = t² at
       w = 0, then min with F: margin = t²; t < 0: the
       G₁/G₂/box tent peaks at 3/8-scale, F =
       t²/(1−t) BINDS: margin = t²/(1−t); t = 0: F and G₁
       VACUOUS (x₃ ≡ 0, x₁ ≡ 0 on the line), G₂ = x₂
       live: box-only-ish margin = max min(x₂, 2−x₂) = 1:
       (1/6, 1/20, 1, 1/16, 1/4) — the DOUBLE-VACUITY JUMP
       (F, G₁) with G₂ live: slopes at ±1/4: 19/5 and
       15/4 → ∞: FIRES AT DEPTH 2.
  C3-6 census: F, G₁ vacuous on the child line at t = 0
       (G₂ kept, value 0 at x₀ but not identically 0 on
       the line); at t = 1/4 all kept (F = 1/12, G₁ =
       1/16, G₂ = 1/16).

CONSEQUENCE (if the run confirms): the (β) is REAL at
d = 3 (product AND genuine specimens, s = t² both) and
HARMLESS at depth 2 — the d=2 firing machinery (silent
branch dim flips + the vacuity-jump child) carries to d=3
with dims lifted by one; the genuinely new phenomena: the
2→1 silent branch flips (one dimension above I4's proved
d=2 case) and the three-way tent coefficient t²/2.

Output preserved in m007_sidefree_probe16-output.txt.

CORRECTIONS (run-1 FAILED, 25 checks, before run-2):
(p16-1) [code-side, the (p14-1) class]: the child-node
frame/dim checks stacked ONLY B — but the child sits inside
branch_A's slice: the stack is [A, B] (frame_ok requires
len(Z) = d − #stack = 1); 20 checks failed on this wiring;
every margin/table law that did not depend on the wiring
PASSED on run-1 (all s values, root dims, M′ dims, crosses,
branch frames/dims/margins, and the child MARGINS). Fixed:
frame_ok([Af, Bf], x0B, ZB) and dim_of with both pinned.
(p16-2) [prediction transcription slip]: the P3-5b slope
table paired the two t values in REVERSE — at t = 1/4 the
child margin is 1/12 ⟹ slope 23/3, at t = −1/4 it is
1/20 ⟹ slope 39/5 (Z′'s R9b table: (11/3, 39/5, 23/3, 3)
at (−1/2, −1/4, 1/4, 1/2) — the margins were correct, the
slope pairing was not). 2 checks failed. C3's slope pairing
was correct.
(p16-3) [GENUINE prediction error, run-2, the (p12-2) class]:
the C3 branch_A margin law t²/2 holds only on the UP side
(t > 0). At t < 0 the x₂-coefficient of −B (= −t) is
POSITIVE: −B INCREASES in x₂, so x₂ runs to the box cap 2
and the tent is TWO-WAY (−B vs G₁ = x₁ − t, at x₂ = 2:
crossing x₁ = 0, value −t ≥ 1/4), which EXCEEDS the
constant F = t²/(1−t): the F-const BINDS: down-side
margin = t²/(1−t): (1/6, 1/20). The corrected table:
(1/6, 1/20, 0, 1/32, 1/8). Lesson recorded: check the tent
TOPOLOGY per sign — a coefficient sign flip changes which
entries bind. Run-2 preserved at
m007_sidefree_probe16-run2-FAILED.txt.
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

check = P8.check
lp_max = P8.P7.lp_max
frame_ok = P8.frame_ok
dim_of = P8.dim_of
node_margin_box = P8.node_margin_box

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

# box [−2,2]³ entries (fid, form, σ) — the generic builder
BOX3 = P8.P7.M.box_entries(3)


def vac(form, x0, Z):
    grad, const = P8.P7.restrict(form, x0, Z)
    return all(g == 0 for g in grad) and const == 0


def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def root_s3(rowA, rowB, wall_rows):
    """s = max over walls ∩ box of min(σA, σB); 4-var LP
    (x1, x2, x3, v)."""
    cons = [rowA, rowB] + wall_rows + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def cross3(gA, gB):
    return (gA[1] * gB[2] - gA[2] * gB[1],
            gA[2] * gB[0] - gA[0] * gB[2],
            gA[0] * gB[1] - gA[1] * gB[0])


def part_P3(fails):
    print("Family P3 (product Z' x line: the d=3 baseline)")
    s_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    rdim_tab = {F(-1, 2): 3, F(-1, 4): 3, F(0): 1,
                F(1, 4): 3, F(1, 2): 3}
    ba_tab = {F(-1, 2): F(1, 10), F(-1, 4): F(1, 36), F(0): F(0),
              F(1, 4): F(1, 28), F(1, 2): F(1, 6)}
    cb_tab = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 20), F(0): F(2),
              F(1, 4): F(1, 12), F(1, 2): F(1, 2)}
    for t in TS:
        Af = (F(0), F(0), F(1) - t, -t)
        Bf = (F(1) - t, F(0), F(0), -t)
        Ff = (F(0), F(0), F(1), -t)
        Gf = (F(1), F(0), F(0), -t)
        # root s: rows for −A ≥ v, −B ≥ v; walls x3 ≥ t, x1 ≥ t
        rowA = ((F(0), F(0), t - F(1), F(-1)), -t)
        rowB = ((t - F(1), F(0), F(0), F(-1)), -t)
        walls = [((F(0), F(0), F(1), F(0)), t),
                 ((F(1), F(0), F(0), F(0)), t)]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"P3-1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        entries = ([("A", Af, F(-1)), ("B", Bf, F(-1)),
                    ("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3)
        fails = check(f"P3-2 t={t}: root dim (want {rdim_tab[t]})",
                     dim_of(entries, 3) == rdim_tab[t], fails)
        mp = dim_of([("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3, 3)
        fails = check(f"P3-3 t={t}: M' dim (want 3)", mp == 3,
                     fails)
        cp = cross3(Af[:3], Bf[:3])
        fails = check(f"P3-3 t={t}: cross {cp} ≠ 0",
                     any(c != 0 for c in cp), fails)
        # branch_A: slice {A = 0}
        x0A = (t, F(0), t / (F(1) - t))
        ZA = ((F(1), F(0), F(0)), (F(0), F(1), F(0)))
        fails = check(f"P3-4 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        entA = ([("P", Bf, F(-1)), ("F", Ff, F(1)),
                 ("G", Gf, F(1))] + BOX3)
        dA = dim_of([("g", Af, F(1)), ("g", Af, F(-1))] + entA, 3)
        fails = check(f"P3-4 t={t}: branch_A dim (want "
                     f"{2 if t != 0 else 1})", dA == (2 if t != 0 else 1),
                     fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"P3-4 t={t}: branch_A margin {mA} "
                     f"(want {ba_tab[t]})", mA == ba_tab[t], fails)
        # child: pin B — the apex LINE node (stack = [A, B])
        x0B = (t / (F(1) - t), F(0), t / (F(1) - t))
        ZB = ((F(0), F(1), F(0)),)
        fails = check(f"P3-5 t={t}: child frame",
                     frame_ok([Af, Bf], x0B, ZB), fails)
        entB = [("F", Ff, F(1)), ("G", Gf, F(1))] + BOX3
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))]
                    + entB, 3)
        fails = check(f"P3-5 t={t}: child dim (want 1)", dB == 1,
                     fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"P3-5 t={t}: child margin {mB} "
                     f"(want {cb_tab[t]})", mB == cb_tab[t], fails)
    for t, want in ((F(1, 4), F(23, 3)), (F(-1, 4), F(39, 5))):
        Bf = (F(1) - t, F(0), F(0), -t)
        m = node_margin_box([("F", (F(0), F(0), F(1), -t), F(1)),
                             ("G", (F(1), F(0), F(0), -t), F(1))]
                            + BOX3,
                            (t / (F(1) - t), F(0),
                             t / (F(1) - t)), ((F(0), F(1), F(0)),))
        fails = check(f"P3-5b t={t}: slope {(F(2) - m) / abs(t)} "
                     f"(want {want})",
                     (F(2) - m) / abs(t) == want, fails)
    # census: F, G vacuous on the child line at t=0; kept at 1/4
    fails = check("P3-6 t=0: F, G vacuous on child line",
                 vac((F(0), F(0), F(1), F(0)),
                        (F(0), F(0), F(0)), ((F(0), F(1), F(0)),))
                 and vac((F(1), F(0), F(0), F(0)),
                            (F(0), F(0), F(0)),
                            ((F(0), F(1), F(0)),)), fails)
    t = F(1, 4)
    fails = check("P3-6 t=1/4: F kept (val 1/12)",
                 not vac((F(0), F(0), F(1), -t),
                            (t / (F(1) - t), F(0),
                             t / (F(1) - t)),
                            ((F(0), F(1), F(0)),)), fails)
    return fails


def part_C3(fails):
    print("Family C3 (genuine d=3: B couples x2)")
    s_tab = {F(-1, 2): F(1, 4), F(-1, 4): F(1, 16), F(0): F(0),
             F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    rdim_tab = {F(-1, 2): 3, F(-1, 4): 3, F(0): 1,
                F(1, 4): 3, F(1, 2): 3}
    ba_tab = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 20), F(0): F(0),
              F(1, 4): F(1, 32), F(1, 2): F(1, 8)}
    cb_tab = {F(-1, 2): F(1, 6), F(-1, 4): F(1, 20), F(0): F(1),
              F(1, 4): F(1, 16), F(1, 2): F(1, 4)}
    for t in TS:
        Af = (F(0), F(0), F(1) - t, -t)
        Bf = (F(1) - t, t, F(0), -t)
        Ff = (F(0), F(0), F(1), -t)      # x3 >= t
        G1f = (F(1), F(0), F(0), -t)     # x1 >= t
        G2f = (F(0), F(1), F(0), F(0))  # x2 >= 0
        rowA = ((F(0), F(0), t - F(1), F(-1)), -t)
        rowB = ((t - F(1), -t, F(0), F(-1)), -t)
        walls = [((F(1), F(0), F(0), F(0)), t),
                 ((F(0), F(1), F(0), F(0)), F(0)),
                 ((F(0), F(0), F(1), F(0)), t)]
        s = root_s3(rowA, rowB, walls)
        fails = check(f"C3-1 t={t}: s = {s} (want {s_tab[t]})",
                     s == s_tab[t], fails)
        entries = ([("A", Af, F(-1)), ("B", Bf, F(-1)),
                    ("F", Ff, F(1)), ("G1", G1f, F(1)),
                    ("G2", G2f, F(1))] + BOX3)
        fails = check(f"C3-2 t={t}: root dim (want {rdim_tab[t]})",
                     dim_of(entries, 3) == rdim_tab[t], fails)
        mp = dim_of([("F", Ff, F(1)), ("G1", G1f, F(1)),
                     ("G2", G2f, F(1))] + BOX3, 3)
        fails = check(f"C3-3 t={t}: M' dim (want 3)", mp == 3,
                     fails)
        cp = cross3(Af[:3], Bf[:3])
        fails = check(f"C3-3 t={t}: cross {cp} ≠ 0",
                     any(c != 0 for c in cp), fails)
        # branch_A: slice {A = 0}: x3 = t/(1−t)
        x0A = (t, F(0), t / (F(1) - t))
        ZA = ((F(1), F(0), F(0)), (F(0), F(1), F(0)))
        fails = check(f"C3-4 t={t}: branch_A frame",
                     frame_ok([Af], x0A, ZA), fails)
        entA = ([("P", Bf, F(-1)), ("F", Ff, F(1)),
                 ("G1", G1f, F(1)), ("G2", G2f, F(1))] + BOX3)
        dA = dim_of([("g", Af, F(1)), ("g", Af, F(-1))] + entA, 3)
        fails = check(f"C3-4 t={t}: branch_A dim (want "
                     f"{2 if t != 0 else 1})",
                     dA == (2 if t != 0 else 1), fails)
        mA = node_margin_box(entA, x0A, ZA)
        fails = check(f"C3-4 t={t}: branch_A margin {mA} "
                     f"(want {ba_tab[t]})", mA == ba_tab[t], fails)
        # child: pin B — the apex-line node (stack = [A, B])
        x0B = (t + t * t, t * t, t / (F(1) - t))
        ZB = ((t, t - F(1), F(0)),)
        fails = check(f"C3-5 t={t}: child frame",
                     frame_ok([Af, Bf], x0B, ZB), fails)
        entB = ([("F", Ff, F(1)), ("G1", G1f, F(1)),
                 ("G2", G2f, F(1))] + BOX3)
        dB = dim_of([("gA", Af, F(1)), ("gA", Af, F(-1)),
                     ("gB", Bf, F(1)), ("gB", Bf, F(-1))]
                    + entB, 3)
        fails = check(f"C3-5 t={t}: child dim (want 1)", dB == 1,
                     fails)
        mB = node_margin_box(entB, x0B, ZB)
        fails = check(f"C3-5 t={t}: child margin {mB} "
                     f"(want {cb_tab[t]})", mB == cb_tab[t], fails)
    for t, want in ((F(1, 4), F(15, 4)), (F(-1, 4), F(19, 5))):
        Af = (F(0), F(0), F(1) - t, -t)
        Bf = (F(1) - t, t, F(0), -t)
        x0B = (t + t * t, t * t, t / (F(1) - t))
        ZB = ((t, t - F(1), F(0)),)
        m = node_margin_box([("F", (F(0), F(0), F(1), -t), F(1)),
                             ("G1", (F(1), F(0), F(0), -t), F(1)),
                             ("G2", (F(0), F(1), F(0), F(0),),
                              F(1))] + BOX3, x0B, ZB)
        fails = check(f"C3-5b t={t}: slope {(F(1) - m) / abs(t)} "
                     f"(want {want})",
                     (F(1) - m) / abs(t) == want, fails)
    # census at t = 0: F, G1 vacuous on the child line; G2 kept
    fails = check("C3-6 t=0: F, G1 vacuous on child line",
                 vac((F(0), F(0), F(1), F(0)),
                        (F(0), F(0), F(0)),
                        ((F(0), F(-1), F(0)),))
                 and vac((F(1), F(0), F(0), F(0)),
                            (F(0), F(0), F(0)),
                            ((F(0), F(-1), F(0)),)), fails)
    fails = check("C3-6 t=0: G2 KEPT on child line",
                 not vac((F(0), F(1), F(0), F(0)),
                            (F(0), F(0), F(0)),
                            ((F(0), F(-1), F(0)),)), fails)
    return fails


def main():
    print("M007 §6.7 probe 16: the d = 3 (β) — families P3, C3")
    print("(pre-registered predictions in the docstring)")
    fails = []
    fails = part_P3(fails)
    fails = part_C3(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
