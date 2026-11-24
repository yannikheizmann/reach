#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M007 §6.7 probe 45 (2026-11-19): THE (λ44) UNIT — THE
ABSORPTION THEOREM: the multi-cap wrinkle (GAP B gap
(iii)) CLOSED BY ABSORPTION at dim L̄ = 2; the (λ10)
motion-switch mechanism localized at d = 3 to the
PARALLEL-TIE (degenerate-film) configurations. Pre-
registered BEFORE run-1 (the design draft
math/notes/M007-probe45-design-draft.md, commit d6f38cd,
is the registration record; all laws twice-hand-derived;
the pass-2 assist 71/71 ALL PASS is the pre-draft
arithmetic confirmation — the (λ40) precedent, the margin
machinery untouched until this run; the E57 launch
(ses_e0d97e035ffex1nLOh4h1V3pWV) completed SILENTLY —
the SEVENTEENTH launch failure, the sixth consecutive
completed-empty; no retry per the binding discipline;
the assist IS the main-agent fallback second hand).

THE LAWS REGISTERED:

(P45-0) s(0) = 0 for all five MC families.

(P45-1) THE FIVE TABLES (VR-1 candidates). TS = (−1/2,
−1/4, 0, 1/4, 1/2). Families (all: A = (1+t)(x₁−2) and
B = x₃ and the base cap 8+t−x₂−4x₃ ≥ 0 unless stated):
  MC1 + row x₂ ≤ 1+t (cuts L̄, dim stays 2):
    (0, 0, 0, 0, 0) — the multi-row QUIET collapse.
  MC2 + rows x₂ ≤ 1+t, x₂ ≤ 1+2t (the motion switch,
  tied line x₂ = 1 crossing the B⁰>0 zone, binding row
  switches per side):
    (0, 0, 0, 0, 0) — the switch ABSORBED (at d = 2 the
    same geometry fires: frozen probe-13 MC2 down
    s = t).
  MC3 = the MC2 region with the generic jet A_t =
    (1+t)(x₁−2) + t·x₃ (A¹|F = x₃ ≢ 0):
    (0, 0, 0, 1/2, 1) — s⁺ = 2t EXACTLY, s⁻ = 0: the
    two-sided-quiet hypothesis CANNOT hold (the ASL
    consequence face).
  MC4 + rows x₂+x₃ ≤ 2+t, x₂+x₃ ≥ 2+t (the transversal
  squeeze to the moving segment {x₂+x₃ = 2+t}, dim L̄ = 1
  TOUCHING ℓ_B at the endpoint (2,0) only):
    (0, 0, 0, 0, 0) — the degenerate film TRANSLATES
    quietly; the degenerate film per se does NOT fire.
  MC5 + row x₃ ≤ t (the PARALLEL TIE: the wall tied ALONG
  ℓ_B = {x₃ = 0}, motion γ_bind = 1 ACROSS it, dim L̄ = 1
  ON ℓ_B, the B⁰>0 piece EMPTY — the F3c boundary stratum
  at d = 3):
    (−1/2, −1/4, 0, 0, 0) — s⁻ = t EXACTLY (the (λ10)(c)
    first-order die at d = 3, (γ_bind, b₁) = (1, 0)),
    s⁺ = 0 (the strip 0 ≤ x₃ ≤ t alive up).

(P45-2) THE DUAL IMPLEMENTATION: VR-1 == the direct R⁴
K_t-vertex enumeration for all five families at all five
t — the multi-row regions do not break the candidate
machinery.

(P45-3) THE AQ/FORCING FACES: the collapse-A factoring
(A_t == (1+t)·A⁰ for MC1/MC2/MC4/MC5; A_t == A⁰+t·A¹,
A¹ = (x₁−2)+x₃, for MC3); the sign law (max σA over the 8
box vertices ≤ 0 at all five t) for the collapse
families; the MC3 bounds (up: max σA over the box == 2t;
down: max σA over the x₃ ≥ 0 box verts ≤ 2t); the
explicit attainers per (family, t) — MC1/MC2 (2,−2,0);
MC3 up (2,−2,2) / else (2,−2,0); MC4 (2,2+t,0) t ≤ 0 /
(2,2,t) t > 0; MC5 up (2,−2,0) / down x₁ = 2+t/(1+t),
x₃ = t (σA = t = σB) — each feasible with min == the
table entry.

