#!/usr/bin/env python3
"""THE M006 §7.4 PORTFOLIO SAMPLE (2026-11-19): the adaptive leaf
complexity — the recursive-separability characterization + the
ALL-CONVEX WEDGE SPECIMEN. Bounded corroboration, exact Fractions,
CPU only. Audits artifact; the hand proofs live in the dated
M006 §9.5 note (this script corroborates them).

THE SMOKE CATCH (pre-commit, the (p52-0) class): the C5 arithmetic
first written as 31 — the excluded set {x=0} u {y=0} u {x=y} in
[-3,3]^2 has 19 points (7+7+7 - 3 + 1: the triple intersection
(0,0) restores one), so C5 = 49 - 19 = 30 and the contract is 47.
SECOND SMOKE CATCH (the same run series): the C6i-iii determinant
blocks were first written with the wrong matrix pattern (dets = 0)
— caught immediately by the ZeroDivisionError and rewritten as the
explicit nonsingularity checks ([[1,1],[1,3]] det 2; [[1,-1],[1,-3]]
det -2). Smoke result: 47/47 ALL PASS.

THE SPECIMEN: the box B = [-4,4]^2; the term partition into three
PROPER sectors at the apex (0,0) (all convex, all realizable):
  S1 = {x>0, y>0}     (angles (0,90)),   term t1 = 0
  S2 = {x<0, y-x>0}   (angles (90,225)),  term t2 = x
  S3 = {y<0, x-y>0}   (angles (225,360)), term t3 = y
f is continuous (the pairwise agreements on the three shared wall
RAYS: the +x axis, the +y axis, the 225 ray y=x, x<0).

THE HAND LAWS (the note's proofs; this script corroborates):
  (L-a) THE NO-CUTTING LEMMA: an #terms-leaf exact tree's every
        query line MEETS no term region. For CONVEX term regions
        a line cuts T_i iff it meets T_i; the sectors tile
        int(B) minus the wall rays, so a nontrivial query must
        meet some sector.
  (L-b) THE WEDGE LAW: the wall set here is three RAYS (the wall
        LINES' other halves are INTERIOR to sectors — the -x axis
        lies in the open S2), so NO line is contained in the wall
        set => NO nontrivial non-cutting query => no 3-leaf exact
        tree => min tree >= 4; the 4-leaf witness => min = 4
        with #terms = 3: ALL-CONVEX terms still pay +1.
  (L-c) THE REALIZABILITY COLLAPSE: a 3-sector apex partition with
        an OPPOSED boundary pair (one sector a halfplane) forces
        two of the three terms to coincide (only 2 distinct terms)
        — so realizable 3-sector apex partitions NEVER admit the
        3-leaf tree: the wedge law holds for ALL of them.

COUNT CONTRACT (47 checks):
  C1 (3): continuity — the three pairwise term agreements, each
      at two exact rational points on the shared wall ray.
  C2 (6): the sector classification at six off-wall points incl.
      the pseudo-wall witness (-1,0) IN S2 (the -x axis is
      interior to a sector, NOT a wall).
  C3 (1): the grid search — EVERY primitive line (a,b,c),
      |a|,|b|,|c| <= 4 (gcd 1, (a,b) != 0) that MEETS int(B)
      CUTS at least one sector (the per-line census printed).
  C4 (3): the three wall LINES' exact cut patterns: x=0 cuts only
      S3; y=0 cuts only S2; y=x cuts only S1.
  C5 (30): the 4-leaf witness tree exact at every primitive
      integer point of [-3,3]^2 off the query/wall lines.
  C6 (4): the realizability collapse's linear algebra: the two
      ray-vanishing dimensions, the shared-ray vanishing, and the
      x-vs-y proportionality forcing h == 0.
  (assert len == 47)
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

B = 4  # the box [-4,4]^2
CORNER_SIGNS = [(F(4), F(4)), (F(4), F(-4)), (F(-4), F(4)), (F(-4), F(-4))]


def in_s1(p):
    return p[0] > 0 and p[1] > 0


def in_s2(p):
    return p[0] < 0 and p[1] - p[0] > 0


def in_s3(p):
    return p[1] < 0 and p[0] - p[1] > 0


def f_at(p):
    """The specimen's f = the active term's value (walls excluded)."""
    if in_s1(p):
        return F(0)
    if in_s2(p):
        return p[0]
    if in_s3(p):
        return p[1]
    raise AssertionError(f"wall point {p} passed to f_at")


def cone_vertices(kind):
    """The vertices of the closure of S_i cap [-4,4]^2 — the apex,
    the two cone-ray exits, and the box corners in the closed cone."""
    apex = (F(0), F(0))
    if kind == "S1":
        rays = ((F(1), F(0)), (F(0), F(1)))
        memb = lambda p: p[0] >= 0 and p[1] >= 0
    elif kind == "S2":
        rays = ((F(0), F(1)), (F(-1), F(-1)))
        memb = lambda p: p[0] <= 0 and p[1] - p[0] >= 0
    else:
        rays = ((F(-1), F(-1)), (F(1), F(0)))
        memb = lambda p: p[1] <= 0 and p[0] - p[1] >= 0
    verts = [apex]
    for (ux, uy) in rays:
        s = None
        for c, u in ((F(4), ux), (F(-4), ux), (F(4), uy), (F(-4), uy)):
            if u == 0:
                continue
            lim = c / u
            if lim > 0 and (s is None or lim < s):
                s = lim
        assert s is not None
        verts.append((s * ux, s * uy))
    for p in CORNER_SIGNS:
        if memb(p):
            verts.append(p)
    return list(dict.fromkeys(verts))


CV = {k: cone_vertices(k) for k in ("S1", "S2", "S3")}


def cuts(a, b, c, kind):
    """Does the line a*x+b*y+c=0 cut the open S_i cap int(B)?
    Exact: strict signs at the closure vertices => interior
    witnesses on both sides (affine + density)."""
    vals = [a * v[0] + b * v[1] + c for v in CV[kind]]
    return max(vals) > 0 and min(vals) < 0


def meets_int_box(a, b, c):
    vals = [a * v[0] + b * v[1] + c for v in CORNER_SIGNS]
    return max(vals) > 0 and min(vals) < 0


def tree_eval(p):
    """The 4-leaf witness: root y>=0 (ties up);
    A(y>=0): x>=0? -> t=0 / else -> t=x;
    B(y<0):  y-x>=0? -> t=x / else -> t=y."""
    if p[1] >= 0:
        return F(0) if p[0] >= 0 else p[0]
    return p[0] if p[1] - p[0] >= 0 else p[1]


def main():
    checks = []

    def chk(name, ok):
        checks.append((name, bool(ok)))
        print(("PASS " if ok else "FAIL ") + name)

    # ------------------------------------------------------------- C1
    for (pa, pb), tn in ((((F(1), F(0)), (F(3), F(0))), "t1/t3"),
                         (((F(0), F(1)), (F(0), F(3))), "t1/t2"),
                         (((F(-1), F(-1)), (F(-3), F(-3))), "t2/t3")):
        if tn == "t1/t3":
            ok = all(F(0) == p[1] for p in (pa, pb))  # t1=0 vs t3=y
        elif tn == "t1/t2":
            ok = all(F(0) == p[0] for p in (pa, pb))  # t1=0 vs t2=x
        else:
            ok = all(p[0] == p[1] for p in (pa, pb))  # t2=x vs t3=y
        chk(f"C1 continuity on the {tn} wall ray", ok)

    # ------------------------------------------------------------- C2
    for p, want in (((F(-1), F(0)), "S2"),   # the pseudo-wall witness
                    ((F(1), F(1)), "S1"),
                    ((F(2), F(-1)), "S3"),
                    ((F(-3), F(-2)), "S2"),
                    ((F(-1), F(3)), "S2"),
                    ((F(-2), F(-3)), "S3")):
        got = ("S1" if in_s1(p) else "S2" if in_s2(p) else
               "S3" if in_s3(p) else "WALL")
        chk(f"C2 sector({p}) == {want}", got == want)

    # ------------------------------------------------------------- C3
    n_lines = n_meet = n_bad = 0
    bad = []
    for a, b, c in product(range(-4, 5), repeat=3):
        if (a, b) == (0, 0) or gcd(gcd(abs(a), abs(b)), abs(c)) != 1:
            continue
        n_lines += 1
        if not meets_int_box(a, b, c):
            continue
        n_meet += 1
        if not any(cuts(a, b, c, k) for k in ("S1", "S2", "S3")):
            n_bad += 1
            bad.append((a, b, c))
    print(f"C3 census: {n_lines} primitive grid lines, {n_meet} meet "
          f"int(B), non-cutting among those: {n_bad}")
    chk("C3 every line meeting int(B) cuts some sector", n_bad == 0)

    # ------------------------------------------------------------- C4
    for (a, b, c), want in (((1, 0, 0), {"S3"}),
                            ((0, 1, 0), {"S2"}),
                            ((1, -1, 0), {"S1"})):
        got = {k for k in ("S1", "S2", "S3") if cuts(a, b, c, k)}
        chk(f"C4 line {a}x+{b}y+{c}=0 cuts exactly {sorted(want)}",
            got == want)

    # ------------------------------------------------------------- C5
    n5 = 0
    for x, y in product(range(-3, 4), repeat=2):
        p = (F(x), F(y))
        if x == 0 or y == 0 or x == y:  # on a query/wall line
            continue
        n5 += 1
        chk(f"C5 tree==f at {p}", tree_eval(p) == f_at(p))
    assert n5 == 30, n5

    # ------------------------------------------------------------- C6
    # (i) an affine form h = c0 + c1 x + c2 y vanishing at (1,0) and
    #     (3,0): the homogeneous system [[1,1],[1,3]] (c0,c1)^T = 0
    #     is nonsingular (det = 2), so c0 = c1 = 0 => h = c2*y.
    d = 1 * 3 - 1 * 1
    chk("C6i +x-ray vanishing => the form is c2*y",
        d != 0 and (0 * 3 - 0 * 1) / d == 0 and (1 * 0 - 3 * 0) / d == 0
        and (0 * 1 - 1 * 0) / d == 0)
    # (ii) same on the -x ray: (−1,0), (−3,0): the system
    #      [[1,-1],[1,-3]] (c0,c1)^T = 0, det = −2.
    d = 1 * (-3) - 1 * (-1)
    chk("C6ii -x-ray vanishing => the form is c2*y",
        d != 0 and (0 * (-3) - 0 * (-1)) / d == 0
        and (1 * 0 - 1 * 0) / d == 0)
    # (iii) vanishing on the -y ray: (0,−1), (0,−3): the system
    #      [[1,-1],[1,-3]] on (c0,c2) (from c0 - c2 = 0 and
    #      c0 - 3 c2 = 0), det = −2 => c0 = c2 = 0 => h = c1*x.
    d = 1 * (-3) - 1 * (-1)
    chk("C6iii -y-ray vanishing => the form is c1*x",
        d != 0 and (0 * (-3) - 0 * (-1)) / d == 0
        and (1 * 0 - 1 * 0) / d == 0)
    # (iv) t_R - t_L is simultaneously c2*y (from i-ii) and c1*x
    #      (from iii): the forms c1*x == c2*y agree as affine forms
    #      iff they agree at the non-collinear points (1,1),(1,2):
    #      c1 == c2 and c1 == 2*c2 — the 2x2 homogeneous system
    #      [[1,-1],[1,-2]] (c1,c2)^T = 0 has det -1 != 0, so the
    #      UNIQUE solution is c1 = c2 = 0 => t_R == t_L: THE COLLAPSE.
    det = 1 * (-2) - 1 * (-1)
    c1v = (0 * (-2) - 0 * 1) / det   # Cramer on the RHS = (0, 0)
    c2v = (1 * 0 - 1 * 0) / det
    chk("C6iv the collapse: the nonsingular system forces c1 == c2 == 0",
        det != 0 and c1v == 0 and c2v == 0)

    # ------------------------------------------------------------ count
    print()
    fails = [n for n, ok in checks if not ok]
    print(f"TOTAL {len(checks)} checks, "
          f"{len(checks) - len(fails)} pass, {len(fails)} fail")
    if fails:
        print("FAILED:", *fails, sep="\n  ")
    assert len(checks) == 47, f"COUNT CONTRACT VIOLATED: {len(checks)}"
    print("COUNT CONTRACT HELD: 47")
    print("ALL PASS" if not fails else "RUN FAILED")


if __name__ == "__main__":
    main()
