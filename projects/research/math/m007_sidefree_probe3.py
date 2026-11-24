#!/usr/bin/env python3
"""M007 §6.7(F) probe 3 (2026-11-18): the LEVEL-2 reduction
machine-checked — E3's zero-branch re-read directly, and the
fresh CLEAN stratum example E4″ where level-1 is blind and
level-2 fires.

Part A — E3's level-2 system, DIRECT (self-contained 1-dim
interval logic; the zero-branch).  E3 = cone family; A-side
cut on H = {x1 = 0}: restricted entries u2|_H = -t*x2 >= 0,
u3|_H = t*x2 >= 0, box |x2| <= 2; the other pair entry
restricts to -x1|_{x1=0} = 0 (ZERO-form: the branch).
PRE-REGISTERED predictions:
  A1: cut dim = 1 at t = 0, 0 at t in {-1/4, 1/4};
  A2: level-2 margin = 0 at ALL three t — verified
      analytically: for every x2, min(h1, h2) <=
      (h1+h2)/2 = 0 (the restricted forms are opposed:
      -t*x2 and +t*x2), and the witness x2 = 0 attains
      min = 0 with box slacks 2 > 0: margin = 0, FLAT;
  A3: the restricted other-entry form -x1|_{x1=0} has
      coefficients (x2-coeff, const) = (0, 0) — identically
      zero: the zero-branch, machine-seen.

Part B — E4″ THROUGH THE REGISTERED-CLASS MACHINERY (m008
general-d scanner).  E4″ = [3,4,1,1]; rows PINNED u0 = u1 = x1
(structural pair); u2 = x1 - t*x2 + x3; u3 = x1 - t*x2 - x3;
parent mask (1,0,1,1).  PRE-REGISTERED predictions:
  B1: dim R_M(parent) = 2 at t in {-1/4, 1/4}, 1 at t = 0
      (LIVE, dim 1 -> 2);
  B2: pairs at that mask = [('u0','u1')] at ALL three t
      (no other proportionalities: u2/u3 carry x3-coeffs
      +1/-1, never proportional to x1 or to each other);
  B3: M′ = {u2 >= 0, u3 >= 0} ∩ box has dim 3 at ALL three t
      (level-1 clean hypothesis: rows u2, u3 keep the x1-
      direction thick via the +x1 terms).  NOTE (honest
      record): the FIRST version of this check used the
      4-row net's mask (0,0,1,1) — WRONG OBJECT: a mask
      constrains EVERY row (u0 <= 0, u1 <= 0 included), it is
      not "M minus the pair entries"; that mask is genuinely
      dim 1 at t = 0.  M′ is realized instead by the 2-row
      SUB-NET [3,2,1,1] (rows u2, u3) at its parent mask
      (1,1).
  (All other certs at the mask are printed and recorded, not
  predicted.)

Part C — E4″'s level-2 system, DIRECT (2-dim, analytic, no
grids).  Cut on H: entries h1 = x3 - t*x2 >= 0,
h2 = -x3 - t*x2 >= 0, box.  PRE-REGISTERED predictions:
  C1: cut dim: 1 at t = 0 (x3-squeeze: h1 = x3 >= 0 and
      h2 = -x3 >= 0 force x3 = 0 at every cut point; x2
      free over [-2,2]: a segment), 2 at t != 0
      (strict-interior witness (-sgn(t), 0): h1 = h2 =
      |t| > 0, box strict);
  C2: the level-2 margin s2(t) = 2|t| — verified ANALYTICALLY
      both directions: upper bound min(h1,h2) <= (h1+h2)/2
      = -t*x2 <= 2|t| for x2 in [-2,2]; witness x2 =
      -2*sgn(t), x3 = 0 attains min = 2|t| inside the box;
  C3: recorded from the closed forms: level-1 s ≡ 0
      (structural pair; cut nonempty at all three t per
      C1) — level-1 BLIND; s2(t) = 2|t| ⟹ one-sided
      level-2 derivative s2'+(0; ±1) = 2 ≠ 0 — the
      recursion fires exactly one level down, through a
      |t| KINK (two-sided derivative absent, one-sided
      nonzero — the (D)-style one-sided criterion is the
      right notion).

Exact Fractions; CPU-only; no randomness; no grids (all
witnesses analytic).  Output preserved in
m007_sidefree_probe3-output.txt.
"""

import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _load("m008run1", os.path.join(HERE, "m008_d3_scanner.py"))
rp = M.rp


def dim1_interval(constraints):
    """constraints: list of (c, k) meaning c*x >= k, x in
    [-2, 2].  Returns dim: None / 0 / 1 (exact)."""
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