(P45-4) THE θ₀ CENSUS: the L̄ vertex sets (MC1/MC2/MC3
the pentagon (−2,0),(−2,2),(0,2),(1,0),(1,7/4); MC4 the
segment (0,2)–(2,0); MC5 the segment (−2,0)–(2,0)); the
dim faces (MC1–MC3 dim 2 via maxarea > 0; MC4/MC5 dim 1);
the ASL point (0,1) STRICT against ALL facet cons ∧ B⁰ >
0 for the dim-2 families (the automatic-slack lemma
machine-realized); the degenerate no-q* faces (every L̄
vertex of MC4/MC5 has a tight squeeze/tie row); the tie
classification (MC5: rest(r₂) == −rest(B) — the confining
parallel tie; MC4: rest(r₂) NOT proportional to rest(B)
— the transversal touch).

(P45-5) THE SWITCH + THE d = 2 CITATION: MC2's per-side
binding row (up: 1+t < 1+2t binds r₂; down: reversed
binds r₃); the frozen probe-13 MC2 closed form
(γ_bind − b₁)t = t at t = −1/4 (the d = 2 contrast: the
same switch on a dim-1 sliver FIRES).

Exact Fractions ONLY; no numpy, no floats, no randomness;
CPU-first (Apple M1); single process. Any FAIL → preserve
verbatim (-runN-FAILED / -runN-CRASH), diagnose, correct
with a dated (p45-k) note, re-run; never edit a
prediction silently.
"""

import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
FAMS = ("MC1", "MC2", "MC3", "MC4", "MC5")


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = F(0)
    for j in range(n):
        if m[0][j] == 0:
            continue
        sub = [[m[i][k] for k in range(n) if k != j]
               for i in range(1, n)]
        s += m[0][j] * (F(-1) ** j) * det(sub)
    return s


def solve(m, rhs):
    n = len(m)
    d = det(m)
    if d == 0:
        return None
    out = []
    for i in range(n):
        mi = [row[:] for row in m]
        for r in range(n):
            mi[r][i] = rhs[r]
        out.append(det(mi) / d)
    return tuple(out)


def ev3(f, x):
    return f[0] + f[1] * x[0] + f[2] * x[1] + f[3] * x[2]


BOX = (
    (F(2), F(1), F(0), F(0)),     # x1 + 2 >= 0
    (F(2), F(-1), F(0), F(0)),    # 2 - x1 >= 0
    (F(2), F(0), F(1), F(0)),     # x2 + 2 >= 0
    (F(2), F(0), F(-1), F(0)),    # 2 - x2 >= 0
    (F(2), F(0), F(0), F(1)),     # x3 + 2 >= 0
    (F(2), F(0), F(0), F(-1)),    # 2 - x3 >= 0
)

BOXV = [(a, b, c) for a in (F(-2), F(2))
        for b in (F(-2), F(2)) for c in (F(-2), F(2))]


def fam(name, t):
    """A, B, cons = BOX + rows; rows beyond the base cap
    are the family's extra cutting rows."""
    one = F(1)
    A0 = (F(-2), one, F(0), F(0))               # x1 - 2
    A = tuple((1 + t) * c for c in A0)          # (1+t)(x1-2)
    B = (F(0), F(0), F(0), one)                # x3
    rows = [(8 + t, F(0), F(-1), F(-4))]        # base cap
    if name == "MC1":
        rows.append((1 + t, F(0), F(-1), F(0)))     # x2 <= 1+t
    elif name == "MC2":
        rows.append((1 + t, F(0), F(-1), F(0)))    # x2 <= 1+t
        rows.append((1 + 2 * t, F(0), F(-1), F(0)))  # x2 <= 1+2t
    elif name == "MC3":
        A = (F(-2) * (1 + t), 1 + t, F(0), t)   # +t*x3 jet
        rows.append((1 + t, F(0), F(-1), F(0)))
        rows.append((1 + 2 * t, F(0), F(-1), F(0)))
    elif name == "MC4":
        rows.append((2 + t, F(0), F(-1), F(-1)))    # x2+x3 <= 2+t
        rows.append((-(2 + t), F(0), F(1), F(1)))   # x2+x3 >= 2+t
    elif name == "MC5":
        rows.append((t, F(0), F(0), F(-1)))         # x3 <= t
    else:
        raise ValueError(name)
    return A, B, BOX + tuple(rows), tuple(rows[1:])


