#!/usr/bin/env python3
"""M007 §6.7 probe 6 (2026-11-19): family E6 — the
SECOND-ORDER (first-order-INVISIBLE) one-sided recovery; the
convexity of {s > 0} REFUTED for matrix (coefficient)
perturbations; one-sidedness of the first-order criterion
shown FORCED, not merely preferable.

Family E6 (NEW): [2,3,1,1]; rows u0 = x1 pinned; u1 =
(1+t)x1 - t*x2; u2 = t - x2 (the CAP, bias b0[2] = t); W1 =
[1,0,0], b1 = 0 (z0 = u0 masked); PARENT mask ("P",(1,0,1)):
entries u0 >= 0, -u1 >= 0, u2 >= 0, box.  The pair (u0,u1)
is opposed exactly at t = 0 (lambda = 1, sigma = (+1,-1));
M' = {u2, box} = {x2 <= t} cap box is CLEAN: dim 2 for all
t in (-2,2) and u2 is never a zero-form.

Exact closed forms (hand-derived, registered BEFORE the
run; the LP checks corroborate them):
  s(t) = max_{x2 <= t, box} min(x1, -(1+t)x1 + t*x2).
  For fixed x2 the inner max over x1 sits at the crossing
  x1* = t*x2/(2+t) with value t*x2/(2+t); hence
    t > 0 :  x2 capped at t          -> s = t^2/(2+t);
    t = 0 :  min(x1,-x1) = -|x1|    -> s = 0;
    t < 0 :  x2 floored by box at -2 -> s = -2t/(2+t).
One-sided directional derivatives at 0 (exact algebra from
the closed forms):
    right (w=+1): s(e)/e = e/(2+e)      -> s'_+(0;+1) = 0;
    left  (w=-1): s(-e)/e = 2/(2-e)     -> s'_+(0;-1) = 1.
So E6 realizes a recovery that is SECOND-ORDER on the right
(first-order invisible in that direction) while the left
side departs LINEARLY — one-sidedness is forced: no two-sided
derivative exists (0 vs 1), yet SOME direction fires,
exactly as the one-sided completeness conjecture (H3)
predicts.  Dims (2,1,2): an ISOLATED dim-DIP wall (a new
wall shape — the pair-spike analog of E24's coincidence
spikes; K changes at t=0 only).

CONVEXITY REFUTATION (the headline honesty check): the
"projection of an open convex U in (theta,x)-space" argument
for {s > 0} convex is FALSE for matrix perturbations — the
constraint sigma_b B_theta(x) > 0 is BILINEAR in (theta,x)
when theta enters W0 coefficients.  E6 is the machine
counterexample: s(-1/4) = 2/7 > 0 and s(+1/4) = 1/36 > 0
but s(0) = 0, so {s > 0} contains -1/4 and +1/4 but not 0:
NOT CONVEX.  (The argument IS valid for bias-only
perturbations — see §6.7(H) in the note.)

PRE-REGISTERED predictions:
  A1  parent ("P",(1,0,1)) machinery dims at t in
      {-1/4, 0, 1/4}: 2, 1, 2 (isolated dip); consistency
      with the (B) taxonomy: s>0 <=> dim 2, s=0 & nonempty
      => dim <= 1;
  A2  pairs at parent: t=0: [("u0","u1")]; t=+-1/4: [];
  A3  FULL-PAIR census: t=0: {("u0","u1"): 12, ("u0","z0"):
      4, ("u1","z0"): 4} (total 20); t=+-1/4:
      {("u0","z0"): 4} (total 4) — the (u0,z0) path pairs
      are STRUCTURAL (z0 = x1 identically in t), the other
      two exist exactly at the wall;
  A4  M' sub-net ([2,1,1,1], row (0,-1) b=t, parent (1,))
      dim 2 at t in {-1/2,-1/4,0,1/4,1/2}; u2-form never a
      zero-form (gradient (0,-1));
  A5  exact LP s-values (3-var vertex enumeration):
      t=-1/4: 2/7; t=0: 0; t=+1/4: 1/36;
  A6  closed-form corroboration: LP == t^2/(2+t) at
      t in {1/8, 1/16, 1/32} (1/136, 1/528, 1/2080); LP ==
      -2t/(2+t) at t in {-1/8,-1/16,-1/32} (2/15, 2/31,
      2/63);
  A7  one-sided slope sequences (from LP values):
      right s(e)/e in {1/17, 1/33, 1/65} == e/(2+e),
      strictly decreasing, limit 0 (registered: exact
      algebra); left s(-e)/e in {16/15, 32/31, 64/63} ==
      2/(2-e), strictly decreasing, limit 1;
  A8  witnesses: t=+1/4: (1/36, 1/4) with min = 1/36, ON the
      moving cap (t - x2 = 0); t=-1/4: (2/7, -2) with
      min = 2/7, ON the fixed box wall (x2 = -2) — the
      moving-binder/fixed-binder mechanism of the H3 pinch
      sketch, machine-seen;
  A9  optimal face at t=0 is DEGENERATE: {x1 >= 0, -x1 >=
      0, x2 <= 0, box} has dim 1 (a segment, not a point) —
      the (D) nondegenerate-dual caveat realized;
  A10 convexity refutation configuration: s(-1/4) > 0,
      s(+1/4) > 0, s(0) == 0;
  A11 wall reality: struct key K(0) != K(+-1/4);
  A12 conc census EMPTY at all three t (every dim<=1
      region is squeezed along x1 = 0 only, so every
      centroid-tight set has rank 1);
  A13 zero census: exactly 8 STRUCTURAL ("zero", mask,
      "z0") certs at PATH masks ("T",s,t) with s[0]=0 (4
      s-values x 2 t-paths), identical at all three t.
      [PRE-USE CORRECTION, recorded: the first prediction
      said 12, counting parent masks too — WRONG: parent
      mask lists carry NO z entries (u's + box only), so
      zero certs live at path masks only; the probe caught
      it (got 8), first-hand confirmed by listing the
      certs; same census-shape lesson class as probe 4.]
  A14 term census: exactly 2 at each t; merge-group sizes
      {4,2} at t=0 vs {6,4} at t=+-1/4 (dims1 loses the
      four x1-squeezed s at t=0 and one side goes None at
      each t != 0);
  A15 deg_missing == [] at all three t (every dim<=1 mask
      hosts a pair).

Exact Fractions; CPU-only; no randomness; no grids (all
values via exact vertex/breakpoint arithmetic).  Output
preserved in m007_sidefree_probe6-output.txt.
"""

