#!/usr/bin/env python3
"""H019 part-(b) witness check #1 (orchestrator, first-hand, seconds):
the flat-star generator max(0, x, -y) on the concurrent triple
{x = 0, y = 0, x + y = 0} has a NONZERO FLAT COMPONENT.

Basis-free formulation (no canonical-generator choice needed —
that is L3's open derivation obligation): a continuous PWL f on
box B, affine on the cells of arrangement A, lies in the hinge span
span{1, x, y, |l_i|} IFF the exact overdetermined system
    f(q) = a + b*qx + c*qy + sum_i d_i * |l_i(q)|
is consistent, with constraint points q = all vertices + the
vertex-centroid of every cell (f and the basis are affine on each
closed cell, so per-cell point constraints suffice; redundancy is
harmless for an exact consistency check).

PRE-COMMITTED BARS (frozen by the H019 record's own part-(b) spec
before any run):
- WITNESS (the record's hand-verified generator): g = max(0,x,-y)
  must be OUTSIDE the hinge span (inconsistent system) — its jump
  across x=0 is (1,0) on the y>0 ray and 0 on the y<0 ray, which no
  hinge combination can produce. FAIL here = the flat expansion's
  core picture is wrong at its own witness.
- POSITIVE CONTROL: f = |x| + |y| must be INSIDE the hinge span
  (d = (1, 1, 0)); also f = 2|x+y| - |x| (d = (-1, 0, 2)).
- SANITY: dim of the hinge span realized on the constraint system
  (rank of the basis-side matrix) must be <= n + 3 = 6, and for
  this concurrent arrangement the FULL space S(A,B) has dim 7
  (battery-measured), so a consistent witness would also confirm
  the flat complement is exactly 1-dimensional here.
"""
import itertools
from fractions import Fraction as F

M = F(4)
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]


def cell_vertices(lines, combo):
    """All boundary-pair vertices feasible for the (closed) sign
    region, deduped; None if the region is empty."""
    cons = []
    for (a, b, c), s in zip(lines, combo):
        cons.append((a, b, c) if s else (-a, -b, -c))
    cons = cons + BOX
    pts = []
    n = len(cons)
    for i in range(n):
        for j in range(i + 1, n):
            (A1, B1, C1), (A2, B2, C2) = cons[i], cons[j]
            det = A1 * B2 - A2 * B1
            if det == 0:
                continue
            x = ((-C1) * B2 - B1 * (-C2)) / det
            y = (A1 * (-C2) - (-C1) * A2) / det
            if all(A * x + B * y + C >= 0 for (A, B, C) in cons):
                pts.append((x, y))
    return list(dict.fromkeys(pts))


def full_cells(lines):
    out = []
    for combo in itertools.product((0, 1), repeat=len(lines)):
        pts = cell_vertices(lines, combo)
        full = False
        for a, b, c in itertools.combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            cen = (sum(p[0] for p in pts) / len(pts),
                   sum(p[1] for p in pts) / len(pts))
            out.append((combo, pts + [cen]))
    return out


def hinge_consistent(lines, f):
    """Exact consistency of f(q) = a + b qx + c qy + sum d_i|l_i(q)|
    over all cell vertices + centroids. Returns (consistent, rank,
    n_equations)."""
    cells = full_cells(lines)
    n = len(lines)
    ncols = 3 + n
    rows = []
    for combo, pts in cells:
        for (qx, qy) in pts:
            basis = [F(1), qx, qy]
            for (a, b, c) in lines:
                basis.append(abs(a * qx + b * qy + c))
            rows.append((basis, f(qx, qy)))
    # exact consistency: row-reduce the augmented matrix
    mat = [list(r[0]) + [r[1]] for r in rows]
    rk = 0
    col = 0
    nr = len(mat)
    while rk < nr and col < ncols:
        piv = None
        for r in range(rk, nr):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        for r in range(nr):
            if r != rk and mat[r][col] != 0:
                fctr = mat[r][col] / pv
                for cc in range(col, ncols + 1):
                    mat[r][cc] -= fctr * mat[rk][cc]
        rk += 1
        col += 1
    # rank of the basis side vs augmented
    rk_aug = rk
    # recompute basis-side rank separately
    mat2 = [r[0] for r in rows]
    rk2 = 0
    col = 0
    nr2 = len(mat2)
    while rk2 < nr2 and col < ncols:
        piv = None
        for r in range(rk2, nr2):
            if mat2[r][col] != 0:
                piv = r
                break
        if piv is None:
            col += 1
            continue
        mat2[rk2], mat2[piv] = mat2[piv], mat2[rk2]
        pv = mat2[rk2][col]
        for r in range(rk2 + 1, nr2):
            if mat2[r][col] != 0:
                fctr = mat2[r][col] / pv
                for cc in range(col, ncols):
                    mat2[r][cc] -= fctr * mat2[rk2][cc]
        rk2 += 1
        col += 1
    # inconsistent iff some row is 0 = ... = 0 | rhs != 0
    inconsistent = False
    for row in mat:
        if all(v == 0 for v in row[:ncols]) and row[ncols] != 0:
            inconsistent = True
    return (not inconsistent), rk2, len(rows)


LINES = [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
         (F(1), F(1), F(0))]   # x=0, y=0, x+y=0 (Fractions: exact)


def main():
    print(f"arrangement: {{x=0, y=0, x+y=0}} on box [-{M},{M}]^2 "
          f"(concurrent triple at the origin; battery dim S = 7)")

    def g(qx, qy):
        return max(F(0), qx, -qy)

    def ctrl1(qx, qy):
        return abs(qx) + abs(qy)

    def ctrl2(qx, qy):
        return 2 * abs(qx + qy) - abs(qx)

    fails = []
    for name, fn, expect in (
            ("WITNESS max(0,x,-y)", g, False),
            ("CONTROL |x|+|y|", ctrl1, True),
            ("CONTROL 2|x+y|-|x|", ctrl2, True)):
        ok, rank, neq = hinge_consistent(LINES, fn)
        verdict = "IN hinge span" if ok else "OUTSIDE hinge span"
        passed = (ok == expect)
        print(f"{name:24s} -> {verdict:20s} (basis rank {rank}, "
              f"{neq} exact equations)  "
              f"[{'PASS' if passed else 'FAIL'}]")
        if not passed:
            fails.append(name)

    print()
    if fails:
        print(f"WITNESS CHECK: FAILURES {fails}")
        raise SystemExit(1)
    print("WITNESS CHECK: witness OUTSIDE the hinge span (nonzero flat "
          "component, exactly as the record's hand derivation predicts); "
          "both positive controls IN span — the flat complement at this "
          "triple is confirmed real and the checker is red/green "
          "self-validated.")


if __name__ == "__main__":
    main()
