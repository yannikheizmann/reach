#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
p52-preregistration-spotcheck.py — THE PRE-REGISTRATION
SPOT-CHECK for M007 probe 52 (the d = 3 multi-cap sliver law
at full 2-face film dimension). A THROWAWAY instrument
(the probe-51 precedent: math/p51-preregistration-
spotcheck.py): it machine-computes the first-hand-derived
tables BELOW so the design draft freezes only
machine-confirmed predictions. NOT the probe engine; the
probe engine (m007_sidefree_probe52.py) is written at the
registration commit with the frozen docstring.

THE FRAME (the probe-17 F3 skeleton, the (λ14) lift):
  box [−2,2]³; A = x₁ + t·x₃ − t − 2 (the facet rider with
  the x₃-tilt: A = (x₁−2) + t(x₃−1)); B = x₂ − t (the
  crossing plane x₂ = t; the crossing LINE {x₁=2, x₂=t});
  the base x₂-cap x₂ ≤ 1+t in all families; TS = (−1/2,
  −1/4, 0, 1/4, 1/2). s(t) = max over the region of
  min(A, B) — VR-1 (region vertices + the A=B balance
  points) cross-checked by the direct R⁴ epigraph
  enumeration.

THE FAMILIES + THE FIRST-HAND TABLES (to be machine-
checked here; every discrepancy = a pre-freeze catch):

  MC0 (the cap below the crossing — the up side dies):
    extra cap x₃ ≤ 1/2 + t.  s: (1, 3/4, 0, −1/16, 0)
    [t<0: the down reach min(−3t, 1); t>0: the A-death
    s = t² − t/2 = t(γ_c t + h_c − 1) with h_c = 1/2,
    γ_c = 1; at t = 1/2 the cap plane reaches the
    crossing plane: s = 0]
  MC1 (the per-side binding cap): caps x₃ ≤ 1+t and
    x₃ ≤ 1 + t/2.  s: (1, 3/4, 0, 1/32, 1/8)
    [t>0: the up-product γ_bind t² = t²/2]
  MC2 (the slack cap): MC1's caps + x₃ ≤ 1+3t (binds the
    region for t<0, NEVER the s-attainer).  s: SAME as
    MC1: (1, 3/4, 0, 1/32, 1/8)
  MC3 (the motion switch + the emptiness death): caps
    x₃ ≤ 1+t; x₂ ≤ 1+t; x₂ ≤ 1−4t.  s: (1, 3/4, 0,
    −1/4, −3/2)  [t>1/5: the B-death s = 1−5t =
    (γ_bind − b₁)t + Δb₀]
  MC4 (the shared-motion degeneration): x₃ ≤ 1+t twice.
    s: (1, 3/4, 0, 1/16, 1/4)  [the single-cap F3b law]
  MC5 (the multi-cap all-quiet collapse): B = x₃ − 1 − t
    (the F3c B); caps x₃ ≤ 1+t (coincident) + x₂ ≤ 1+t +
    x₂ ≤ 1+2t.  s ≡ 0 at all five t: (0,0,0,0,0)

THE CROSS-LAWS (hand-derived, checked here):
  (X1) THE DUAL-SUP EQUALITY AT DIM 2: s == min(σA-sup,
       σB-sup) at ALL 30 cells (the probe-51 dim ≤ 1 law
       extended to the full-dim films).
  (X2) THE ATTAINER-BOUNDARY PROJECTION: every VR-1
       attainer's (x₂,x₃) lies ON THE BOUNDARY of the
       region's (x₂,x₃)-shadow polygon (a vertex or an
       edge point) — the (λ14) gap-(i) corroboration.
  (X3) THE CENSUS: the binding-cap classification per
       cell (which family cap gives the region's x₂-max
       and x₃-max).
