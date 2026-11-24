#!/usr/bin/env python3
"""M007 §6.7(F) probe 5 (2026-11-19): the (F)-margin
correction — BOTH defects of the as-written level-2 margin
machine-demonstrated, the corrected margin verified.

Re-derivation at formalization time found the (F) draft's
level-2 margin  t := max_{box∩H} min_{e∈M'} σ_e e_θ  wrong
twice:
  (a) it omits the EXTRA pair entry σ_bB|_H — non-vacuous
      whenever the governing pair is non-structural (B ∉
      span(A)); the t > 0 clause then mispredicts dim R_{M''}
      upward;
  (b) it lets slice-zero-form entries (VACUOUS inequalities
      0 ≥ 0) enter the min, dragging it ≤ 0; the t = 0
      clause then mispredicts downward.
Both defects are invisible in the two probe-3 instances
(structural governing pairs ⟹ extra entry vacuous; no M'
slice-zero-forms), so probe 3's numbers remain valid under
the corrected definition.  CORRECTED margin: min over the
NON-slice-zero-form entries of M''_A (= M'-entries
restricted + the extra entry when non-vacuous; box slacks
in the slice directions are genuine entries and stay).  NB
(first write-up of this docstring wrongly predicted an
"+∞ / all entries vacuous" branch at E3 t=0 — impossible
with boxes in the entry set: the x2-slacks are always
non-vacuous; the corrected E3 t=0 margin is 2 > 0.  Fixed
pre-use.)

Family E5 (the defect-(a) demonstrator; NEW): [2,4,1,1];
rows PINNED u0 = x2, u1 = x1; u2 = x1 − t·x2; u3 = x1 +
t·x2; PARENT mask (1,0,1,1).  The NON-STRUCTURAL pair
(u1,u2) has s ≡ 0 for ALL t with M' = {u0,u3,box} CLEAN
(dim 2 ∀t) — a genuine s≡0 stratum governed by a
non-structural pair, with a NON-VACUOUS level-2 extra
entry for t ≠ 0.  (Uniform one-line s-bound, better than
the first sign-case write-up: min > 0 needs x1 < 0 ∧
x1 > t·x2, while the u3-entry gives x1 ≥ −t·x2, and
t·x2 ≥ −t·x2 ≥ −x1 ⟹ x1 > −x1 ⟹ x1 > 0 — contradiction.)

PRE-REGISTERED predictions:
  A1 parent dims: 0, 1, 0 at t ∈ {−1/4, 0, 1/4} (wall at
     t=0, live 1→0);
  A2 pairs at parent: t=0: [(u1,u2),(u1,u3)] (σσ′λ = −1);
     t=±1/4: [] — E5 has NO structural pair, so its pair
     certs exist exactly AT the wall (unlike E3);
  A3 M' sub-net ([2,2,1,1], rows x2 and x1+t·x2, parent
     (1,1)) dim 2 at all three t (level-1 clean);
  A4 level-1 margin s_{(u1,u2)} = 0 ∀t, machine-checked as
     the EXACT LP VALUE: max v s.t. −x1 ≥ v, x1−t·x2 ≥ v,
     x2 ≥ 0, x1+t·x2 ≥ 0, box (3 vars, 8 constraints,
     exact vertex enumeration);
  A5 level-2 dims, direct 1-dim slice logic: A-side
     (cut x1=0; entries x2 ≥ 0, t·x2 ≥ 0, −t·x2 ≥ 0):
     0, 1, 0; B-side (cut u2=0: x1 = t·x2; entries
     x2 ≥ 0, −t·x2 ≥ 0, 2t·x2 ≥ 0): 0, 1, 0 —
     max(A,B) = dim R_M at every t (Prop F1);
  A6 margins (exact breakpoint enumeration — max of a
     concave PL min attained at crossings/endpoints):
     corrected t*: −1/4: 0, 0: 1, +1/4: 0;
     as-written t:  −1/4: 0, 0: 0, +1/4: 2/5;
     DEMONSTRATION: as-written mispredicts at t=0 (says
     dim ≤ 0; actual 1 — defect (b), vacuous u3|_H ≡ 0 in
     the min) AND at t=+1/4 (says dim = 1; actual 0 —
     defect (a), the missing extra entry −t·x2); the
     corrected margin reads all three t correctly.
  Part B (E3's (u1,u2) — defect (b) at the zero-branch):
  B1 as-written margin at t=0 = 0 (vacuous u0|_H ≡ 0 caps)
     → mispredicts (actual level-2 dim 1);
  B2 corrected margins: t=0: 2 (> 0 → dim = d−1 = 1 ✓);
     t≠0: 0 (NV = {u3|_H, extra −t·x2} — u0|_H ≡ 0 vacuous,
     dropped) → dim ≤ 0, actual 0 ✓;
  B3 span-census: on both families the NV census via span
     conditions (e ∈ span_affine(A)) equals the direct
     restricted-form census.

Exact Fractions; CPU-only; no randomness; no grids (all
margins/LP values via exact vertex/breakpoint arithmetic).
Output preserved in m007_sidefree_probe5-output.txt.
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

PARENT = ("P", (1, 0, 1, 1))
TS = (F(-1, 4), F(0), F(1, 4))


def net5(t):
    """E5: u0 = x2, u1 = x1 pinned; u2 = x1 - t*x2;
    u3 = x1 + t*x2."""
    return rp.Net([2, 4, 1, 1], [
        ([[F(0), F(1)], [F(1), F(0)],
          [F(1), F(-t)], [F(1), F(t)]],
         [F(0), F(0), F(0), F(0)]),
        ([[F(1), F(0), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def net5m(t):
    """E5's M' sub-net for the pair (u1,u2): rows u0, u3."""
    return rp.Net([2, 2, 1, 1], [
        ([[F(0), F(1)], [F(1), F(t)]], [F(0), F(0)]),
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def check(label, ok, fails):
    print(f"   {label}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(label)
    return fails


def dim1(constraints):
    """constraints: (c, k) meaning c*x >= k, x in [-2,2].
    Returns dim None/0/1 (exact)."""
    lo, hi = F(-2), F(2)
    for c, k in constraints:
        if c == 0:
            if k > 0:
                return None
        elif c > 0:
            lo = max(lo, k / c)
        else:
            hi = min(hi, k / c)
    if lo > hi:
        return None
    return 0 if lo == hi else 1


def margin1d(forms):
    """max over x in [-2,2] of min of affine forms (c, b).
    Exact: the min of affine forms is concave PL; its max
    over the interval is attained at a pairwise crossing or
    an endpoint."""
    cands = {F(-2), F(2)}
    for i in range(len(forms)):
        for j in range(i + 1, len(forms)):
            ci, bi = forms[i]
            cj, bj = forms[j]
            if ci != cj:
                x = (bj - bi) / (ci - cj)
                if -2 < x < 2:
                    cands.add(x)
    best = None
    for x in sorted(cands):
        v = min(c * x + b for (c, b) in forms)
        if best is None or v > best:
            best = v
    return best


def _solve_square(Amat, bvec):
    """Exact solve of n×n system; None if singular."""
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
    """max obj·y s.t. c·y >= k for (c, k) in cons.  Exact
    vertex enumeration (feasible set pointed and the
    optimum bounded — both hold here: y[0], y[1] are boxed
    and y[2] <= 2).  Returns the optimal value or None if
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


