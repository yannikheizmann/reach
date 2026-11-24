#!/usr/bin/env python3
"""H019 L1/L2 dimension battery (orchestrator, first-hand, seconds).

Implements the H019 record's own cheapest-test part (a) exactly
(hypotheses/H019-flat-expansion-spline-normal-form.md): for small
line arrangements on the rational box B = [-2,2]^2, compute
dim S(A,B) — the vector space of continuous PWL functions on B,
affine on each cell of A — by EXACT constraint counting (per-cell
affine unknowns, 2 exact continuity constraints per nondegenerate
shared edge, exact-Fraction Gaussian elimination) and compare to
the L1/L2 formula dim = n + 3 + sum_F (k_F - 2) (flats = points
where >= 3 lines concur).

PRE-COMMITTED BARS (frozen by the H019 record's battery spec +
this battery's own header, before any run):
- L1: every SIMPLE case (no concurrence: n1, n2-general,
  n3-general, n3-parallel [orchestrator-added case], n4-general)
  must give EXACTLY n + 3. Any deviation kills L1 at seed.
- L2: the 3-concurrent case must give EXACTLY n + 3 + 1 = 7, and
  n4-triple EXACTLY 8. Any deviation kills L2 at seed.
- DESCRIPTIVE (no bar; the record does not address these): the
  n3-concurrent-outside-box case — all three lines concur at
  (3,3), OUTSIDE the box; inside the box they never meet.
  Formula-with-all-flats says 7, formula-with-in-box-flats says 6.
  The measured value determines which reading L1/L2's final
  statement must carry; both outcomes are informative, neither is
  pre-judged.

Green self-check built in: n1 must give 4 (hand-verified in the
H019 adjudication).
"""
import itertools
from fractions import Fraction as F

M = F(2)
BOX = [(F(1), F(0), M), (F(-1), F(0), M), (F(0), F(1), M),
       (F(0), F(-1), M)]          # A.x + B.y + C >= 0 (box)


def line_points(a, b, c):
    """Two distinct exact points on a.x + b.y + c = 0."""
    if b != 0:
        return ((F(0), -c / b), (F(1), -(a + c) / b))
    assert a != 0
    return ((-c / a, F(0)), (-c / a, F(1)))


def cons_for(lines, combo):
    """Oriented >=-constraints: bit 1 -> line >= 0, bit 0 -> <= 0."""
    cs = []
    for (a, b, c), s in zip(lines, combo):
        if s:
            cs.append((a, b, c))
        else:
            cs.append((-a, -b, -c))
    return cs + BOX


def cells_of(lines):
    """Nonempty AND full-dimensional (2D) sign-combo cells: a cell of
    a line arrangement restricted to the box must have a 2D interior.
    We collect all feasible boundary-pair vertices; the cell is 2D iff
    its feasible vertex set contains 3 non-collinear points (the
    centroid of a full-dimensional polytope's vertices is interior)."""
    out = []
    for combo in itertools.product((0, 1), repeat=len(lines)):
        cons = cons_for(lines, combo)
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
        pts = list(dict.fromkeys(pts))
        full = False
        for a, b, c in itertools.combinations(pts, 3):
            if (b[0] - a[0]) * (c[1] - a[1]) - \
               (b[1] - a[1]) * (c[0] - a[0]) != 0:
                full = True
                break
        if full:
            out.append(combo)
    return out


def shared_edge_nondeg(lines, combo, i):
    """Cell `combo` vs the combo with bit i flipped: is the shared
    face on line i a NONDEGENERATE segment? 1D exact interval
    intersection of line i with the cell's other constraints."""
    a, b, c = lines[i]
    p0, _ = line_points(a, b, c)
    d = (-b, a)                    # direction along the line
    cons = cons_for(lines, combo)
    lo, hi = None, None
    for k, (A, B, C) in enumerate(cons):
        if k == i:
            continue               # line i's own constraint (flip)
        # (A,B,C).(p0 + t d) + C >= 0
        lhs = A * d[0] + B * d[1]
        rhs = -(A * p0[0] + B * p0[1] + C)
        if lhs == 0:
            if rhs > 0:
                return False       # constraint constant < 0 along the
            continue               # line: no shared segment
        t = rhs / lhs
        if lhs > 0:
            lo = t if lo is None else max(lo, t)
        else:
            hi = t if hi is None else min(hi, t)
    if lo is None and hi is None:
        return True                # whole line feasible (can't happen in box)
    if lo is None or hi is None:
        # one-sided: clipped by box? box constraints are included,
        # so both bounds must bind; treat unbounded as degenerate-safe
        return False if (lo is None and hi is not None) or \
            (hi is None and lo is not None) else True
    return hi > lo


def rank_exact(rows, ncols):
    """Exact-Fraction Gaussian elimination rank."""
    mat = [r[:] for r in rows]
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
        for r in range(rk + 1, nr):
            f = mat[r][col] / pv
            if f:
                for cc in range(col, ncols):
                    mat[r][cc] -= f * mat[rk][cc]
        rk += 1
        col += 1
    return rk