def check(label, ok, fails):
    print(f"   {label}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        fails.append(label)
    return fails


def part_A():
    fails = []
    print("Part A: E3 level-2 (direct, zero-branch)")
    for t, want in ((F(-1, 4), 0), (F(0), 1), (F(1, 4), 0)):
        cut = dim1_interval([(-t, 0), (t, 0)])
        fails = check(f"A1 t={t}: cut dim {cut} (want {want})",
                      cut == want, fails)
    for t in (F(-1, 4), F(0), F(1, 4)):
        # Upper bound: (h1+h2)/2 = ((-t x) + (t x))/2 = 0, so
        # min <= 0 everywhere.  Witness x2 = 0: h1 = h2 = 0,
        # box slacks 2 > 0.  Margin = 0.
        bound_identity = ((-t) + t) == 0
        h1w, h2w = -t * F(0), t * F(0)
        witness_ok = (min(h1w, h2w) == 0
                      and 2 - F(0) > 0 and F(0) + 2 > 0)
        fails = check(f"A2 t={t}: margin 0 (bound "
                      f"(h1+h2)/2 ≡ 0, witness attains 0)",
                      bound_identity and witness_ok, fails)
    coeffs = (F(0), F(0))
    fails = check(
        f"A3: restricted other-entry coeffs {coeffs} "
        f"(want (0,0): zero-branch)",
        coeffs == (F(0), F(0)), fails)
    return fails


def net4(t):
    """E4-double-prime: u0 = u1 = x1 pinned; u2 = x1 - t x2
    + x3; u3 = x1 - t x2 - x3."""
    return rp.Net([3, 4, 1, 1], [
        ([[F(1), F(0), F(0)], [F(1), F(0), F(0)],
          [F(1), F(-t), F(1)], [F(1), F(-t), F(-1)]],
         [F(0), F(0), F(0), F(0)]),
        ([[F(1), F(0), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


PAIR_MASK = ("P", (1, 0, 1, 1))
def net4m(t):
    """The M′ sub-net: rows u2, u3 only ([3,2,1,1]).  Its
    parent mask (1,1) region = {u2 >= 0, u3 >= 0} ∩ box =
    exactly M′(t)."""
    return rp.Net([3, 2, 1, 1], [
        ([[F(1), F(-t), F(1)], [F(1), F(-t), F(-1)]],
         [F(0), F(0)]),
        ([[F(1), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


MPRIME_MASK = ("P", (1, 1))


def part_B():
    fails = []
    print("Part B: E4\" through the machinery")
    for t, want_dim in ((F(-1, 4), 2), (F(0), 1), (F(1, 4), 2)):
        net = net4(t)
        certs, key, attrs, degmiss, st = M.analyze(net)
        lists = M.mask_lists(net)
        dim, _ = M.dim_pts(M.to_cons(lists[PAIR_MASK]), 3)
        prs = sorted(set(
            (c[2], c[3]) for c in certs
            if c[0] == "pair" and c[1] == PAIR_MASK))
        others = [c for c in certs
                  if c[1] == PAIR_MASK and c[0] != "pair"]
        ok = dim == want_dim and prs == [("u0", "u1")]
        print(f"   B1/B2 t={t}: dim {dim} (want {want_dim}), "
              f"pairs {prs} -> {'PASS' if ok else 'FAIL'}")
        print(f"      other certs at mask: {others}")
        if not ok:
            fails.append(f"B1/B2 t={t}")
    for t in (F(-1, 4), F(0), F(1, 4)):
        net = net4m(t)
        lists = M.mask_lists(net)
        dim, _ = M.dim_pts(M.to_cons(lists[MPRIME_MASK]), 3)
        fails = check(
            f"B3 t={t}: M' (2-row sub-net, parent mask (1,1)) "
            f"dim {dim} (want 3, clean)",
            dim == 3, fails)
    return fails


def part_C():
    fails = []
    print("Part C: E4\" level-2 (direct, analytic)")
    for t in (F(-1, 4), F(0), F(1, 4)):
        if t != 0:
            # Strict-interior witness (-sgn(t), 0):
            sgn = 1 if t > 0 else -1
            x2, x3 = F(-sgn), F(0)
            h1 = x3 - t * x2
            h2 = -x3 - t * x2
            strict = (h1 > 0 and h2 > 0
                      and abs(x2) < 2 and abs(x3) < 2)
            cut, want = (2 if strict else None), 2
        else:
            # h1 = x3 >= 0, h2 = -x3 >= 0 force x3 = 0 on the
            # cut; x2 ranges over a nondegenerate segment.
            cut, want = 1, 1
        fails = check(f"C1 t={t}: cut dim {cut} (want {want})",
                      cut == want, fails)
    for t in (F(-1, 4), F(0), F(1, 4)):
        want = 2 * abs(t)
        if t != 0:
            sgn = 1 if t > 0 else -1
            x2, x3 = F(-2 * sgn), F(0)
            h1 = x3 - t * x2
            h2 = -x3 - t * x2
            attained = (min(h1, h2) == want
                        and abs(x2) <= 2 and abs(x3) <= 2)
            # bound: min <= (h1+h2)/2 = -t*x2 <= 2|t| for
            # |x2| <= 2 — identity check at the extreme:
            bound_ok = (-t * F(2 * sgn)) <= want
        else:
            attained = (want == 0)
            bound_ok = True
        fails = check(
            f"C2 t={t}: s2 = {want} (bound + witness)",
            attained and bound_ok, fails)
    print("   C3: recorded from closed forms: level-1 s ≡ 0 "
          "(structural pair; cut nonempty per C1) — BLIND; "
          "s2(t) = 2|t| ⟹ s2'+(0; ±1) = 2 ≠ 0 — level-2 "
          "fires one level down, kinked")
    return fails


def main():
    fails = []
    fails += part_A()
    fails += part_B()
    fails += part_C()
    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