def e5_s_value(t):
    """Exact LP value of the level-1 margin for the pair
    (u1,u2): max v s.t. -x1 >= v, x1 - t*x2 >= v, x2 >= 0,
    x1 + t*x2 >= 0, box.  y = (x1, x2, v)."""
    cons = [
        ((F(-1), F(0), F(-1)), F(0)),    # -x1 - v >= 0
        ((F(1), F(-t), F(-1)), F(0)),    # x1 - t*x2 - v >= 0
        ((F(0), F(1), F(0)), F(0)),      # x2 >= 0
        ((F(1), F(t), F(0)), F(0)),      # x1 + t*x2 >= 0
        ((F(1), F(0), F(0)), F(-2)),     # x1 >= -2
        ((F(-1), F(0), F(0)), F(-2)),    # x1 <= 2
        ((F(0), F(-1), F(0)), F(-2)),    # x2 <= 2
        ((F(0), F(1), F(0)), F(-2)),     # x2 >= -2
    ]
    return lp_max((F(0), F(0), F(1)), cons)


def e5_aside_forms(t, corrected):
    """A-side margin forms (c, b) on the slice x1 = 0
    (coordinate x2).  corrected=False: the AS-WRITTEN (F)
    margin (M' entries only: u0|, u3|, box — extra entry
    omitted, vacuous entries NOT dropped); corrected=True:
    min over NON-vacuous M''-entries (u0|, u3|, extra,
    box)."""
    u0 = (F(1), F(0))            # x2
    u3 = (t, F(0))               # t*x2
    extra = (-t, F(0))           # -t*x2
    forms = []
    if corrected:
        for f in (u0, u3, extra):
            if f != (F(0), F(0)):
                forms.append(f)
    else:
        forms.extend([u0, u3])
    forms.extend([(F(-1), F(2)), (F(1), F(2))])  # x2-slacks
    return forms


