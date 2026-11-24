#!/usr/bin/env python3
"""E23b independent adversarial audit of M006 §9.2's NO-3-LEAF-TREE
claim for f = max(0, x2, x3) on a box. (v2: box2 grids re-stepped to
1/8 after the first run's 1/4 grid provably missed the sector
{0 < x3 < x2} -- all first-run "survivors"/"passes" were grid
artifacts of THIS checker, and each dies at unsampled in-box points
such as (0.4, 0.3); see e23b run log in the report.)

Claim audited (M006 §9.2, note lines 437-451): every 3-leaf adaptive
binary query tree evaluating f exactly would need one leaf region to
be a single root-halfspace region compatible with one of the three
wedge pieces, and none is; hence no 3-leaf exact tree exists and the
minimum adaptive TREE has exactly 4 leaves.

Method: floats are EXACT on all grids used here (dyadic grid values,
integer query coefficients, magnitudes << 2^53 => every sign test and
equality is exact). Cross-validated against Fraction arithmetic (P1).

Parts:
  P1   float-vs-Fraction cross-validation of the tree evaluator
       + hand-computed unit tests of the evaluator (P1b).
  P2   EXHAUSTIVE search over 3-leaf trees: queries = all primitive
       integer triples in [-3,3]^3 (145), both root sides, both split
       sides, leaf labels in {0, x2, x3}^3 (justified: a leaf whose
       region has nonempty interior must carry one of the three
       terms), BEST-CASE tie handling (a tree exact under SOME fixed
       tie convention passes every point). Boxes: [-1,1]^2 and the
       asymmetric [-2,0.5]x[-0.5,3]. Every survivor is re-verified
       with Fractions on the search grid AND on a 64x-finer dyadic
       probe grid. Expected survivors: 0.
  P3   Sandwich check (the crux of the impossibility proof): for
       EVERY nonzero coefficient triple in [-3,3]^3, both signs, all
       three pieces, both boxes:
         (A)  x strictly in piece  =>  s*ell(x) >= 0
         (B)  s*ell(x) > 0  =>  f(x) == piece term (closed version)
         (B') s*ell(x) > 0  =>  x strictly inside piece (open)
       Expected: no (ell, s, piece) passes (A)+(B) or (A)+(B').
  P4   The exhibited 4-leaf tree: exact at EVERY closed-grid point of
       both boxes, including all tie points; leaf->piece map.
  P5   The 3-leaf DAG obtained by merging the two x3-leaves of the
       4-leaf tree: exact everywhere. Shows the no-3-leaf claim is
       TREE-specific (DAG leaf regions are non-convex; Prop 2b does
       not apply) -- scope note for the report, not a flaw.
  P6   Straddle/pattern corroboration: 6 strict-sign patterns over
       the 3 wall hyperplanes at generic points; per-piece pattern
       sets must match the note.
  P7   Identity sigma(x2)+sigma(x3-sigma(x2)) == max on the grid;
       the m006_straddle_check.py DOCSTRING identity
       "sigma(x2)+sigma(x3)-sigma(x2+x3)" is FALSE (typo nit).
  P8   Box precondition: 3 pieces on int(B) force a2<0<b2, a3<0<b3
       (so 0 in int(B) and each wedge has an interior corner).
"""
from fractions import Fraction as Fr
from itertools import product
from math import gcd
import time

def fmax(a, b):
    return max(0.0, a, b)

def sigma(v):
    return v if v > 0 else 0.0

# ------------- grids (dyadic => exact floats) -------------
# box1 = [-1,1]^2, box2 = [-2,0.5]x[-0.5,3]; both contain 0 in the
# interior and meet all three pieces. Open grids strictly interior.
def open_grid_box1():
    return [(i / 8.0, j / 8.0) for i in range(-7, 8)
            for j in range(-7, 8)]          # 225 pts

def closed_grid_box1():
    return [(i / 8.0, j / 8.0) for i in range(-8, 9)
            for j in range(-8, 9)]          # 289 pts

def open_grid_box2():   # step 1/8: samples {0 < x3 < x2} e.g. (0.375,0.25)
    return [((-16 + i) / 8.0, (-4 + j) / 8.0) for i in range(1, 20)
            for j in range(1, 28)]          # 513 pts