"""

import itertools
from fractions import Fraction as F

TS = (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2))

BOX = (
    (F(2), F(1), F(0), F(0)),
    (F(2), F(-1), F(0), F(0)),
    (F(2), F(0), F(1), F(0)),
    (F(2), F(0), F(-1), F(0)),
    (F(2), F(0), F(0), F(1)),
    (F(2), F(0), F(0), F(-1)),
)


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
    A = (F(-t) - F(2), F(1), F(0), t)      # (x1-2)+t(x3-1)
    B = (F(-t), F(0), F(1), F(0))          # x2 - t
    rows = [(F(1) + t, F(0), F(-1), F(0))]  # x2 <= 1+t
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
        B = (F(-1) - t, F(0), F(0), F(1))  # x3 - 1 - t
        rows.append((F(1) + t, F(0), F(0), F(-1)))  # coincident
        rows.append((F(1) + 2 * t, F(0), F(-1), F(0)))
    else:
        raise ValueError(name)
    return A, B, BOX + tuple(rows), tuple(rows[1:])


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


def attainers(A, B, cons):
    """VR-1: the argmax candidates = region vertices + the
    feasible A=B balance points on plane pairs."""
    out = []
    for x in verts(cons):
        out.append(x)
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
    vals = [min(ev(A, x), ev(B, x)) for x in attainers(A, B, cons)]
    return max(vals) if vals else None


def s_r4(A, B, cons):
    """The direct R^4 epigraph K_t-vertex max (independent)."""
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
        if all((cons4[i][0] + cons4[i][1] * y[0] + cons4[i][2] * y[1]
                + cons4[i][3] * y[2] + cons4[i][4] * y[3]) >= 0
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


HAND = {
    "MC0": (F(1), F(3, 4), F(0), F(-1, 16), F(0)),
    "MC1": (F(1), F(3, 4), F(0), F(1, 32), F(1, 8)),
    "MC2": (F(1), F(3, 4), F(0), F(1, 32), F(1, 8)),
    "MC3": (F(1), F(3, 4), F(0), F(-1, 4), F(-3, 2)),
    "MC4": (F(1), F(3, 4), F(0), F(1, 16), F(1, 4)),
    "MC5": (F(0), F(0), F(0), F(0), F(0)),
}


def shadow_boundary(cons):
    """The (x2,x3)-shadow polygon of the region: its vertex
    set + edge segments (as explicit vertex pairs)."""
    polys = set()
    for trio in itertools.combinations(range(len(cons)), 3):
        m = [[cons[i][1], cons[i][2], cons[i][3]] for i in trio]
        rhs = [-cons[i][0] for i in trio]
        x = solve(m, rhs)
        if x is None:
            continue
        if all(ev(f, x) >= 0 for f in cons):
            polys.add((x[1], x[2]))
    verts2 = sorted(polys)
    # the shadow polygon = the 2-d projection of the 3-d
    # polytope: its vertices are the projections of the
    # silhouette. For these frames the shadow is the box
    # square cut by the (x2,x3)-traces of the cap rows: we
    # compute it directly as the 2-d polygon
    # {box(x2,x3)} ∩ {row traces}, then take its vertices.
    two = [(F(2), F(1), F(0)), (F(2), F(-1), F(0)),
           (F(2), F(0), F(1)), (F(2), F(0), F(-1))]
    for f in cons[6:]:
        g = (f[0] + 2 * f[1], f[2], f[3])  # x1 is free: the
        # row's trace on the shadow = itself (rows have no
        # x1 dependence in these families)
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


def on_boundary(p, verts2, two):
    """Is p a vertex of the shadow, or on one of its edges?"""
    if p in verts2:
        return "vertex"
    # on an edge: on the boundary = some constraint tight AND
    # p inside; an EDGE point: exactly one constraint tight
    tight = [i for i, g in enumerate(two)
             if g[0] + g[1] * p[0] + g[2] * p[1] == 0]
    if len(tight) == 1 and all(
            g[0] + g[1] * p[0] + g[2] * p[1] > 0
            for i, g in enumerate(two) if i != tight[0]):
        return "edge"
    if len(tight) >= 2:
        return "corner"
    return "interior"


def main():
    print("P52 PRE-REGISTRATION SPOT-CHECK (throwaway)")
    ncatch = 0
    for name in ("MC0", "MC1", "MC2", "MC3", "MC4", "MC5"):
        print("--", name)
        for k, t in enumerate(TS):
            A, B, cons, _ = fam(name, t)
            s1 = s_vr1(A, B, cons)
            s2 = s_r4(A, B, cons)
            if s1 != s2:
                print("   VR1/R4 MISMATCH at t=%s: %s vs %s"
                      % (t, s1, s2))
                ncatch += 1
            h = HAND[name][k]
            tag = "OK " if s1 == h else "CATCH"
            if s1 != h:
                ncatch += 1
            print("   t=%-5s s=%-8s hand=%-8s %s"
                  % (str(t), str(s1), str(h), tag))
            # X1: the dual-sup equality
            sa = supX(A, B, cons, "A")
            sb = supX(A, B, cons, "B")
            m = min(sa, sb)
            if s1 != m:
                print("   X1 DUAL-SUP MISMATCH: s=%s min(sA,sB)=%s"
                      " (sA=%s sB=%s)" % (s1, m, sa, sb))
                ncatch += 1
            # X2: the attainer-boundary projection
            verts2, two = shadow_boundary(cons)
            for x in attainers(A, B, cons):
                if min(ev(A, x), ev(B, x)) == s1:
                    cls = on_boundary((x[1], x[2]), verts2, two)
                    if cls == "interior":
                        print("   X2 INTERIOR ATTAINER at t=%s: %s"
                              % (t, x))
                        ncatch += 1
            # X3: the census (the region's x2-max / x3-max)
            x2max = max(v[1] for v in verts(cons))
            x3max = max(v[2] for v in verts(cons))
            print("      census t=%s: x2max=%s x3max=%s"
                  % (str(t), str(x2max), str(x3max)))
    print("TOTAL CATCHES:", ncatch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