def e5_aside_dim(t):
    return dim1([(F(1), F(0)), (t, F(0)), (-t, F(0))])


def e5_bside_dim(t):
    return dim1([(F(1), F(0)), (-t, F(0)), (2 * t, F(0))])


def part_A():
    fails = []
    print("Part A: family E5 — the defect-(a) demonstrator")
    for t, want_dim, want_pairs in (
            (F(-1, 4), 0, []), (F(0), 1,
                                 [("u1", "u2"), ("u1", "u3")]),
            (F(1, 4), 0, [])):
        net = net5(t)
        certs, key, attrs, degmiss, st = M.analyze(net)
        lists = M.mask_lists(net)
        dim, _ = M.dim_pts(M.to_cons(lists[PARENT]), 2)
        prs = sorted(set(
            (c[2], c[3]) for c in certs
            if c[0] == "pair" and c[1] == PARENT))
        others = [c for c in certs
                  if c[1] == PARENT and c[0] != "pair"]
        ok = dim == want_dim and prs == want_pairs
        print(f"   A1/A2 t={t}: parent dim {dim} "
              f"(want {want_dim}), pairs {prs} -> "
              f"{'PASS' if ok else 'FAIL'}")
        print(f"      other certs at mask: {others}")
        fails = check(f"A1/A2 t={t}", ok, fails)
    for t in TS:
        lists = M.mask_lists(net5m(t))
        dim, _ = M.dim_pts(M.to_cons(lists[("P", (1, 1))]), 2)
        fails = check(
            f"A3 t={t}: M' sub-net dim {dim} (want 2, clean)",
            dim == 2, fails)
    for t in TS:
        s = e5_s_value(t)
        fails = check(
            f"A4 t={t}: exact LP value s = {s} (want 0)",
            s == 0, fails)
    for t, want in zip(TS, (0, 1, 0)):
        da, db = e5_aside_dim(t), e5_bside_dim(t)
        fails = check(
            f"A5 t={t}: A-side dim {da}, B-side dim {db} "
            f"(want {want},{want}; max = dim R_M)",
            da == want and db == want, fails)
    want_corr = {F(-1, 4): F(0), F(0): F(1),
                 F(1, 4): F(0)}
    want_aswr = {F(-1, 4): F(0), F(0): F(0),
                 F(1, 4): F(2, 5)}
    for t in TS:
        mc = margin1d(e5_aside_forms(t, corrected=True))
        ma = margin1d(e5_aside_forms(t, corrected=False))
        ok = (mc == want_corr[t] and ma == want_aswr[t])
        print(f"   A6 t={t}: corrected margin {mc} "
              f"(want {want_corr[t]}), as-written {ma} "
              f"(want {want_aswr[t]}) -> "
              f"{'PASS' if ok else 'FAIL'}")
        fails = check(f"A6 t={t}", ok, fails)
    print("   A6 DEMONSTRATION:")
    for t in TS:
        ma = margin1d(e5_aside_forms(t, corrected=False))
        actual = e5_aside_dim(t)
        pred = 1 if ma > 0 else (None if ma < 0 else 0)
        wrong = pred != actual
        tag = ("MISPREDICTS (defect "
               + ("a" if t > 0 else "b") + ")") if wrong \
            else "accidentally right"
        print(f"      t={t}: as-written {ma} -> predicts "
              f"{pred}, actual {actual}: {tag}")
        if t == F(0) or t == F(1, 4):
            fails = check(
                f"A6 t={t}: as-written MISPREDICTS (the "
                f"registered flaw)", wrong, fails)
        else:
            fails = check(
                f"A6 t={t}: as-written accidentally right",
                not wrong, fails)
    return fails