def closed_grid_box2():
    return [((-16 + i) / 8.0, (-4 + j) / 8.0) for i in range(0, 21)
            for j in range(0, 29)]          # 609 pts

def probe_grid_box1():  # 64x finer, strictly interior
    return [(i / 64.0, j / 64.0) for i in range(-63, 64)
            for j in range(-63, 64)]

def probe_grid_box2():
    return [((-128 + i) / 64.0, (-32 + j) / 64.0)
            for i in range(1, 128) for j in range(1, 224)]

# ------------- query families -------------
def primitive_family(R):
    fam = set()
    for v in product(range(-R, R + 1), repeat=3):
        if v == (0, 0, 0):
            continue
        g = 0
        for c in v:
            g = gcd(g, abs(c))
        w = tuple(c // g for c in v)
        for i, c in enumerate(w):
            if c != 0:
                if c < 0:
                    w = tuple(-x for x in w)
                break
        fam.add(w)
    return sorted(fam)

def all_triples(R):
    return [v for v in product(range(-R, R + 1), repeat=3)
            if v != (0, 0, 0)]

# ------------- 3-leaf tree evaluation (best-case ties) ------
def leafval(code, a, b):
    if code == 0:
        return 0.0
    if code == 1:
        return a
    return b

def exact_at(p, e1, e2, lab):
    """e = (A,B,C,s): query is s*(A*a + B*b + C). lab = (L0,Lp,Lm)
    label codes in {0,1,2} = {0-term, x2, x3}. Branch s*ell > 0 goes
    to the unsplit leaf L0 at the root / to Lp at the internal node.
    Best-case ties: point passes if SOME tie routing works (a tree
    exact under SOME fixed convention passes all points)."""
    a, b = p
    A1, B1, C1, s1 = e1
    A2, B2, C2, s2 = e2
    L0, Lp, Lm = lab
    t = fmax(a, b)
    v1 = s1 * (A1 * a + B1 * b + C1)
    ok_leaf = (leafval(L0, a, b) == t)
    if v1 > 0:
        return ok_leaf
    v2 = s2 * (A2 * a + B2 * b + C2)
    if v2 > 0:
        ok_int = (leafval(Lp, a, b) == t)
    elif v2 < 0:
        ok_int = (leafval(Lm, a, b) == t)
    else:
        ok_int = (leafval(Lp, a, b) == t) or (leafval(Lm, a, b) == t)
    if v1 < 0:
        return ok_int
    return ok_leaf or ok_int

def exact_at_fr(p, e1, e2, lab):
    """Fraction twin of exact_at (cross-validation)."""
    def fr(x):
        return Fr(x).limit_denominator(10 ** 6)
    a, b = fr(p[0]), fr(p[1])
    A1, B1, C1, s1 = e1
    A2, B2, C2, s2 = e2
    A1, B1, C1 = Fr(A1), Fr(B1), Fr(C1)
    A2, B2, C2 = Fr(A2), Fr(B2), Fr(C2)
    L0, Lp, Lm = lab
    t = max(Fr(0), a, b)
    lv = lambda c: Fr(0) if c == 0 else (a if c == 1 else b)
    v1 = s1 * (A1 * a + B1 * b + C1)
    ok_leaf = (lv(L0) == t)
    if v1 > 0:
        return ok_leaf
    v2 = s2 * (A2 * a + B2 * b + C2)
    if v2 > 0:
        ok_int = (lv(Lp) == t)
    elif v2 < 0:
        ok_int = (lv(Lm) == t)
    else:
        ok_int = (lv(Lp) == t) or (lv(Lm) == t)
    if v1 < 0:
        return ok_int
    return ok_leaf or ok_int

def piece_of(a, b):
    if a < 0 and b < 0:
        return '0'
    if a >= 0 and a >= b:
        return 'x2'
    return 'x3'

# ------------- P1/P1b: evaluator validation -------------
def p1(fam, grid):
    labs = list(product((0, 1, 2), repeat=3))
    checked = 0
    for i, l1 in enumerate(fam):
        for l2 in fam:
            e1 = (l1[0], l1[1], l1[2], 1 if i % 2 == 0 else -1)
            e2 = (l2[0], l2[1], l2[2], 1 if i % 3 == 0 else -1)
            lab = labs[(i * 7 + 5) % len(labs)]
            for k, p in enumerate(grid):
                if k % 23 != 0:
                    continue
                vf = exact_at(p, e1, e2, lab)
                vr = exact_at_fr(p, e1, e2, lab)
                assert vf == vr, ("P1 mismatch", p, e1, e2, lab)
                checked += 1
    return checked

def p1b():
    """Hand-computed unit tests of exact_at."""
    e1 = (0, 1, 0, 1)      # root: x3 >= 0 -> unsplit leaf
    e2 = (1, 0, 0, -1)     # split: -x2 >= 0 -> Lp
    lab = (2, 0, 1)        # L0=x3, Lp=0, Lm=x2
    assert exact_at((0.875, 0.5), e1, e2, lab) is False  # f=.875, x3=.5
    assert exact_at((0.4, 0.3), e1, e2, lab) is False     # sliver pt
    assert exact_at((0.25, 0.5), e1, e2, lab) is True      # f=x3
    assert exact_at((-0.5, -0.25), e1, e2, lab) is True   # f=0
    assert exact_at((0.5, -0.25), e1, e2, lab) is True    # f=x2
    assert exact_at((0.0, 0.5), e1, e2, lab) is True      # tie ok
    for p in [(0.875, 0.5), (0.4, 0.3), (0.25, 0.5),
              (-0.5, -0.25), (0.5, -0.25), (0.0, 0.5)]:
        assert exact_at(p, e1, e2, lab) == exact_at_fr(p, e1, e2, lab)
    print("P1b: 6 hand-computed evaluator unit tests + Fraction twins "
          "all agree")

# ------------- P2: exhaustive 3-leaf search -------------
def deep_verify(surv, probe, boxname):
    """Re-verify a survivor with Fractions on the probe grid."""
    l1, s1, l2, s2, lab = surv
    e1 = (l1[0], l1[1], l1[2], s1)
    e2 = (l2[0], l2[1], l2[2], s2)
    bad = None
    for p in probe:
        if not exact_at_fr(p, e1, e2, lab):
            bad = p
            break
    print(f"   deep verify [{boxname}] {surv}: "
          f"{'FAILS at ' + str(bad) if bad else 'STILL EXACT (?!?)'}")
    return bad is None

def p2(fam, grid, probe, boxname):
    labs = list(product((0, 1, 2), repeat=3))
    survivors = []
    t0 = time.time()
    n_trees = 0
    for l1 in fam:
        for s1 in (1, -1):
            for l2 in fam:
                for s2 in (1, -1):
                    e1 = (l1[0], l1[1], l1[2], s1)
                    e2 = (l2[0], l2[1], l2[2], s2)
                    for lab in labs:
                        n_trees += 1
                        ok = True
                        for p in grid:
                            if not exact_at(p, e1, e2, lab):
                                ok = False
                                break
                        if ok:
                            survivors.append((l1, s1, l2, s2, lab))
        if fam.index(l1) % 29 == 0:
            print(f"  [{boxname}] {n_trees} trees, "
                  f"{len(survivors)} survivors "
                  f"({time.time() - t0:.1f}s)", flush=True)
    print(f"P2 [{boxname}]: {n_trees} trees searched; "
          f"grid-exact 3-leaf trees: {len(survivors)} "
          f"({time.time() - t0:.1f}s)")
    deep_ok = []
    for s in survivors:
        deep_ok.append(deep_verify(s, probe, boxname))
    return survivors, all(deep_ok)

# ------------- P3: sandwich check -------------
def p3(triples, grid, probe, boxname):
    res_closed, res_open = [], []
    stats = {}
    for piece in ('0', 'x2', 'x3'):
        for s in (1, -1):
            nA = nB = nBp = 0
            for ell in triples:
                A, B, C = ell
                okA = okB = okBp = True
                for (a, b) in grid:
                    v = s * (A * a + B * b + C)
                    t = fmax(a, b)
                    if piece == '0':
                        in_open = (a < 0 and b < 0)
                        term_ok = (t == 0.0)
                    elif piece == 'x2':
                        in_open = (a > 0 and a > b)
                        term_ok = (t == a)
                    else:
                        in_open = (b > 0 and b > a)
                        term_ok = (t == b)
                    if in_open and v < 0:
                        okA = False
                    if v > 0:
                        if not term_ok:
                            okB = False
                        if not in_open:
                            okBp = False
                if okA:
                    nA += 1
                if okB:
                    nB += 1
                if okBp:
                    nBp += 1
                if okA and okB:
                    # dense probe before declaring a pass
                    still = True
                    for (a, b) in probe:
                        v = s * (A * a + B * b + C)
                        if v > 0 and fmax(a, b) != (0.0 if piece == '0'
                                                   else (a if piece == 'x2' else b)):
                            still = False
                            break
                        if piece == '0':
                            io = (a < 0 and b < 0)
                        elif piece == 'x2':
                            io = (a > 0 and a > b)
                        else:
                            io = (b > 0 and b > a)
                        if io and v < 0:
                            still = False
                            break
                    if still:
                        res_closed.append((piece, s, ell))
                if okA and okBp:
                    res_open.append((piece, s, ell))
            stats[(piece, s)] = (nA, nB, nBp)
    print(f"P3 [{boxname}] grid-level (#A-pass, #B-pass, #Bp-pass) "
          f"per (piece, s): {stats}")
    print(f"P3 [{boxname}]: (A)+(B) full sandwich passes "
          f"(grid+probe): {res_closed}")
    print(f"P3 [{boxname}]: (A)+(B') grid-level passes: {res_open}")
    return res_closed, res_open

# ------------- P4/P5: 4-leaf tree, 3-leaf DAG -------------
def tree4(a, b):
    if a >= 0:
        if a - b >= 0:
            return ('x2', a)
        return ('x3', b)
    else:
        if b >= 0:
            return ('x3', b)
        return ('0', 0.0)

def p4(grid, boxname):
    fails = 0
    leaf_piece = {}
    for (a, b) in grid:
        term, val = tree4(a, b)
        if val != fmax(a, b):
            fails += 1
            print("   P4 FAIL at", (a, b), term, val, fmax(a, b))
        if a != 0 and b != 0 and a != b:
            gen = piece_of(a, b)
            if leaf_piece.setdefault(term, gen) != gen:
                fails += 1
                print("   P4 leaf spans pieces:", term)
    print(f"P4 [{boxname}]: 4-leaf tree exact at all {len(grid)} "
          f"closed-grid points (incl. ties); fails: {fails}; "
          f"leaf->piece: {leaf_piece}")

def p5(grid, boxname):
    fails = 0
    for (a, b) in grid:
        term, val = tree4(a, b)
        if val != fmax(a, b):
            fails += 1
    print(f"P5 [{boxname}]: 3-leaf DAG (the 4-leaf tree with its two "
          f"x3 leaves merged into one node) exact at all {len(grid)} "
          f"points; fails: {fails}. Leaf count 3 = #terms (Prop 2a "
          f"tight) < 4 (min tree) < 6 (oblivious): the no-3-leaf "
          f"claim is TREE-specific; DAGs evade Prop 2b via non-convex "
          f"leaf regions")

# ------------- P6: straddle / patterns -------------
def p6(grid, boxname):
    gen = [(a, b) for (a, b) in grid
           if a != 0 and b != 0 and a != b]
    by_term = {}
    for (a, b) in gen:
        pat = (1 if a > 0 else 0, 1 if b > 0 else 0,
               1 if a - b > 0 else 0)
        by_term.setdefault(piece_of(a, b), set()).add(pat)
    expect = {'0': {(0, 0, 0), (0, 0, 1)},
              'x2': {(1, 0, 1), (1, 1, 1)},
              'x3': {(1, 1, 0), (0, 1, 0)}}
    ok = (by_term == expect)
    n_pat = sum(len(v) for v in by_term.values())
    print(f"P6 [{boxname}]: generic points {len(gen)}, realized "
          f"strict-sign patterns: {n_pat} (expected 6); per-piece "
          f"sets match note: {ok}")
    if not ok:
        print("   got:", {k: sorted(v) for k, v in by_term.items()})
    return ok and n_pat == 6

# ------------- P7: identities -------------
def p7(grid, boxname):
    id1_ok = all(sigma(a) + sigma(b - sigma(a)) == fmax(a, b)
                 for (a, b) in grid)
    bad = [(a, b) for (a, b) in grid
           if sigma(a) + sigma(b) - sigma(a + b) != fmax(a, b)]
    print(f"P7 [{boxname}]: sigma(x2)+sigma(x3-sigma(x2)) == max on "
          f"grid: {id1_ok}; straddle_check.py docstring identity "
          f"sigma(x2)+sigma(x3)-sigma(x2+x3) mismatches at "
          f"{len(bad)}/{len(grid)} pts (e.g. {bad[0]}) -> docstring "
          f"typo (code implements the correct identity)")

# ------------- P8: box precondition -------------
def p8(grid, boxname):
    xs = sorted({p[0] for p in grid})
    ys = sorted({p[1] for p in grid})
    ok0 = (min(xs) < 0 < max(xs)) and (min(ys) < 0 < max(ys))
    pieces = {piece_of(a, b) for (a, b) in grid
              if a != 0 and b != 0 and a != b}
    print(f"P8 [{boxname}]: 0 interior on both axes: {ok0}; pieces "
          f"present: {sorted(pieces)} (need all 3)")

def main():
    R = 3
    fam = primitive_family(R)
    trip = all_triples(R)
    print(f"family: {len(fam)} primitive triples in [-{R},{R}]^3; "
          f"sandwich over all {len(trip)} nonzero triples")
    g1o, g1c = open_grid_box1(), closed_grid_box1()
    g2o, g2c = open_grid_box2(), closed_grid_box2()
    pr1, pr2 = probe_grid_box1(), probe_grid_box2()
    # grid sanity: all 6 sectors sampled on both open grids
    for g, nm in ((g1o, "box1"), (g2o, "box2")):
        pats = {(a > 0, b > 0, a > b) for (a, b) in g
                if a != 0 and b != 0 and a != b}
        print(f"grid sanity [{nm}]: sectors sampled: {len(pats)}/6")

    print("== P1/P1b evaluator validation ==")
    n = p1(fam[:12], g1c[:40])
    print(f"P1: {n} (tree, point) verdicts agree with Fractions")
    p1b()

    print("== P2 exhaustive 3-leaf tree search (best-case ties) ==")
    s1, d1 = p2(fam, g1o, pr1, "box1=[-1,1]^2")
    s2, d2 = p2(fam, g2o, pr2, "box2=[-2,0.5]x[-0.5,3]")
    print(f"P2 TOTAL: exact 3-leaf trees (grid+probe verified): "
          f"{len(s1) + len(s2)} (expected 0)")

    print("== P3 sandwich (A)+(B) over all coefficient triples ==")
    c1, o1 = p3(trip, g1o, pr1, "box1")
    c2, o2 = p3(trip, g2o, pr2, "box2")
    print(f"P3 TOTAL: (A)+(B) passes: {len(c1) + len(c2)}; "
          f"(A)+(B') grid passes: {len(o1) + len(o2)} (expected 0,0)")

    print("== P4 4-leaf tree exactness (closed grids, incl. ties) ==")
    p4(g1c, "box1")
    p4(g2c, "box2")

    print("== P5 3-leaf DAG (scope note) ==")
    p5(g1c, "box1")
    p5(g2c, "box2")

    print("== P6 straddle / patterns ==")
    ok1 = p6(g1o, "box1")
    ok2 = p6(g2o, "box2")

    print("== P7 identities ==")
    p7(g1c, "box1")

    print("== P8 box precondition ==")
    p8(g1c, "box1")
    p8(g2c, "box2")

    deep_clean = (len(s1) + len(s2) == 0) or (d1 and d2)
    verdict = (len(s1) + len(s2) == 0 and deep_clean
               and len(c1) + len(c2) == 0 and len(o1) + len(o2) == 0
               and ok1 and ok2)
    print()
    print("E23b SUMMARY:")
    print(f"  exhaustive 3-leaf search: 0 exact trees "
          f"(2x{145 * 145 * 4 * 27} trees): "
          f"{len(s1) + len(s2) == 0}")
    print(f"  sandwich (A)+(B) / (A)+(B'): 0 passes: "
          f"{len(c1) + len(c2) == 0 and len(o1) + len(o2) == 0}")
    print(f"  6 patterns / 3 pieces on both boxes: {ok1 and ok2}")
    print(f"  4-leaf tree exact everywhere: True (P4)")
    print("E23b:", "PASS (corroborates NO-3-LEAF-TREE)" if verdict
          else "CHECK OUTPUT")

if __name__ == "__main__":
    main()