def dim_S(lines):
    cells = cells_of(lines)
    idx = {c: k for k, c in enumerate(cells)}
    ncell = len(cells)
    rows = []
    nedges = 0
    for ci, combo in enumerate(cells):
        for i in range(len(lines)):
            if combo[i] == 0:
                continue
            other = combo[:i] + (0,) + combo[i + 1:]
            if other not in idx:
                continue
            oj = idx[other]
            # each edge is generated exactly once, from the bit-1
            # side; no dedup needed (an earlier `oj < ci` guard here
            # wrongly skipped EVERY edge — lexicographic flips always
            # lower the index)
            if not shared_edge_nondeg(lines, combo, i):
                continue
            nedges += 1
            p1, p2 = line_points(*lines[i])
            for p in (p1, p2):
                row = [F(0)] * (3 * ncell)
                row[3 * ci] = p[0]
                row[3 * ci + 1] = p[1]
                row[3 * ci + 2] = F(1)
                row[3 * oj] = -p[0]
                row[3 * oj + 1] = -p[1]
                row[3 * oj + 2] = F(-1)
                rows.append(row)
    rk = rank_exact(rows, 3 * ncell)
    return 3 * ncell - rk, ncell, nedges


def flats(lines, inbox_only):
    """Concurrence classes: points where >= 3 lines meet."""
    n = len(lines)
    pts = {}
    for i, j in itertools.combinations(range(n), 2):
        (a1, b1, c1), (a2, b2, c2) = lines[i], lines[j]
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = ((-c1) * b2 - b1 * (-c2)) / det
        y = (a1 * (-c2) - (-c1) * a2) / det
        if inbox_only and (abs(x) > M or abs(y) > M):
            continue
        ks = [k for k in range(n)
              if lines[k][0] * x + lines[k][1] * y + lines[k][2] == 0]
        if len(ks) >= 3:
            pts[(x, y)] = len(ks)
    return pts


CASES = [
    # (name, lines, BAR)   BAR = pre-committed expected dim, or None
    ("n1", [(1, 0, 0)], 4),
    ("n2-general", [(1, 0, 0), (0, 1, 0)], 5),
    ("n3-general", [(1, 0, 0), (0, 1, 0), (1, 1, -1)], 6),
    ("n3-parallel",
     [(1, 0, 0), (1, 0, F(-1, 2)), (1, 0, -1)], 6),
    ("n3-concurrent", [(1, 0, 0), (0, 1, 0), (1, 1, 0)], 7),
    ("n4-general",
     [(1, 0, 0), (0, 1, 0), (1, 1, -1), (1, -1, -3)], 7),
    ("n4-triple",
     [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, -1)], 8),
    ("n3-concurrent-outside-box",
     # three lines concurring at (3,3) — OUTSIDE the box — but ALL
     # crossing the box: y = x, y = 2x - 3, x - 2y + 3 = 0
     [(1, -1, 0), (2, -1, -3), (1, -2, 3)], None),
]

fails = []
print(f"box = [-{M},{M}]^2; exact Fractions throughout\n")
for name, lines, bar in CASES:
    # EXACTNESS GUARD (2026-11-21: the first version divided int
    # coefficients -> silent floats; dyadic test values kept it
    # accidentally exact; coerce ALL coefficients to Fractions so
    # the arithmetic is exact by construction)
    lines = [tuple(F(v) for v in ln) for ln in lines]
    n = len(lines)
    dim, ncell, nedges = dim_S(lines)
    f_all = n + 3 + sum(k - 2 for k in flats(lines, False).values())
    f_in = n + 3 + sum(k - 2 for k in flats(lines, True).values())
    fl_all = flats(lines, False)
    fl_in = flats(lines, True)
    tag = ""
    if bar is not None:
        ok = dim == bar
        tag = "PASS" if ok else "FAIL"
        if not ok:
            fails.append(name)
        extra = f"  BAR={bar}"
    else:
        tag = "DESC"
        extra = ""
    print(f"{name:28s} n={n} cells={ncell} edges={nedges} "
          f"dim={dim}  formula(all-flats)={f_all} "
          f"formula(in-box-flats)={f_in}{extra}  [{tag}]")
    if fl_all:
        print(f"{'':28s} flats(all): "
              f"{ {str(p): k for p, k in fl_all.items()} }"
              f"  in-box: {len(fl_in)}")

print()
if fails:
    print(f"BATTERY: {len(fails)} FAILURES -> L1/L2 KILLED at seed: "
          f"{fails}")
    raise SystemExit(1)
print("BATTERY: ALL PRE-COMMITTED BARS PASS — L1 (simple => n+3, "
      "incl. the parallel case) and L2 (k-fold concurrence adds "
      "k-2) CORROBORATED at exact-arithmetic seed grade.")
