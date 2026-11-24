"""M007 §6.7 probe 44 — THEOREM F: the box max-min CENSUS
lemma ((λ43): the (iii) both-coupled case CLOSED); design
draft M007-probe44-design-draft.md (twice-handed BEFORE any
registered machine run; the pass-2 Fraction-arithmetic
assist cross-checked ALL tables pre-draft — recorded in the
draft's pass log as at (λ40); the second-hand launch
ses_e0d9f4927ffexrLnnnrgiXt1gz completed SILENTLY with no
text — the SIXTEENTH launch failure, the FIFTH consecutive
completed-empty mode; per the binding discipline no retry,
the main-agent fallback IS the second hand).

THE LEMMA (twice-hand: the epigraph-LP vertex census + the
exchange/ridge argument, all degenerate configurations
covered): for affine f, g on the box B = [−2,2]²,
  max_B min(f,g) = max V,
V = {min(f(c),g(c)): the 4 corners} ∪ {f(p): p ∈ {f=g} ∩
∂B}. The naive crossing-line lemma is the ridge-dominance
special case — FALSE in general (the CEx counterexample:
true margin 4 at the corner (−2,2) > the crossing max 3);
the census is the exact repair. The CHART ridge: A·w +
B·x₂ = C with A = −(1+(α+b′)t), B = (c₂−d₂)t, C =
−t(a+kβt); the four geometries: tilted (A≠0≠B), vertical
(B=0 ⟺ c₂=d₂, w* = C/A), horizontal (A=0 ⟺ 1+(α+b′)t=0,
x₂* = C/B), none (A=B=0: f−g ≡ const: the corners alone).
The census is the MASTER law: the (i)/(ii) balance points
are the dominant ridge endpoints; the up-side far-corner
laws are corner-dominance.

PRE-REGISTERED PREDICTIONS (the twice-hand tables; grid
(−1/2, −1/4, 1/4, 1/2)):
  The census REPRODUCES the frozen probe-43 margins:
  X1 (5/16, 3/32, 9/16, 5/4); X2 (1/16, 1/96, 9/16, 5/4);
  X3 (0, 0, 9/16, 5/4); X4 (1/3, 1/10, 9/16, 5/4);
  X5 (1/2, 1/8, 1/8, 1/2); X6 = X7 (13/16, 41/96, 17/16,
  3/2); D18 (1/16, 1/96, 9/16, 5/4); D23 (0, 0, 9/16, 5/4).
  The NEW both-coupled tables:
  BC1 (−1,−1,1,−1,1,1,1) — vertical ridge: (17/16, 49/96,
    17/16, 9/4): ridge-dominated down, corner-dominated up;
    at t=1/2 the A=B=0 no-ridge case (f−g ≡ +1/4 ⟹ h ≡ g).
  BC2 (−1,−1,1,−1,−1,1,1) — tilted, c₂ sign-flipped:
    (9/16, 11/32, 17/16, 11/8): ridge at −1/2, −1/4, and
    1/2 (horizontal x₂=1/4); corner at 1/4.
  H0 (0,−1,1,−2,1,1,1) — b′=−2 vertical: (7/8, 11/24,
    25/16, 13/4): ridge down, corner up; A=B=0 at 1/2.
  H1 (0,−1,1,−2,1,−1,1) — d₂ sign-flipped: (−1/8, 1/8,
    25/16, 19/8): constant ridge at −1/2 (−1/8 both
    endpoints); horizontal x₂=−1/4 at 1/2 (19/8).
  CEx (0,0,−4,−4,8,4,1) — the counterexample family:
    (8, 7/2, 4, 8): corner at 1/4 (4 — the frozen margin,
    the naive lemma fails), ridge at −1/4 (7/2), the
    ridge-corner touches at ±1/2 (f = g = 8 at the corner).

CHECK COUNT (static, pre-run, recounted at code-write):
P44-0: s(0)=0 for the new families (BC1, BC2, H0, H1) = 4;
P44-A: X1–X7 + D18 + D23: census == LP == frozen (9 × 4) =
36; P44-B: BC1, BC2 (2 × 4) = 8; P44-C: H0, H1 (2 × 4) = 8;
P44-D: CEx (4) = 4; P44-E: the geometry/dominance faces =
10. TOTAL 70 (60 exact 4-var LPs, C(9,4) = 126 vertex
solves each).

Output preserved in m007_sidefree_probe44-output.txt.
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


def box_rows3():
    return [((F(1), F(0), F(0), F(0)), F(-2)),
            ((F(-1), F(0), F(0), F(0)), F(-2)),
            ((F(0), F(1), F(0), F(0)), F(-2)),
            ((F(0), F(-1), F(0), F(0)), F(-2)),
            ((F(0), F(0), F(1), F(0)), F(-2)),
            ((F(0), F(0), F(-1), F(0)), F(-2))]


def margin_LP_x(al, be, a, bp, c2, d2, k, t):
    """s(t) with BOTH x2-couplings; 4-var LP (u, x2, w, v).
    Copied VERBATIM from the registered probe 43."""
    frow = ((F(0), c2 * t, -(1 + al * t), F(-1)), -a * t)
    grow = ((-k * (1 + be * t), d2 * t, bp * t, F(-1)),
            -k * t)
    rrow = ((F(1), F(0), F(0), F(0)), t)
    cons = [frow, grow, rrow] + box_rows3()
    return lp_max((F(0), F(0), F(0), F(1)), cons)


def f_x(al, a, c2, t, w, x2):
    return -(1 + al * t) * w + c2 * t * x2 + a * t


def gs_x(be, bp, d2, k, t, w, x2):
    return -k * be * t * t + bp * t * w + d2 * t * x2


def census_full(al, be, a, bp, c2, d2, k, t):
    """THEOREM F census: the max over the 4 corner minima
    and the ridge {f=g} ∩ box-boundary crossings. The
    internal f == g assert at every ridge candidate is an
    INVARIANT — a violation crashes the probe (preserved
    verbatim per protocol)."""
    corner_max = None
    for ew in (F(-2), F(2)):
        for ex in (F(-2), F(2)):
            v = min(f_x(al, a, c2, t, ew, ex),
                    gs_x(be, bp, d2, k, t, ew, ex))
            if corner_max is None or v > corner_max:
                corner_max = v
    A = -(1 + (al + bp) * t)
    B = (c2 - d2) * t
    C = -t * (a + k * be * t)
    cand = set()
    if A == 0 and B == 0:
        pass  # f - g constant: no ridge; corners suffice
    elif B == 0:  # vertical ridge w = C/A (A != 0)
        w0 = C / A
        if -2 <= w0 <= 2:
            cand.add((w0, F(2)))
            cand.add((w0, F(-2)))
    elif A == 0:  # horizontal ridge x2 = C/B (B != 0)
        x0 = C / B
        if -2 <= x0 <= 2:
            cand.add((F(-2), x0))
            cand.add((F(2), x0))
    else:  # tilted: crossings with all four sides
        for w0 in (F(-2), F(2)):
            x2 = (C - A * w0) / B
            if -2 <= x2 <= 2:
                cand.add((w0, x2))
        for x0 in (F(-2), F(2)):
            w = (C - B * x0) / A
            if -2 <= w <= 2:
                cand.add((w, x0))
    ridge_vals = []
    for (w, x2) in sorted(cand):
        fv = f_x(al, a, c2, t, w, x2)
        gv = gs_x(be, bp, d2, k, t, w, x2)
        assert fv == gv, ("census ridge invariant", w, x2,
                         fv, gv)
        ridge_vals.append((fv, (w, x2)))
    ridge_max = (max(v for (v, _) in ridge_vals)
                 if ridge_vals else None)
    if ridge_max is None or corner_max > ridge_max:
        best = corner_max
    else:
        best = ridge_max
    return {"best": best, "corner_max": corner_max,
            "ridge_max": ridge_max,
            "ridge": ridge_vals, "A": A, "B": B, "C": C}


TS = (F(-1, 2), F(-1, 4), F(1, 4), F(1, 2))

# name -> (al, be, a, bp, c2, d2, k)
PARAMS = {
    "X1": (F(-1), F(-1), F(1), F(-1), F(1), F(0), F(1)),
    "X2": (F(-1), F(-1), F(3), F(-1), F(1), F(0), F(1)),
    "X3": (F(0), F(-1), F(3), F(-1), F(1), F(0), F(1)),
    "X4": (F(0), F(-1), F(1), F(-1), F(1), F(0), F(1)),
    "X5": (F(-1), F(-1), F(1), F(0), F(1), F(0), F(2)),
    "X6": (F(-1), F(-1), F(1), F(-1), F(0), F(1), F(1)),
    "X7": (F(-1), F(-1), F(1), F(-1), F(0), F(-1), F(1)),
    "D18": (F(-1), F(-1), F(1), F(-1), F(0), F(0), F(1)),
    "D23": (F(0), F(-1), F(1), F(-1), F(0), F(0), F(1)),
    "BC1": (F(-1), F(-1), F(1), F(-1), F(1), F(1), F(1)),
    "BC2": (F(-1), F(-1), F(1), F(-1), F(-1), F(1), F(1)),
    "H0": (F(0), F(-1), F(1), F(-2), F(1), F(1), F(1)),
    "H1": (F(0), F(-1), F(1), F(-2), F(1), F(-1), F(1)),
    "CEX": (F(0), F(0), F(-4), F(-4), F(8), F(4), F(1)),
}

# name -> (s(-1/2), s(-1/4), s(1/4), s(1/2)) — pre-registered
TABLE = {
    "X1": (F(5, 16), F(3, 32), F(9, 16), F(5, 4)),
    "X2": (F(1, 16), F(1, 96), F(9, 16), F(5, 4)),
    "X3": (F(0), F(0), F(9, 16), F(5, 4)),
    "X4": (F(1, 3), F(1, 10), F(9, 16), F(5, 4)),
    "X5": (F(1, 2), F(1, 8), F(1, 8), F(1, 2)),
    "X6": (F(13, 16), F(41, 96), F(17, 16), F(3, 2)),
    "X7": (F(13, 16), F(41, 96), F(17, 16), F(3, 2)),
    "D18": (F(1, 16), F(1, 96), F(9, 16), F(5, 4)),
    "D23": (F(0), F(0), F(9, 16), F(5, 4)),
    "BC1": (F(17, 16), F(49, 96), F(17, 16), F(9, 4)),
    "BC2": (F(9, 16), F(11, 32), F(17, 16), F(11, 8)),
    "H0": (F(7, 8), F(11, 24), F(25, 16), F(13, 4)),
    "H1": (F(-1, 8), F(1, 8), F(25, 16), F(19, 8)),
    "CEX": (F(8), F(7, 2), F(4), F(8)),
}

FROZEN_SET = ("X1", "X2", "X3", "X4", "X5", "X6", "X7",
              "D18", "D23")


def run(fails):
    print("M007 probe 44: Theorem F — the census lemma")
    print("(pre-registered predictions in the docstring)")
    # ---- P44-0: s(0) = 0 for the new families ----------
    for nm in ("BC1", "BC2", "H0", "H1"):
        (al, be, a, bp, c2, d2, k) = PARAMS[nm]
        s0 = margin_LP_x(al, be, a, bp, c2, d2, k, F(0))
        fails = check(f"P44-0 {nm}: s(0) = {s0} (want 0)",
                     s0 == F(0), fails)
    # ---- P44-A/B/C/D: census == LP == table ------------
    for nm in FROZEN_SET + ("BC1", "BC2", "H0", "H1",
                            "CEX"):
        (al, be, a, bp, c2, d2, k) = PARAMS[nm]
        part = ("P44-A" if nm in FROZEN_SET else
                "P44-B" if nm in ("BC1", "BC2") else
                "P44-C" if nm in ("H0", "H1") else "P44-D")
        for i, t in enumerate(TS):
            s = margin_LP_x(al, be, a, bp, c2, d2, k, t)
            c = census_full(al, be, a, bp, c2, d2, k, t)
            want = TABLE[nm][i]
            fails = check(f"{part} {nm} t={t}: LP {s} == "
                         f"census {c['best']} == table "
                         f"{want}",
                         s == c["best"] == want, fails)
    # ---- P44-E: the geometry/dominance faces -----------
    # E1: the CEx corner-dominance — the naive lemma fails
    (al, be, a, bp, c2, d2, k) = PARAMS["CEX"]
    c = census_full(al, be, a, bp, c2, d2, k, F(1, 4))
    fails = check(f"P44-E1 CEx@1/4: corner-dominated — "
                 f"ridge-max {c['ridge_max']} < corner-max "
                 f"{c['corner_max']} (4 > 3: the naive "
                 "crossing-line lemma fails)",
                 c["ridge_max"] == F(3)
                 and c["corner_max"] == F(4)
                 and c["best"] == F(4), fails)
    # E2: BC1@-1/4 ridge-dominance
    (al, be, a, bp, c2, d2, k) = PARAMS["BC1"]
    c = census_full(al, be, a, bp, c2, d2, k, F(-1, 4))
    fails = check(f"P44-E2 BC1@-1/4: ridge-dominated — "
                 f"ridge-max {c['ridge_max']} > corner-max "
                 f"{c['corner_max']} (49/96 > 1/16)",
                 c["ridge_max"] == F(49, 96)
                 and c["corner_max"] == F(1, 16)
                 and c["best"] == F(49, 96), fails)
    # E3/E4: the A=B=0 no-ridge cases (h == g)
    for nm, want in (("BC1", F(9, 4)), ("H0", F(13, 4))):
        (al, be, a, bp, c2, d2, k) = PARAMS[nm]
        c = census_full(al, be, a, bp, c2, d2, k, F(1, 2))
        const = (f_x(al, a, c2, F(1, 2), F(0), F(0))
                 - gs_x(be, bp, d2, k, F(1, 2), F(0), F(0)))
        fails = check(f"P44-E {nm}@1/2: A=B=0 no-ridge — "
                     f"f−g ≡ {const} > 0 ⟹ h ≡ g; "
                     f"corner-only census = {c['best']} "
                     f"(want {want})",
                     c["A"] == 0 and c["B"] == 0
                     and c["ridge_max"] is None
                     and const == F(1, 4)
                     and c["best"] == want, fails)
    # E5: H1@1/2 the A=0 horizontal ridge
    (al, be, a, bp, c2, d2, k) = PARAMS["H1"]
    c = census_full(al, be, a, bp, c2, d2, k, F(1, 2))
    pts = sorted(p for (v, p) in c["ridge"])
    fails = check(f"P44-E5 H1@1/2: A=0 horizontal ridge "
                 f"x2 = −1/4 at {pts}: ridge-max "
                 f"{c['ridge_max']} > corner-max "
                 f"{c['corner_max']} (19/8 > 3/2)",
                 c["A"] == 0 and pts == [(F(-2), F(-1, 4)),
                                         (F(2), F(-1, 4))]
                 and c["ridge_max"] == F(19, 8)
                 and c["corner_max"] == F(3, 2), fails)
    # E6: BC2@1/2 the A=0 horizontal ridge
    (al, be, a, bp, c2, d2, k) = PARAMS["BC2"]
    c = census_full(al, be, a, bp, c2, d2, k, F(1, 2))
    pts = sorted(p for (v, p) in c["ridge"])
    fails = check(f"P44-E6 BC2@1/2: A=0 horizontal ridge "
                 f"x2 = 1/4 at {pts}: ridge-max "
                 f"{c['ridge_max']} (11/8)",
                 c["A"] == 0 and pts == [(F(-2), F(1, 4)),
                                         (F(2), F(1, 4))]
                 and c["ridge_max"] == F(11, 8), fails)
    # E7: H1@-1/2 the constant ridge
    (al, be, a, bp, c2, d2, k) = PARAMS["H1"]
    c = census_full(al, be, a, bp, c2, d2, k, F(-1, 2))
    vals = set(v for (v, _) in c["ridge"])
    fails = check(f"P44-E7 H1@-1/2: the CONSTANT ridge — "
                 f"both endpoints carry {vals} (the affine "
                 f"common value is ⊥ to the ridge); "
                 f"best {c['best']} = −1/8",
                 vals == {F(-1, 8)}
                 and c["best"] == F(-1, 8), fails)
    # E8: the CEx ridge-corner touches at ±1/2
    (al, be, a, bp, c2, d2, k) = PARAMS["CEX"]
    cm = census_full(al, be, a, bp, c2, d2, k, F(-1, 2))
    cp = census_full(al, be, a, bp, c2, d2, k, F(1, 2))
    tm = (F(8), (F(2), F(-2))) in cm["ridge"]
    tp = (F(8), (F(-2), F(2))) in cp["ridge"]
    fails = check("P44-E8 CEx@±1/2: the ridge-corner "
                 f"touches — the ridge exits exactly at "
                 f"the corner ((2,−2) resp. (−2,2)) with "
                 f"f = g = 8 = the census value",
                 tm and tp and cm["best"] == F(8)
                 and cp["best"] == F(8), fails)
    # E9: X1@-1/4 the tilted ridge's dominant endpoint ==
    #    the frozen balance (1/8, −2) with 3/32
    (al, be, a, bp, c2, d2, k) = PARAMS["X1"]
    c = census_full(al, be, a, bp, c2, d2, k, F(-1, 4))
    hit = (F(3, 32), (F(1, 8), F(-2))) in c["ridge"]
    fails = check(f"P44-E9 X1@-1/4: the dominant ridge "
                 f"endpoint == the frozen (i)-law balance "
                 f"(1/8, −2) with f = g = 3/32 (ridge-max "
                 f"{c['ridge_max']})",
                 hit and c["ridge_max"] == F(3, 32)
                 and c["best"] == F(3, 32), fails)
    # E10: X6@-1/4 the tilted ridge's dominant endpoint ==
    #     the frozen crossing (−13/24, −2) with 41/96
    (al, be, a, bp, c2, d2, k) = PARAMS["X6"]
    c = census_full(al, be, a, bp, c2, d2, k, F(-1, 4))
    hit = (F(41, 96), (F(-13, 24), F(-2))) in c["ridge"]
    fails = check(f"P44-E10 X6@-1/4: the dominant ridge "
                 f"endpoint == the frozen (ii)-law crossing "
                 f"(−13/24, −2) with f = g = 41/96",
                 hit and c["ridge_max"] == F(41, 96)
                 and c["best"] == F(41, 96), fails)
    return fails


def main():
    fails = []
    fails = run(fails)
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print("  " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()
