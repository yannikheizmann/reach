#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M007 §6.7 probe 52 (2026-11-19): THE SLIVER LIFTS — the
d = 3 MULTI-CAP SLIVER LAW AT FULL 2-FACE FILM DIMENSION.
Registration: math/notes/M007-probe52-design-draft.md (the
scoping: math/notes/M007-probe52-scoping.md). The genuine
second hand ((λ54), ses_e0c77b020ffeI77KWA5DxQjXkT,
GLM-5.3#low compute-first) reviewed the laws + tables
BEFORE this run: all frozen NUMBERS confirmed (its own
hand re-derivation + its own engine, zero discrepancies);
TWO text blockers corrected with dated notes before the
registration (E1: the R⁴ construction is the HYPOGRAPH
y4 ≤ A ∧ y4 ≤ B — the draft's first text said
"y4 ≥ A, y4 ≥ B", an unbounded LP; E2: the
attainer-boundary law restructured — the candidate
convention + the universal t ≠ 0 face + the t = 0
film-collapse census), plus E3–E5 wording/coverage notes,
all incorporated in the draft.

THE FRAME: box [−2,2]³; A = (x1−2) + t(x3−1); B = x2 − t
(MC5: B = x3 − 1 − t); the base row x2 ≤ 1+t in all
families; TS = (−1/2, −1/4, 0, 1/4, 1/2); s(t) = max over
the region of min(A,B) — VR-1 (region vertices + the A=B
balance-ridge candidates) vs the R⁴ HYPOGRAPH enumeration
(rows y4 ≤ A, y4 ≤ B; maximize y4).

THE FAMILIES (the cap lists; the design draft §2):
  MC0: + x3 ≤ 1/2 + t          (the cap below the crossing)
  MC1: + x3 ≤ 1+t, x3 ≤ 1+t/2  (the per-side binding cap)
  MC2: MC1 + x3 ≤ 1+3t         (the slack cap)
  MC3: + x3 ≤ 1+t, x2 ≤ 1−4t   (the motion-switch death)
  MC4: + x3 ≤ 1+t twice        (the shared-motion control)
  MC5: B = x3−1−t; + x3 ≤ 1+t (coincident), x2 ≤ 1+2t
       (the multi-cap all-quiet collapse)

THE LAWS REGISTERED (the design draft §3, E-corrected):
  L52a the per-side binding-cap law: s⁺ = γ_bind⁺·t²
    (γ_bind⁺ = 1/2 for MC1/MC2: the up-product HALVED);
    the down side the F3b law s⁻ = min(−3t, 1).
  L52b the cap-below-crossing emptiness (MC0): the A-death
    s = t² − t/2 = t(γ_c t + h_c − 1) for 0 < t < 1/2; the
    recovery s = 0 at t = 1/2.
  L52c the motion-switch death (MC3): s = 1 − 5t =
    (γ_bind − b₁)t + Δb₀ for t > t* = 1/5 [E5: the
    pre-switch regime t ∈ (0, 1/5] claimed, un-sampled].
  L52d the shared-motion degeneration (MC4): the single-cap
    F3b law s⁺ = t².
  L52e the slack-cap invisibility (MC2): the region-binding
    slack cap never touches the s-attainer (the census
    differs, the s-table identical to MC1's).
  L52f the multi-cap all-quiet (MC5): s ≡ 0 under the
    coincident cap + the extra x2-cap.
  L52g the dual-sup equality at dim 2: s ==
    min(σA-sup, σB-sup) at all 30 cells [E4: all cap rows
    x1-free; a transversal x1-coupling cap outside scope].
  L52h the attainer-boundary projection [E2 restructure]:
    (a) every VR-1 candidate attainer projects to the
    shadow-polygon boundary (30 cells); (b) the UNIVERSAL
    no-interior law at t ≠ 0 (25 cells); (c) the t = 0
    film-collapse census (MC0–MC4 δ > 0; MC5 δ == 0).

THE FROZEN TABLES (the design draft §4; the
pre-registration spot-check zero catches;
math/p52-preregistration-spotcheck.py + its output):
  s-tables over TS:
    MC0 (1, 3/4, 0, −1/16, 0)
    MC1 (1, 3/4, 0, 1/32, 1/8)
    MC2 (1, 3/4, 0, 1/32, 1/8)
    MC3 (1, 3/4, 0, −1/4, −3/2)
    MC4 (1, 3/4, 0, 1/16, 1/4)
    MC5 (0, 0, 0, 0, 0)
  census (x2max, x3max) per cell and the θ₀ film dims
  (MC0–MC4 dim 2; MC5 dim 1) as encoded below.

COUNT CONTRACT (the draft §5, E2-restructured, frozen):
187 = P52-1 30 + P52-2 30 + P52-3 30 + P52-4a 30 +
P52-4b 25 + P52-4c 6 + P52-5 30 + P52-6 6.
[Correction (p52-0), dated 2026-11-19, pre-registration:
the smoke run caught the contract arithmetic — P52-4b is
24 (6 families × 4 NON-ZERO t), not 25; the FROZEN CONTRACT
is 186 = 30+30+30+30+24+6+30+6. The draft §5 carries the
same dated correction; the face LIST was always correct.]
Exact Fractions ONLY; no numpy, no floats, no randomness;
CPU-first (Apple M1); single process. Any FAIL → preserve
verbatim (-runN-FAILED / -runN-CRASH), diagnose, correct
with a dated (p52-k) note, re-run; never edit a prediction
silently.
"""

import itertools
import time
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))
FAMS = ("MC0", "MC1", "MC2", "MC3", "MC4", "MC5")

BOX = (
    (F(2), F(1), F(0), F(0)),
    (F(2), F(-1), F(0), F(0)),
    (F(2), F(0), F(1), F(0)),
    (F(2), F(0), F(-1), F(0)),
    (F(2), F(0), F(0), F(1)),
    (F(2), F(0), F(0), F(-1)),
)

# the frozen tables (the design draft §4)
HAND_S = {
    "MC0": (F(1), F(3, 4), F(0), F(-1, 16), F(0)),
    "MC1": (F(1), F(3, 4), F(0), F(1, 32), F(1, 8)),
    "MC2": (F(1), F(3, 4), F(0), F(1, 32), F(1, 8)),
    "MC3": (F(1), F(3, 4), F(0), F(-1, 4), F(-3, 2)),
    "MC4": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "MC5": (F(0), F(0), F(0), F(0), F(0)),
}
HAND_CEN = {
    "MC0": ((F(1, 2), F(0)), (F(3, 4), F(1, 4)),
            (F(1), F(1, 2)), (F(5, 4), F(3, 4)),
            (F(3, 2), F(1))),
    "MC1": ((F(1, 2), F(1, 2)), (F(3, 4), F(3, 4)),
            (F(1), F(1)), (F(5, 4), F(9, 8)),
            (F(3, 2), F(5, 4))),
    "MC2": ((F(1, 2), F(-1, 2)), (F(3, 4), F(1, 4)),
            (F(1), F(1)), (F(5, 4), F(9, 8)),
            (F(3, 2), F(5, 4))),
    "MC3": ((F(1, 2), F(1, 2)), (F(3, 4), F(3, 4)),
            (F(1), F(1)), (F(0), F(5, 4)),
            (F(-1), F(3, 2))),
    "MC4": ((F(1, 2), F(1, 2)), (F(3, 4), F(3, 4)),
            (F(1), F(1)), (F(5, 4), F(5, 4)),
            (F(3, 2), F(3, 2))),
    "MC5": ((F(0), F(1, 2)), (F(1, 2), F(3, 4)),
            (F(1), F(1)), (F(5, 4), F(5, 4)),
            (F(3, 2), F(3, 2))),
}
HAND_FILM = {"MC0": 2, "MC1": 2, "MC2": 2, "MC3": 2,
             "MC4": 2, "MC5": 1}

COUNT = (30 + 30 + 30 + 30 + 24 + 6 + 30 + 6)  # 186

CHECKS = []
FAILS = []


def check(name, ok, exp, got):
    CHECKS.append(name)
    if not ok:
        FAILS.append((name, str(exp), str(got)))


def say(*a):
    print(*a, flush=True)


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
        s += m[0][j] * F(-1) ** j * det(sub)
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


def ev(f, x):
    return f[0] + f[1] * x[0] + f[2] * x[1] + f[3] * x[2]


def fam(name, t):
    A = (F(-t) - F(2), F(1), F(0), t)
    B = (F(-t), F(0), F(1), F(0))
    rows = [(F(1) + t, F(0), F(-1), F(0))]
    if name == "MC0":
        rows.append((F(1, 2) + t, F(0), F(0), F(-1)))
    elif name == "MC1":
        rows.append((F(1) + t, F(0), F(0), F(-1)))
        rows.append((F(1) + t / 2, F(0), F(0), F(-1)))
    elif name == "MC2":
        rows.append((F(1) + t, F(0), F(0), F(-1)))
        rows.append((F(1) + t / 2, F(0), F(0), F(-1)))
        rows.append((F(1) + 3 * t, F(0), F(0), F(-1)))
    elif name == "MC3":
        rows.append((F(1) + t, F(0), F(0), F(-1)))
        rows.append((F(1) - 4 * t, F(0), F(-1), F(0)))
    elif name == "MC4":
        rows.append((F(1) + t, F(0), F(0), F(-1)))
        rows.append((F(1) + t, F(0), F(0), F(-1)))
    elif name == "MC5":
        B = (F(-1) - t, F(0), F(0), F(1))
        rows.append((F(1) + t, F(0), F(0), F(-1)))
        rows.append((F(1) + 2 * t, F(0), F(-1), F(0)))
    else:
        raise ValueError(name)
    return A, B, BOX + tuple(rows)


def verts(cons):
    out = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev(f, x) >= 0 for f in cons):
            out.add(x)
    return sorted(out)


def candidates(A, B, cons):
    """VR-1: region vertices + feasible A=B balance-ridge
    points (the balance plane on plane pairs)."""
    out = list(verts(cons))
    bal = (A[0] - B[0], A[1] - B[1], A[2] - B[2], A[3] - B[3])
    for pair in itertools.combinations(range(len(cons)), 2):
        planes = [cons[pair[0]], cons[pair[1]], bal]
        m = [[f[1], f[2], f[3]] for f in planes]
        rhs = [-f[0] for f in planes]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev(f, x) >= 0 for f in cons):
            out.append(x)
    return out


def s_vr1(A, B, cons):
    vals = [min(ev(A, x), ev(B, x))
            for x in candidates(A, B, cons)]
    return max(vals) if vals else None


def s_r4(A, B, cons):
    """The R^4 HYPOGRAPH enumeration: rows y4 <= A, y4 <= B
    (E1: (A0..A3, -1) and (B0..B3, -1)); maximize y4."""
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append(tuple(list(A) + [F(-1)]))
    cons4.append(tuple(list(B) + [F(-1)]))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3],
              cons4[i][4]] for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(m, rhs)
        if y is None:
            continue
        if all((cons4[i][0] + cons4[i][1] * y[0]
                + cons4[i][2] * y[1] + cons4[i][3] * y[2]
                + cons4[i][4] * y[3]) >= 0
               for i in range(len(cons4))):
            if best is None or y[3] > best:
                best = y[3]
    return best


def supX(A, B, cons, which):
    f = A if which == "A" else B
    best = None
    for x in verts(cons):
        v = ev(f, x)
        if best is None or v > best:
            best = v
    return best


def shadow(cons):
    """The (x2,x3)-shadow polygon constraints: the box
    walls + the row traces (all rows x1-free)."""
    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1))]
    for f in cons[6:]:
        g = (f[0] + 2 * f[1], f[2], f[3])
        if (g[1], g[2]) != (F(0), F(0)):
            two.append(g)
    v2 = set()
    for pair in itertools.combinations(range(len(two)), 2):
        m = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        p = solve(m, rhs)
        if p is None:
            continue
        if all(g[0] + g[1] * p[0] + g[2] * p[1] >= 0
               for g in two):
            v2.add(p)
    return sorted(v2), two


def classify(p, two):
    tight = [i for i, g in enumerate(two)
             if g[0] + g[1] * p[0] + g[2] * p[1] == 0]
    if not tight:
        return "interior"
    if len(tight) == 1:
        return "edge"
    return "corner"


def universal_delta(A, B, cons, s, two):
    """The universal face-level interior check: maximize
    the uniform shadow-slack delta over
    {region ∧ A >= s ∧ B >= s ∧ shadow rows >= delta}.
    Returns the max delta (a Fraction)."""
    cons4 = [tuple(list(f) + [F(0)]) for f in cons]
    cons4.append((A[0] - s, A[1], A[2], A[3], F(0)))
    cons4.append((B[0] - s, B[1], B[2], B[3], F(0)))
    for g in two:
        cons4.append((g[0], F(0), g[1], g[2], F(-1)))
    best = None
    for quad in itertools.combinations(range(len(cons4)), 4):
        m = [[cons4[i][1], cons4[i][2], cons4[i][3],
              cons4[i][4]] for i in quad]
        rhs = [-cons4[i][0] for i in quad]
        y = solve(m, rhs)
        if y is None:
            continue
        if all((cons4[i][0] + cons4[i][1] * y[0]
                + cons4[i][2] * y[1] + cons4[i][3] * y[2]
                + cons4[i][4] * y[3]) >= 0
               for i in range(len(cons4))):
            if best is None or y[3] > best:
                best = y[3]
    return best


def film_dim(name):
    """The theta-0 facet film: region ∩ {x1 = 2} ∩ {B0 >= 0}
    at t = 0, as a 2-d polygon in (x2, x3); its dim."""
    A, B, cons = fam(name, F(0))
    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1))]
    for f in cons[6:]:
        g = (f[0] + 2 * f[1], f[2], f[3])
        if (g[1], g[2]) != (F(0), F(0)):
            two.append(g)
    b0 = (B[0], B[2], B[3])  # B0's trace (B has no x1 term)
    if (b0[1], b0[2]) != (F(0), F(0)):
        two.append(b0)
    v2 = set()
    for pair in itertools.combinations(range(len(two)), 2):
        m = [[two[i][1], two[i][2]] for i in pair]
        rhs = [-two[i][0] for i in pair]
        p = solve(m, rhs)
        if p is None:
            continue
        if all(g[0] + g[1] * p[0] + g[2] * p[1] >= 0
               for g in two):
            v2.add(p)
    if not v2:
        return 0
    vs = sorted(v2)
    if len(vs) == 1:
        return 0
    # collinearity: all on one line?
    base = vs[0]
    dirs = set()
    for v in vs[1:]:
        d = (v[0] - base[0], v[1] - base[1])
        if d != (F(0), F(0)):
            dirs.add(d)
    if len(dirs) <= 1:
        return 1
    # > 1 direction: check genuinely 2-d (a non-degenerate
    # pair of directions exists)
    dl = list(dirs)
    for a, b in itertools.combinations(range(len(dl)), 2):
        if dl[a][0] * dl[b][1] - dl[a][1] * dl[b][0] != 0:
            return 2
    return 1


def main():
    t0 = time.time()
    say("M007 PROBE 52 -- the d=3 multi-cap sliver law at")
    say("full 2-face film dimension (registration per the")
    say("design draft; count contract %d)" % COUNT)
    n = 0
    assert COUNT == 186
    for name in FAMS:
        for k, t in enumerate(TS):
            A, B, cons = fam(name, t)
            cell = "%s t=%s" % (name, t)
            # P52-1 the s-table
            s = s_vr1(A, B, cons)
            check("P52-1 %s" % cell, s == HAND_S[name][k],
                  HAND_S[name][k], s)
            n += 1
            # P52-2 VR-1 == R^4 hypograph
            s4 = s_r4(A, B, cons)
            check("P52-2 %s" % cell, s4 == s, s, s4)
            n += 1
            # P52-3 the dual-sup equality
            sa = supX(A, B, cons, "A")
            sb = supX(A, B, cons, "B")
            check("P52-3 %s" % cell, s == min(sa, sb),
                  min(sa, sb), s)
            n += 1
            # P52-4a every VR-1 candidate attainer on the
            # shadow boundary
            verts2, two = shadow(cons)
            bad = [x for x in candidates(A, B, cons)
                   if min(ev(A, x), ev(B, x)) == s
                   and classify((x[1], x[2]), two)
                   == "interior"]
            check("P52-4a %s" % cell, not bad,
                  "no interior candidates", bad)
            n += 1
            # P52-4b/4c the universal face-level check
            d = universal_delta(A, B, cons, s, two)
            if t != 0:
                check("P52-4b %s" % cell, d == 0, 0, d)
                n += 1
            else:
                if name != "MC5":
                    check("P52-4c %s" % cell, d > 0,
                          "delta > 0", d)
                else:
                    check("P52-4c %s" % cell, d == 0, 0, d)
                n += 1
            # P52-5 the census pair
            vs = verts(cons)
            x2m = max(v[1] for v in vs)
            x3m = max(v[2] for v in vs)
            check("P52-5 %s" % cell,
                  (x2m, x3m) == HAND_CEN[name][k],
                  HAND_CEN[name][k], (x2m, x3m))
            n += 1
        # P52-6 the film dim
        fd = film_dim(name)
        check("P52-6 %s film dim" % name,
              fd == HAND_FILM[name], HAND_FILM[name], fd)
        n += 1
    say("checks run: %d (contract %d)" % (n, COUNT))
    if n != COUNT:
        say("COUNT CONTRACT VIOLATION -- verdict FAIL")
        raise SystemExit(1)
    nf = len(FAILS)
    say("PASS %d / %d  FAIL %d" % (n - nf, n, nf))
    if FAILS:
        say("FAILED:")
        for nm, e, g in FAILS:
            say("  -", nm, "| exp", e, "| got", g)
    say("wall-clock: %.1f s" % (time.time() - t0))
    return 0 if nf == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