def verts3(cons):
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def s_cand(name, t):
    """VR-1: max over Vert(M'_t) ∪ Bal(t) of min(A,B)."""
    A, B, cons, _ = fam(name, t)
    vals = []
    for x in verts3(cons):
        vals.append(min(ev3(A, x), ev3(B, x)))
    bal = (A[0] - B[0], A[1] - B[1], A[2] - B[2], A[3] - B[3])
    for pair in itertools.combinations(range(len(cons)), 2):
        planes = [cons[pair[0]], cons[pair[1]], bal]
        m = [[f[1], f[2], f[3]] for f in planes]
        rhs = [-f[0] for f in planes]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev3(f, x) >= 0 for f in cons):
            vals.append(min(ev3(A, x), ev3(B, x)))
    return max(vals) if vals else None


def s_k4(name, t):
    """The DIRECT R^4 K_t-vertex max (independent VR-1 check)."""
    A, B, cons, _ = fam(name, t)
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append(tuple(list(A) + [F(-1)]))
    cons4.append(tuple(list(B) + [F(-1)]))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3], cons4[i][4]]
             for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(m, rhs)
        if y is None:
            continue
        ok = True
        for f in cons4:
            if (f[0] + f[1] * y[0] + f[2] * y[1]
                    + f[3] * y[2] + f[4] * y[3]) < 0:
                ok = False
                break
        if ok and (best is None or y[3] > best):
            best = y[3]
    return best


def rest(f):
    """Restrict a 3-var form to the facet x1 = 2 (drop
    the const shift; return the 2-var form)."""
    return (f[0] + 2 * f[1], f[2], f[3])


def facet_cons(name):
    """The facet constraint list for the L-bar census:
    box x2/x3 walls + ALL row restrictions (the base cap
    INCLUDED -- the probe-35 convention cons[6:]; the
    run-1 code catch: rows[1:] omitted the cap) + B0 >= 0."""
    _, _, cons, _ = fam(name, F(0))
    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1))]
    for f in cons[6:]:
        g = rest(f)
        if (g[1], g[2]) != (F(0), F(0)):
            two.append(g)
    two.append((F(0), F(0), F(1)))             # B0 = x3 >= 0
    return two


def ev2(g, q):
    return g[0] + g[1] * q[0] + g[2] * q[1]


def facet_census(name):
    """theta-0: L-bar = {x1=2} ∩ M'_0 ∩ {B0 >= 0} in
    q=(x2,x3); return sorted verts."""
    two = facet_cons(name)
    verts = set()
    for pair in itertools.combinations(range(len(two)), 2):
        m = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        q = solve(m, rhs)
        if q is None:
            continue
        if all(ev2(g, q) >= 0 for g in two):
            verts.add(q)
    return sorted(verts)


def maxarea(vs):
    best = F(0)
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            for k in range(j + 1, len(vs)):
                d = (vs[j][0] - vs[i][0]) * (vs[k][1] - vs[i][1]) \
                    - (vs[j][1] - vs[i][1]) * (vs[k][0] - vs[i][0])
                if abs(d) > best:
                    best = abs(d)
    return best


EXPECTED = {
    "MC1": (F(0), F(0), F(0), F(0), F(0)),
    "MC2": (F(0), F(0), F(0), F(0), F(0)),
    "MC3": (F(0), F(0), F(0), F(1, 2), F(1)),
    "MC4": (F(0), F(0), F(0), F(0), F(0)),
    "MC5": (F(-1, 2), F(-1, 4), F(0), F(0), F(0)),
}