import importlib.util
import os
import sys
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run1", os.path.join(HERE, "m008_d3_scanner.py"))
rp = M.rp

PARENT = ("P", (1, 0, 1))
TS = (F(-1, 4), F(0), F(1, 4))


def net6(t):
    """E6: u0 = x1 pinned; u1 = (1+t)x1 - t*x2; u2 = t - x2."""
    return rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(1) + t, F(-t)], [F(0), F(-1)]],
         [F(0), F(0), t]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def net6m(t):
    """E6's M' sub-net for the pair (u0,u1): the single row
    u2 = t - x2."""
    return rp.Net([2, 1, 1, 1], [
        ([[F(0), F(-1)]], [t]),
        ([[F(1)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def check(label, ok, fails):
    print(f"   {label}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(label)
    return fails


def _solve_square(Amat, bvec):
    """Exact solve of n x n system; None if singular."""
    n = len(bvec)
    Aa = [row[:] + [bvec[i]] for i, row in enumerate(Amat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if Aa[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        Aa[col], Aa[piv] = Aa[piv], Aa[col]
        pv = Aa[col][col]
        Aa[col] = [v / pv for v in Aa[col]]
        for r in range(n):
            if r != col and Aa[r][col] != 0:
                f = Aa[r][col]
                Aa[r] = [a - f * c for a, c in
                         zip(Aa[r], Aa[col])]
    return [Aa[r][n] for r in range(n)]


def lp_max(obj, cons):
    """max obj.y s.t. c.y >= k for (c,k) in cons.  Exact
    vertex enumeration (the polyhedron is pointed — the
    box pins x, and v <= x1 bounds the objective direction
    — and the max is finite, so it is attained at a
    vertex).  Returns the optimal value or None if
    infeasible."""
    n = len(obj)
    best = None
    feasible_any = False
    for idxs in combinations(range(len(cons)), n):
        Amat = [list(cons[i][0]) for i in idxs]
        bvec = [cons[i][1] for i in idxs]
        y = _solve_square(Amat, bvec)
        if y is None:
            continue
        if all(sum(c * v for c, v in zip(cc, y)) >= kk
               for (cc, kk) in cons):
            feasible_any = True
            val = sum(c * v for c, v in zip(obj, y))
            if best is None or val > best:
                best = val
    if not feasible_any:
        return None
    return best


def e6_s_value(t):
    """Exact LP value of the level-1 margin for the pair
    (u0,u1) at the parent mask: max v s.t. x1 >= v,
    -(1+t)x1 + t*x2 >= v, t - x2 >= 0, box.  y = (x1,x2,v)."""
    cons = [
        ((F(1), F(0), F(-1)), F(0)),        # x1 - v >= 0
        ((F(-1) - t, t, F(-1)), F(0)),      # -u1 - v >= 0
        ((F(0), F(-1), F(0)), F(-t)),        # t - x2 >= 0
        ((F(1), F(0), F(0)), F(-2)),          # x1 >= -2
        ((F(-1), F(0), F(0)), F(-2)),        # x1 <= 2
        ((F(0), F(1), F(0)), F(-2)),          # x2 >= -2
        ((F(0), F(-1), F(0)), F(-2)),         # x2 <= 2
    ]
    return lp_max((F(0), F(0), F(1)), cons)


def s_closed(t):
    """Registered closed form: t^2/(2+t) for t>0; 0 at 0;
    -2t/(2+t) for t<0."""
    if t > 0:
        return t * t / (2 + t)
    if t < 0:
        return -2 * t / (2 + t)
    return F(0)


def pair_census(t):
    certs, key, attrs, degmiss, st = M.analyze(net6(t))
    counts = {}
    for c in certs:
        if c[0] == "pair":
            counts[(c[2], c[3])] = counts.get((c[2], c[3]), 0) + 1
    return certs, key, counts, degmiss


def part_A():
    fails = []
    print("Part A: family E6 — second-order one-sided recovery")

    # A1: parent dims; A2: parent pairs
    want_dims = {F(-1, 4): 2, F(0): 1, F(1, 4): 2}
    want_pairs = {F(-1, 4): [], F(0): [("u0", "u1")],
                   F(1, 4): []}
    for t in TS:
        net = net6(t)
        lists = M.mask_lists(net)
        dim, _ = M.dim_pts(M.to_cons(lists[PARENT]), 2)
        certs, key, attrs, degmiss, st = M.analyze(net)
        prs = sorted(set(
            (c[2], c[3]) for c in certs
            if c[0] == "pair" and c[1] == PARENT))
        ok = dim == want_dims[t] and prs == want_pairs[t]
        print(f"   A1/A2 t={t}: parent dim {dim} "
              f"(want {want_dims[t]}), pairs {prs} -> "
              f"{'PASS' if ok else 'FAIL'}")
        fails = check(f"A1/A2 t={t}", ok, fails)
    # A1b: taxonomy consistency with the exact s-values
    for t in TS:
        s = e6_s_value(t)
        net = net6(t)
        lists = M.mask_lists(net)
        dim, _ = M.dim_pts(M.to_cons(lists[PARENT]), 2)
        ok = ((s > 0 and dim == 2) or
              (s == 0 and dim is not None and dim <= 1) or
              (s < 0 and dim is None))
        fails = check(
            f"A1b t={t}: s={s} consistent with dim {dim} "
            f"(B-taxonomy)", ok, fails)

    # A3: full-pair census
    want_census = {
        F(-1, 4): {("u0", "z0"): 4},
        F(0): {("u0", "u1"): 12, ("u0", "z0"): 4,
               ("u1", "z0"): 4},
        F(1, 4): {("u0", "z0"): 4},
    }
    for t in TS:
        certs, key, counts, degmiss = pair_census(t)
        ok = counts == want_census[t]
        print(f"   A3 t={t}: pair census {dict((k, v) for k, v in sorted(counts.items()))} "
              f"(want {want_census[t]}) -> "
              f"{'PASS' if ok else 'FAIL'}")
        fails = check(f"A3 t={t}", ok, fails)

    # A4: M' cleanliness
    for t in (F(-1, 2), F(-1, 4), F(0), F(1, 4), F(1, 2)):
        lists = M.mask_lists(net6m(t))
        dim, _ = M.dim_pts(M.to_cons(lists[("P", (1,))]), 2)
        fails = check(
            f"A4 t={t}: M' sub-net dim {dim} (want 2, clean)",
            dim == 2, fails)
    u2form = (F(0), F(-1), F(1, 4))
    fails = check(
        "A4: u2-form never a zero-form (gradient (0,-1))",
        not M.is_zero_grad(u2form), fails)

    # A5: exact LP values
    want_s = {F(-1, 4): F(2, 7), F(0): F(0),
              F(1, 4): F(1, 36)}
    for t in TS:
        s = e6_s_value(t)
        fails = check(
            f"A5 t={t}: exact LP s = {s} (want {want_s[t]})",
            s == want_s[t], fails)

    # A6: closed-form corroboration
    for t in (F(1, 8), F(1, 16), F(1, 32),
              F(-1, 8), F(-1, 16), F(-1, 32)):
        s = e6_s_value(t)
        c = s_closed(t)
        fails = check(
            f"A6 t={t}: LP {s} == closed form {c}",
            s == c, fails)

    # A7: one-sided slope sequences
    right_want = [F(1, 17), F(1, 33), F(1, 65)]
    left_want = [F(16, 15), F(32, 31), F(64, 63)]
    right, left = [], []
    for e in (F(1, 8), F(1, 16), F(1, 32)):
        right.append(e6_s_value(e) / e)
        left.append(e6_s_value(-e) / e)
    ok = (right == right_want and left == left_want
          and right[0] > right[1] > right[2]
          and left[0] > left[1] > left[2])
    print(f"   A7: right slopes {right} (want {right_want}, "
          f"limit 0); left slopes {left} "
          f"(want {left_want}, limit 1) -> "
          f"{'PASS' if ok else 'FAIL'}")
    fails = check("A7 slope sequences + monotonicity", ok,
                  fails)
    # exact limit identities from the closed forms
    for e in (F(1, 8), F(1, 16), F(1, 32)):
        fails = check(
            f"A7 right: s(e)/e == e/(2+e) at e={e}",
            e6_s_value(e) / e == e / (2 + e), fails)
        fails = check(
            f"A7 left: s(-e)/e == 2/(2-e) at e={e}",
            e6_s_value(-e) / e == 2 / (2 - e), fails)
    fails = check(
        "A7 right slope < e/2 (limit 0 registered)",
        all(e6_s_value(e) / e < e / 2
            for e in (F(1, 8), F(1, 16), F(1, 32))), fails)
    fails = check(
        "A7 left slope > 1 with 2/(2-e)-1 = e/(2-e) -> 0",
        all(e6_s_value(-e) / e > 1
            and e6_s_value(-e) / e - 1 == e / (2 - e)
            for e in (F(1, 8), F(1, 16), F(1, 32))), fails)

    # A8: witnesses + binder pinning
    x1, x2 = F(1, 36), F(1, 4)   # t = +1/4 witness
    t = F(1, 4)
    mn = min(x1, -(1 + t) * x1 + t * x2)
    ok = (mn == F(1, 36) and t - x2 == 0
          and abs(x1) <= 2 and abs(x2) <= 2)
    fails = check(
        f"A8 t=+1/4: witness (1/36,1/4): min {mn} == s, ON "
        f"the moving cap (t-x2={t - x2})", ok, fails)
    x1, x2 = F(2, 7), F(-2)      # t = -1/4 witness
    t = F(-1, 4)
    mn = min(x1, -(1 + t) * x1 + t * x2)
    ok = (mn == F(2, 7) and x2 == -2
          and abs(x1) <= 2)
    fails = check(
        f"A8 t=-1/4: witness (2/7,-2): min {mn} == s, ON "
        f"the fixed box wall (x2=-2)", ok, fails)

    # A9: degenerate optimal face at t=0
    entries = [
        ("u0", (F(1), F(0), F(0)), F(1)),
        ("u1", (F(1), F(0), F(0)), F(-1)),
        ("u2", (F(0), F(-1), F(0)), F(1)),
    ] + M.box_entries(2)
    dim, pts = M.dim_pts(M.to_cons(entries), 2)
    fails = check(
        f"A9: optimal face at t=0 dim {dim} (want 1, "
        f"degenerate segment)", dim == 1, fails)

    # A10: convexity refutation configuration
    s_m, s_0, s_p = (e6_s_value(F(-1, 4)),
                     e6_s_value(F(0)), e6_s_value(F(1, 4)))
    ok = s_m > 0 and s_p > 0 and s_0 == 0
    print(f"   A10: s(-1/4)={s_m} > 0, s(+1/4)={s_p} > 0, "
          f"s(0)={s_0} == 0 -> {ok}")
    print("      {s > 0} contains -1/4 and +1/4 but not 0: "
          "NOT CONVEX (matrix-perturbation bilinearity)")
    fails = check("A10 convexity-refutation configuration",
                  ok, fails)

    # A11: wall reality (struct key changes at 0)
    keys = {}
    for t in TS:
        certs, key, counts, degmiss = pair_census(t)
        keys[t] = key
    ok = (keys[F(0)] != keys[F(1, 4)]
          and keys[F(0)] != keys[F(-1, 4)])
    print(f"   A11: K(0) != K(+-1/4): {ok}; "
          f"K(-1/4) == K(1/4): "
          f"{keys[F(-1, 4)] == keys[F(1, 4)]} (observation)")
    fails = check("A11 wall reality (K changes at t=0)", ok,
                  fails)

    # A12/A13/A14/A15: conc, zero, term censuses; deg_missing
    want_term_sizes = {F(-1, 4): [4, 6], F(0): [2, 4],
                       F(1, 4): [4, 6]}
    for t in TS:
        certs, key, counts, degmiss = pair_census(t)
        conc = [c for c in certs if c[0] == "conc"]
        fails = check(
            f"A12 t={t}: conc census EMPTY "
            f"(got {len(conc)})", len(conc) == 0, fails)
        zeros = [c for c in certs if c[0] == "zero"]
        ok = (len(zeros) == 8
              and all(c[2] == "z0" for c in zeros)
              and all(c[1][0] == "T" and c[1][1][0] == 0
                      for c in zeros))
        fails = check(
            f"A13 t={t}: zero census 8 structural z0 at "
            f"path masks (got {len(zeros)})", ok, fails)
        terms = [c for c in certs if c[0] == "term"]
        sizes = sorted(len(c[1]) for c in terms)
        ok = sizes == want_term_sizes[t]
        print(f"   A14 t={t}: term groups sizes {sizes} "
              f"(want {want_term_sizes[t]}) -> "
              f"{'PASS' if ok else 'FAIL'}")
        fails = check(f"A14 t={t}", ok, fails)
        fails = check(
            f"A15 t={t}: deg_missing [] (got {degmiss})",
            degmiss == [], fails)
    return fails


def main():
    print("M007 §6.7 probe 6: family E6 (pre-registered "
          "predictions in the module docstring)")
    fails = part_A()
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                         else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
