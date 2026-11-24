#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M007 §6.7 probe 51 (2026-11-19): THE dim ≤ 1 PORT UNIT —
THE MULTI-ROW dim ≤ 1 CLOSED FORMS: the confined
DUAL-SUP LAW + the coupler boundary. Registration:
math/notes/M007-probe51-design-draft.md (commit 40ae052
+ the second-hand dated corrections, commit d5adf47).
The genuine second hand (ses_e0cdcf56dffei2eA24ZMoGJnQG,
GLM-5.3#low compute-first) reviewed the laws + tables
BEFORE this run and CONFIRMED all 35 frozen table cells,
the 30-cell dual-sup law, the cap forms (after its two
dated pre-run catches), the MR7 coupler pattern, and
the A2 scope counterexample — the SEVENTH consecutive
clean landing. The pre-registration spot-check (math/
p51-preregistration-spotcheck.py) caught MR7's
first-hand slice-vertex error BEFORE freezing.

THE LAWS REGISTERED (the design draft §4, as corrected):

(P51-0) s(0) = 0 for all seven MR families.

(P51-1) THE SEVEN TABLES (TS = (−1/2, −1/4, 0, 1/4,
  1/2)). Families (all: A = (1+t)(x₁−2) and the base
  cap 8+t−x₂−4x₃ ≥ 0 unless stated):
  MR1 rows x₃ ≤ t, x₃ ≤ 2t (the same-direction tie
    pair; the per-side binding-row switch):
    (−1, −1/2, 0, 0, 0)
  MR2 rows x₃ ≤ t, x₃ ≤ −t (the opposed pair; both
    sides die): (−1/2, −1/4, 0, −1/4, −1/2)
  MR3 rows x₃−x₂ ≤ t, x₃+x₂ ≤ t (the coincident
    transversal pinch; the film is the point (0,0)):
    (−1/2, −1/4, 0, 0, 0)
  MR4 row x₃ ≤ t, B = (1+t)x₃ (moving B):
    (−1/4, −3/16, 0, 0, 0)
  MR5 rows x₃ ≤ t, x₃ ≤ 2t, B = (1+t)x₃:
    (−1/2, −3/8, 0, 0, 0)
  MR6 rows x₃ ≤ t, x₃ ≤ 2t, A = (1+t)(x₁−2)+t·x₃ (the
    generic jet; the A-cap regime up): (−1, −1/2, 0,
    1/16, 1/4)
  MR7 rows x₃ ≤ t, x₁+x₃ ≤ 2+3t (the coupler negative
    control): (−1/2, −9/28, 0, 0, 0)

(P51-2) VR-1 == the direct R⁴ K_t-vertex enumeration.

(P51-3) THE AQ/FORCING FACES: the A/B factoring; the
  sign law (the six collapse families: max σA over the
  box ≤ 0 at all five t; MR6: == 2|t| exactly); the
  explicit attainers per (family, t) — feasible with
  min == the table entry.

(P51-4) THE θ₀ CENSUS: the facet films (MR3 the single
  point (0,0); the rest the segment (−2,0)–(2,0)); the
  dim faces (maxarea == 0, all dim ≤ 1); the
  CONFINEMENT (every film vertex on ℓ_B: x₃ == 0, the
  B⁰ > 0 zone EMPTY — the F3c boundary stratum); the
  tie classification (n_parallel_at_θ₀, transversal,
  x₁-coupler).

(P51-5) THE CONFINED DUAL-SUP LAW: s == min(σA-sup,
  σB-sup) at ALL 30 cells of MR1–MR6; the MR7 boundary
  faces (fails exactly at t = −1/4: s = −9/28 <
  min(sups) = −1/4; holds at the other four, with the
  t = −1/2 boundary equality s = min(sups) = −1/2).

(P51-6) THE CAP FORMS: σB-sup (MR1/MR6: min(t,2t);
  MR5: (1+t)·min(t,2t); MR2: min(t,−t); MR3: t;
  MR4: (1+t)t; MR7: t) and σA-sup (MR1–MR5, MR7: 0;
  MR6: −2t down / t² up / 0 at 0) — all 35 cells each.

COUNT CONTRACT (the draft §6, frozen): 259.
Exact Fractions ONLY; no numpy, no floats, no
randomness; CPU-first (Apple M1); single process.
Any FAIL → preserve verbatim (-runN-FAILED /
-runN-CRASH), diagnose, correct with a dated (p51-k)
note, re-run; never edit a prediction silently.
"""

import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
FAMS = ("MR1", "MR2", "MR3", "MR4", "MR5", "MR6", "MR7")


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
    """A, B, cons = BOX + base cap + rows; rows = the
    family's extra cutting rows (probe-45 convention)."""
    one = F(1)
    A0 = (F(-2), one, F(0), F(0))               # x1 - 2
    A = tuple((1 + t) * c for c in A0)          # (1+t)(x1-2)
    B = (F(0), F(0), F(0), one)                # x3
    rows = [(8 + t, F(0), F(-1), F(-4))]        # base cap
    if name == "MR1":
        rows.append((t, F(0), F(0), F(-1)))       # x3 <= t
        rows.append((2 * t, F(0), F(0), F(-1)))  # x3 <= 2t
    elif name == "MR2":
        rows.append((t, F(0), F(0), F(-1)))       # x3 <= t
        rows.append((-t, F(0), F(0), F(-1)))      # x3 <= -t
    elif name == "MR3":
        rows.append((t, F(0), F(-1), F(-1)))     # x3-x2 <= t
        rows.append((t, F(0), F(1), F(-1)))      # x3+x2 <= t
    elif name == "MR4":
        rows.append((t, F(0), F(0), F(-1)))
        B = (F(0), F(0), F(0), 1 + t)             # B=(1+t)x3
    elif name == "MR5":
        rows.append((t, F(0), F(0), F(-1)))
        rows.append((2 * t, F(0), F(0), F(-1)))
        B = (F(0), F(0), F(0), 1 + t)
    elif name == "MR6":
        A = (F(-2) * (1 + t), 1 + t, F(0), t)   # +t*x3 jet
        rows.append((t, F(0), F(0), F(-1)))
        rows.append((2 * t, F(0), F(0), F(-1)))
    elif name == "MR7":
        rows.append((t, F(0), F(0), F(-1)))       # x3 <= t
        rows.append((2 + 3 * t, F(-1), F(0), F(-1)))
        # x1 + x3 <= 2 + 3t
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
    """VR-1: max over Vert(M'_t) u Bal(t) of min(A,B)."""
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
    """The DIRECT R^4 K_t-vertex max (independent)."""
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


def supX(name, t, which):
    """sup of branch X over the region = max over the
    region vertices (affine -> vertex-attained)."""
    A, B, cons, _ = fam(name, t)
    f = A if which == "A" else B
    best = None
    for x in verts3(cons):
        v = ev3(f, x)
        if best is None or v > best:
            best = v
    return best


def rest(f):
    """Restrict a 3-var form to the facet x1 = 2."""
    return (f[0] + 2 * f[1], f[2], f[3])


def facet_cons(name):
    """theta-0 facet cons: box x2/x3 walls + ALL row
    restrictions (base cap INCLUDED, the probe-45
    run-1 lesson) + B0 >= 0 (B0 = x3 for all seven:
    MR4/MR5's moving B restricts to x3 at t=0)."""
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
    """theta-0: L-bar = {x1=2} n M'_0 n {B0 >= 0} in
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
    "MR1": (F(-1), F(-1, 2), F(0), F(0), F(0)),
    "MR2": (F(-1, 2), F(-1, 4), F(0), F(-1, 4), F(-1, 2)),
    "MR3": (F(-1, 2), F(-1, 4), F(0), F(0), F(0)),
    "MR4": (F(-1, 4), F(-3, 16), F(0), F(0), F(0)),
    "MR5": (F(-1, 2), F(-3, 8), F(0), F(0), F(0)),
    "MR6": (F(-1), F(-1, 2), F(0), F(1, 16), F(1, 4)),
    "MR7": (F(-1, 2), F(-9, 28), F(0), F(0), F(0)),
}

WANT_V = {
    "MR1": [(F(-2), F(0)), (F(2), F(0))],
    "MR2": [(F(-2), F(0)), (F(2), F(0))],
    "MR3": [(F(0), F(0))],
    "MR4": [(F(-2), F(0)), (F(2), F(0))],
    "MR5": [(F(-2), F(0)), (F(2), F(0))],
    "MR6": [(F(-2), F(0)), (F(2), F(0))],
    "MR7": [(F(-2), F(0)), (F(2), F(0))],
}

# (n_parallel_at_theta0, has_transversal, has_x1_coupler)
WANT_TIE = {
    "MR1": (2, False, False),
    "MR2": (2, False, False),
    "MR3": (0, True, False),
    "MR4": (1, False, False),
    "MR5": (2, False, False),
    "MR6": (2, False, False),
    "MR7": (2, False, True),
}


def capB(name, t):
    if name in ("MR1", "MR6"):
        return min(t, 2 * t)
    if name == "MR5":
        return (1 + t) * min(t, 2 * t)
    if name == "MR2":
        return min(t, -t)
    if name == "MR3":
        return t
    if name == "MR4":
        return (1 + t) * t
    if name == "MR7":
        return t
    raise ValueError(name)


def capA(name, t):
    if name == "MR6":
        if t < 0:
            return -2 * t
        if t > 0:
            return t * t
        return F(0)
    return F(0)


def attainer(name, t):
    """The hand-derived attainer point per (family, t).

    DATED INSTRUMENT NOTES (run-1 FAILs, code catches,
    ZERO prediction refutations -- the tables/laws all
    passed 35/35, 35/35, 35/35, 70/70, 28/28):
    (p51-1) MR3's t>=0 attainer was first written as the
    strip families' (2,-2,0) -- INFEASIBLE under MR3's
    pinch rows (x3-x2 <= t forces x2 >= -x3+t = t >= 0
    at x3=0... concretely 0-(-2)=2 > t); the correct
    strip point inside the pinch wedge is (2,0,0).
    (p51-2) MR6's up attainer was caught by the generic
    t>=0 branch returning (2,-2,0) instead of the
    registered A-cap point (2,-2,t) (the draft SS3 has
    (2,-2,t) throughout; the code alone slipped).
    """
    if name == "MR6":
        if t > 0:
            return (F(2), F(-2), t)          # the A-cap attainer
        if t == 0:
            return (F(2), F(-2), F(0))
        return (2 + 2 * t * (1 - t) / (1 + t), F(-2), 2 * t)
    if name == "MR3":
        if t >= 0:
            return (F(2), F(0), F(0))        # inside the wedge
        return (2 + t / (1 + t), F(0), t)
    if name == "MR2":
        if t == 0:
            return (F(2), F(-2), F(0))
        if t < 0:
            return (2 + t / (1 + t), F(-2), t)
        return (2 - t / (1 + t), F(-2), -t)
    if t >= 0:
        return (F(2), F(-2), F(0))
    if name == "MR1":
        return (2 + 2 * t / (1 + t), F(-2), 2 * t)
    if name == "MR4":
        return (2 + t, F(-2), t)
    if name == "MR5":
        return (2 + 2 * t, F(-2), 2 * t)
    if name == "MR7":
        x3s = 3 * t * (1 + t) / (2 + t)
        return (2 + 3 * t - x3s, F(-2), x3s)
    raise ValueError(name)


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

    # ---- P51-0: s(0) = 0 (7)
    print("--- P51-0: s(0) = 0 for MR1-MR7")
    for name in FAMS:
        fails += not check("P0 %s s(0) == 0" % name,
                           s_cand(name, F(0)), F(0))

    # ---- P51-1: the seven tables (35)
    print("--- P51-1: the seven tables via VR-1")
    for name in FAMS:
        for i, t in enumerate(TS):
            fails += not check("P1 table %s t=%s" % (name, t),
                               s_cand(name, t), EXPECTED[name][i])

    # ---- P51-2: the dual implementation (35)
    print("--- P51-2: VR-1 == the R^4 K_t enumeration")
    for name in FAMS:
        for t in TS:
            fails += not check("P2 dual %s t=%s" % (name, t),
                               s_cand(name, t), s_k4(name, t))

    # ---- P51-3: the AQ/forcing faces (49)
    print("--- P51-3: the AQ/forcing faces")
    A0 = (F(-2), F(1), F(0), F(0))               # x1 - 2
    JET = (F(0), F(0), F(0), F(1))               # x3
    B0V = (F(0), F(0), F(0), F(1))               # x3
    for name in FAMS:
        ok = True
        for t in TS:
            A, B, _, _ = fam(name, t)
            wantA = (tuple(a + t * j for a, j in zip(
                tuple((1 + t) * c for c in A0), JET))
                if name == "MR6" else
                tuple((1 + t) * c for c in A0))
            wantB = (tuple((1 + t) * c for c in B0V)
                     if name in ("MR4", "MR5") else B0V)
            if A != wantA or B != wantB:
                ok = False
        fails += not check("P3(i) %s A/B factoring (5t)" % name,
                           ok, True)
    for name in ("MR1", "MR2", "MR3", "MR4", "MR5", "MR7"):
        ok = True
        for t in TS:
            A, _, _, _ = fam(name, t)
            if any(ev3(A, v) > 0 for v in BOXV):
                ok = False
        fails += not check("P3(ii) %s sign law: max sigmaA"
                           " over the box <= 0 (5t x 8)" % name,
                           ok, True)
    ok = True
    for t in TS:
        A, _, _, _ = fam("MR6", t)
        if max(ev3(A, v) for v in BOXV) != 2 * abs(t):
            ok = False
    fails += not check("P3(ii) MR6 jet bound: max sigmaA"
                       " over the box == 2|t| (all 5t)", ok, True)
    for name in FAMS:
        for i, t in enumerate(TS):
            A, B, cons, _ = fam(name, t)
            p = attainer(name, t)
            feas = (all(ev3(r, p) >= 0 for r in cons)
                    and all(-2 <= c <= 2 for c in p))
            mv = min(ev3(A, p), ev3(B, p))
            fails += not check(
                "P3(iii) %s t=%s attainer feasible + min =="
                " table" % (name, t),
                (feas, mv), (True, EXPECTED[name][i]))

    # ---- P51-4: the theta-0 census (28)
    print("--- P51-4: the facet films, dims, confinement,"
          " tie classification")
    for name in FAMS:
        fails += not check("P4(i) %s facet verts" % name,
                           facet_census(name), WANT_V[name])
    for name in FAMS:
        fails += not check("P4(ii) %s dim face: maxarea == 0"
                           " (dim <= 1)" % name,
                           maxarea(facet_census(name)), F(0))
    for name in FAMS:
        ok = all(q[1] == 0 for q in facet_census(name))
        fails += not check("P4(iii) %s confinement: every film"
                           " vertex on l_B (B0>0 zone EMPTY)"
                           % name, ok, True)
    for name in FAMS:
        _, _, _, rows = fam(name, F(0))
        minusB = (F(0), F(0), F(-1))              # -rest(B0)
        n_par = 0
        has_tr = False
        has_cpl = False
        for r in rows:
            g = rest(r)
            if (g[1], g[2]) != (F(0), F(0)):
                if g == minusB:
                    n_par += 1
                else:
                    has_tr = True
                if r[1] != 0:                     # x1 coefficient
                    has_cpl = True
        fails += not check(
            "P4(iv) %s tie classification"
            " (n_parallel, transversal, x1-coupler)" % name,
            (n_par, has_tr, has_cpl), WANT_TIE[name])

    # ---- P51-5: the confined dual-sup law (35)
    print("--- P51-5: the confined dual-sup law")
    for name in ("MR1", "MR2", "MR3", "MR4", "MR5", "MR6"):
        for t in TS:
            s = s_cand(name, t)
            law = min(supX(name, t, "A"), supX(name, t, "B"))
            fails += not check("P5 law %s t=%s: s == min(sups)"
                               % (name, t), s, law)
    for t in TS:
        s = s_cand("MR7", t)
        law = min(supX("MR7", t, "A"), supX("MR7", t, "B"))
        want_law = (s == law)
        exp = (t != F(-1, 4))   # fails exactly at t = -1/4
        fails += not check(
            "P5 MR7 boundary t=%s: (s == min(sups)) expected %s"
            % (t, exp), want_law, exp)
        # (the exact boundary/failure VALUES are pinned by
        # P1 (s = -9/28 / -1/2) + P6 (sups -> min = -1/4 /
        # -1/2); no extra checks -- the contract is 259)

    # ---- P51-6: the cap forms (70)
    print("--- P51-6: the sigmaB-sup and sigmaA-sup forms")
    for name in FAMS:
        for t in TS:
            fails += not check("P6 supB %s t=%s" % (name, t),
                               supX(name, t, "B"), capB(name, t))
    for name in FAMS:
        for t in TS:
            fails += not check("P6 supA %s t=%s" % (name, t),
                               supX(name, t, "A"), capA(name, t))

    # ---- summary
    n = len(RESULTS)
    npass = sum(1 for _, ok in RESULTS if ok)
    print("TOTAL %d checks, %d PASS, %d FAIL" % (n, npass, fails))
    print("COUNT CONTRACT: registered 259, executed %d,"
          " match: %s" % (n, n == 259))
    print("TIME %.2f s" % (time.time() - t0))
    return fails


if __name__ == "__main__":
    raise SystemExit(0 if main() == 0 else 1)