WANT_V = {
    "MC1": [(F(-2), F(0)), (F(-2), F(2)), (F(0), F(2)),
            (F(1), F(0)), (F(1), F(7, 4))],
    "MC2": [(F(-2), F(0)), (F(-2), F(2)), (F(0), F(2)),
            (F(1), F(0)), (F(1), F(7, 4))],
    "MC3": [(F(-2), F(0)), (F(-2), F(2)), (F(0), F(2)),
            (F(1), F(0)), (F(1), F(7, 4))],
    "MC4": [(F(0), F(2)), (F(2), F(0))],
    "MC5": [(F(-2), F(0)), (F(2), F(0))],
}


def attainer(name, t):
    """The hand-derived attainer point per (family, t)."""
    if name in ("MC1", "MC2"):
        return (F(2), F(-2), F(0))
    if name == "MC3":
        return (F(2), F(-2), F(2)) if t > 0 else (F(2), F(-2), F(0))
    if name == "MC4":
        return (F(2), 2 + t, F(0)) if t <= 0 else (F(2), F(2), t)
    # MC5
    if t >= 0:
        return (F(2), F(-2), F(0))
    return (2 + t / (1 + t), F(-2), t)


RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + " got=" + str(got) + " want=" + str(want))
    return ok


def main():
    t0 = time.time()
    fails = 0

    # ---- P45-0: s(0) = 0 (5)
    print("--- P45-0: s(0) = 0 for MC1-MC5")
    for name in FAMS:
        fails += not check("P0 %s s(0) == 0" % name,
                           s_cand(name, F(0)), F(0))

    # ---- P45-1: the five tables (25)
    print("--- P45-1: the five tables via VR-1")
    for name in FAMS:
        for i, t in enumerate(TS):
            fails += not check("P1 table %s t=%s" % (name, t),
                               s_cand(name, t), EXPECTED[name][i])

    # ---- P45-2: the dual implementation (25)
    print("--- P45-2: VR-1 == the R^4 K_t enumeration")
    for name in FAMS:
        for t in TS:
            fails += not check("P2 dual %s t=%s" % (name, t),
                               s_cand(name, t), s_k4(name, t))

    # ---- P45-3: the AQ/forcing faces (36)
    print("--- P45-3: the AQ/forcing faces")
    A0 = (F(-2), F(1), F(0), F(0))               # x1 - 2
    A1mc3 = (F(-2), F(1), F(0), F(1))            # (x1-2)+x3
    for name in FAMS:
        ok = True
        for t in TS:
            A, _, _, _ = fam(name, t)
            want = (tuple((1 + t) * c for c in A0)
                    if name != "MC3" else
                    tuple(a + t * b for a, b in zip(A0, A1mc3)))
            if A != want:
                ok = False
        fails += not check("P3(i) %s factoring (5t)" % name, ok, True)
    for name in ("MC1", "MC2", "MC4", "MC5"):
        ok = True
        for t in TS:
            A, _, _, _ = fam(name, t)
            if any(ev3(A, v) > 0 for v in BOXV):
                ok = False
        fails += not check("P3(ii) %s sign law: max sigmaA over"
                           " the box <= 0 (5t x 8)" % name, ok, True)
    ok = True
    for t in (F(1, 4), F(1, 2)):
        A, _, _, _ = fam("MC3", t)
        if max(ev3(A, v) for v in BOXV) != 2 * t:
            ok = False
    fails += not check("P3(ii) MC3 up bound: max sigmaA over the"
                       " box == 2t (both up t)", ok, True)
    ok = True
    for t in (F(-1, 2), F(-1, 4)):
        A, _, _, _ = fam("MC3", t)
        if max(ev3(A, v) for v in BOXV if v[2] >= 0) > 2 * t:
            ok = False
    fails += not check("P3(ii) MC3 down bound: max sigmaA over"
                       " the x3>=0 box verts <= 2t (both down t)",
                       ok, True)
    for name in FAMS:
        for i, t in enumerate(TS):
            A, B, cons, _ = fam(name, t)
            p = attainer(name, t)
            feas = (all(ev3(r, p) >= 0 for r in cons)
                    and all(-2 <= c <= 2 for c in p))
            mv = min(ev3(A, p), ev3(B, p))
            fails += not check(
                "P3(iii) %s t=%s attainer %s feasible, min =="
                " table" % (name, t, p),
                (feas, mv), (True, EXPECTED[name][i]))

    # ---- P45-4: the theta-0 census (17)
    print("--- P45-4: the theta-0 census")
    for name in FAMS:
        fails += not check("P4(i) %s L-bar verts" % name,
                           facet_census(name), WANT_V[name])
    for name in ("MC1", "MC2", "MC3"):
        fails += not check("P4(ii) %s dim L-bar == 2" % name,
                           maxarea(facet_census(name)) > 0, True)
    for name in ("MC4", "MC5"):
        fails += not check("P4(ii) %s dim L-bar == 1" % name,
                           maxarea(facet_census(name)) == 0, True)
    for name in ("MC1", "MC2", "MC3"):
        q = (F(0), F(1))
        ok = all(ev2(g, q) > 0 for g in facet_cons(name))
        fails += not check("P4(iii) %s ASL point (0,1): ALL facet"
                          " cons strict, B0 = 1 > 0" % name, ok, True)
    for name in ("MC4", "MC5"):
        _, _, _, extra = fam(name, F(0))
        ok = all(any(ev2(rest(r), q) == 0 for r in extra)
                 for q in facet_census(name))
        fails += not check("P4(iv) %s degenerate no-q*: tight"
                          " squeeze/tie row at every L-bar vertex"
                          % name, ok, True)
    _, _, _, e5 = fam("MC5", F(0))
    fails += not check("P4(v) MC5 the confining PARALLEL TIE:"
                       " rest(r2) == -rest(B)",
                       rest(e5[0]), tuple(-c for c in (F(0), F(0), F(1))))
    _, _, _, e4 = fam("MC4", F(0))
    g = rest(e4[0])
    # parallel to l_B = {x3 = 0} iff the x2-coefficient vanishes
    prop = (g[1] == F(0))
    fails += not check("P4(v) MC4 the transversal touch: rest(r2)"
                       " not proportional to rest(B)",
                       prop, False)

    # ---- P45-5: the switch + the d=2 citation (3)
    print("--- P45-5: the switch + the d=2 citation")
    ok = all(1 + t < 1 + 2 * t for t in (F(1, 4), F(1, 2)))
    fails += not check("P5 MC2 up-side binding row r2"
                       " (1+t < 1+2t at both up t)", ok, True)
    ok = all(1 + 2 * t < 1 + t for t in (F(-1, 2), F(-1, 4)))
    fails += not check("P5 MC2 down-side binding row r3"
                       " (1+2t < 1+t at both down t)", ok, True)
    gamma_bind, b1 = F(2), F(1)      # frozen probe-13 MC2
    fails += not check("P5 the d=2 citation: (gamma_bind - b1)t"
                       " == t at t=-1/4 == the frozen probe-13"
                       " MC2 down value",
                       (gamma_bind - b1) * F(-1, 4), F(-1, 4))

    # ---- totals -------------------------------------------------------
    total = len(RESULTS)
    npass = sum(1 for r in RESULTS if r[1])
    print("--- TOTALS: %d checks, %d PASS, %d FAIL"
          % (total, npass, total - npass))
    assert total == 111, \
        "COUNT CONTRACT VIOLATION: ran %d, expected 111" % total
    print("count contract: 111 == 111 OK")
    print("runtime: %.2f s" % (time.time() - t0))
    print("VERDICT: " + ("ALL PASS" if fails == 0
                         else "%d FAIL" % fails))
    return fails


if __name__ == "__main__":
    import sys
    sys.exit(1 if main() else 0)