def part_B():
    fails = []
    print("Part B: E3's (u1,u2) — defect (b) at the "
          "zero-branch; span census")
    # E3 pair (u1,u2): A = u1 = x1; cut x1 = 0; M' =
    # {u0, u3, box}: u0|_H = 0 (VACUOUS), u3|_H = t*x2;
    # extra u2|_H = -t*x2.

    def e3_forms(t, corrected):
        u0 = (F(0), F(0))
        u3 = (t, F(0))
        extra = (-t, F(0))
        forms = []
        if corrected:
            for f in (u0, u3, extra):
                if f != (F(0), F(0)):
                    forms.append(f)
        else:
            forms.extend([u0, u3])
        forms.extend([(F(-1), F(2)), (F(1), F(2))])
        return forms

    def e3_aside_dim(t):
        return dim1([(t, F(0)), (-t, F(0))])

    for t, want_dim in zip(TS, (0, 1, 0)):
        actual = e3_aside_dim(t)
        ma = margin1d(e3_forms(t, corrected=False))
        mc = margin1d(e3_forms(t, corrected=True))
        fails = check(
            f"B1/B2 t={t}: E3 (u1,u2) level-2 dim {actual} "
            f"(want {want_dim})", actual == want_dim, fails)
        if t == 0:
            pred = 1 if ma > 0 else (None if ma < 0 else 0)
            fails = check(
                f"B1 t=0: as-written {ma} predicts {pred}, "
                f"actual {actual} — MISPREDICTS (defect b)",
                ma == 0 and pred != actual, fails)
            fails = check(
                f"B2 t=0: corrected margin {mc} (want 2 > "
                f"0) -> dim = d-1 = 1",
                mc == 2 and actual == 1, fails)
        else:
            fails = check(
                f"B2 t={t}: corrected margin {mc} (want 0)"
                f" -> dim <= 0, actual {actual}",
                mc == 0 and actual == 0, fails)
    # B3: span census vs direct census (A = x1 = (1,0,0))
    for name, cand_fn in (
            ("E5", lambda t: [(F(0), F(1), F(0)),
                              (F(1), F(0), F(0)),
                              (F(1), F(-t), F(0)),
                              (F(1), F(t), F(0))]),
            ("E3", lambda t: [(F(1), F(0), F(0)),
                              (F(1), F(0), F(0)),
                              (F(1), F(-t), F(0)),
                              (F(1), F(t), F(0))])):
        for t in (F(0), F(1, 4)):
            for idx, form in enumerate(cand_fn(t)):
                span_ok = _in_span(form, [(F(1), F(0), F(0))])
                direct = (form[1] == 0 and form[2] == 0)
                fails = check(
                    f"B3 {name} t={t} u{idx}: span-census "
                    f"{span_ok} = direct {direct}",
                    span_ok == direct, fails)
    return fails


def _in_span(form, stack):
    """form in the linear span of stack?  (Exact rank
    comparison.)"""
    def rank(rows):
        rows = [r[:] for r in rows]
        m, ncols = len(rows), len(rows[0])
        r = 0
        for col in range(ncols):
            piv = None
            for i in range(r, m):
                if rows[i][col] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            for i in range(m):
                if i != r and rows[i][col] != 0:
                    f = rows[i][col] / rows[r][col]
                    rows[i] = [a - f * b for a, b in
                               zip(rows[i], rows[r])]
            r += 1
            if r == m:
                break
        return r
    return rank([list(s) for s in stack]) == \
        rank([list(s) for s in stack] + [list(form)])


def main():
    fails = part_A() + part_B()
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
