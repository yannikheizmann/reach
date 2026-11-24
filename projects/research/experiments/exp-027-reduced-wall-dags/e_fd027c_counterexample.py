#!/usr/bin/env python3
"""E-FD-027-c layer (pre-registered in this docstring BEFORE this
run; a dated post-hoc analysis layer for exp-027, the E-FD026-a/b
pattern): the piece-injectivity open question — CLOSED BY
COUNTEREXAMPLE, in-class.

Pre-registered claims under test (derived by hand this window,
window 8, second half):

  C1  The hand-constructed net N* (below, all-integer
      parameters) is a [2,2,2,1] net whose pattern->term table
      is NOT injective: predicted 9 realizable patterns -> 4
      distinct terms (the constant 0 shared by 3 patterns; the
      term x shared by 4).
  C2  Mechanism A (cross-parent identity): an outer unit reading
      exactly ONE inner unit (w_j = (alpha, 0)) contributes the
      SAME affine function of x in every parent where that inner
      unit is active; cells in different parents with the same
      outer active set share terms FORCEDLY (an identity, not a
      codim-3 coincidence) — piece-injectivity fails on the
      codim-1 stratum {some W2 entry pattern (alpha, 0) or
      (0, alpha)}.
  C3  Mechanism B (zero-jump wall segments): walls are full
      lines with a genuine kink SOMEWHERE; on kinkless segments
      the adjacent arrangement cells share terms while remaining
      distinct patterns.
  C4  The 419/419 census observation is EXPLAINED: the frozen
      generators force every W2/outw entry nonzero (the
      exp-028 LCG random_net nonzero rule), excluding the
      codim-1 Mechanism-A stratum by construction; the family
      nets (W=1, P=2) are trivially pattern-injective.
  C5  DAG consequence (measured with the frozen exp-027
      builder): with repeated term labels, R1 subtree sharing
      FIRES in piece mode: N = 6 != |S| - 1 = 8, L = 4 — the
      E-FD026-b corollary (N = |S| - 1) is NOT a law; genuine
      in-class DAG content exists.

Procedure: build N* with the frozen reps/rp; dump region
(walls, patterns, terms); verify predicted terms per pattern by
DIRECT evaluation of f against the shared affine function at 3
non-collinear rational points per pattern cell; run the frozen
exp-027 analyze() and record both modes' N/L/canon/r2v; verify
the generalization claim C2 by a 1-parameter family (vary b2_2)
staying non-injective.
"""
import importlib.util
import json
import os
from fractions import Fraction as F
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", os.path.join(HERE, "run_fd27.py"))
rp = fd27.rp
reps = fd27.reps

OUT = {}


def build_star(b22):
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(1), F(-1)]], [F(0), F(b22)]),
        ([[F(1), F(1)]], [F(0)]),
    ])


# ---- C1: the counterexample net (b22 = -1) ----
net = build_star(F(-1))
rep = reps.build(net)
region = rep["region"]
walls = [tuple(w) for w in region["walls"]]
table = region["table"]
terms = region["terms"]
pats = sorted(table)
OUT["walls"] = [str(w) for w in walls]
OUT["patterns"] = {str(p): table[p] for p in pats}
OUT["terms"] = {i: [str(c) for c in t] for i, t in enumerate(terms)}
n_pat = len(pats)
n_term = len({table[p] for p in pats})
print("C1: %d patterns -> %d distinct terms (piece-injectivity %s)"
      % (n_pat, n_term,
         "HELD" if n_pat == n_term else "REFUTED"))
OUT["C1"] = {"patterns": n_pat, "terms": n_term,
             "refuted": n_pat != n_term}

# direct per-pattern term verification: 3 non-collinear rational
# points per pattern cell, f vs the shared affine function
BOXLO, BOXHI = F(-4), F(4)


def pattern_points(pat, walls):
    cons = [((F(1), F(0)), F(4)), ((F(-1), F(0)), F(4)),
            ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]
    for j, (a, b, c) in enumerate(walls):
        bit = (pat >> (len(walls) - 1 - j)) & 1
        s = 1 if bit else -1          # convention resolved below
        cons.append(((s * a, s * b), -s * c))
    return cons


def dim2d(cons):
    """exact 2D feasibility (a.x <= b) — Fourier–Motzkin-free
    direct method: vertex sampling like exp-004's convention."""
    pts = []
    for (c1, c2) in combinations(cons, 2):
        (a1, b1), (a2, b2) = c1, c2
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        px = (b1 * a2[1] - a1[1] * b2) / det
        py = (a1[0] * b2 - b1 * a2[0]) / det
        if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
            pts.append((px, py))
    return pts


bad = 0
for pat in pats:
    # resolve the sign convention: a pattern is feasible with
    # some sign assignment; try both and take the feasible one
    feas = None
    for flip in (1, 0):
        cons = [((F(1), F(0)), F(4)), ((F(-1), F(0)), F(4)),
                ((F(0), F(1)), F(4)), ((F(0), F(-1)), F(4))]
        for j, (a, b, c) in enumerate(walls):
            bit = ((pat >> (len(walls) - 1 - j)) & 1) ^ flip
            s = F(1) if bit else F(-1)
            cons.append(((s * a, s * b), -s * c))
        pts = dim2d(cons)
        if len(pts) >= 3:
            trip = None
            for (p1, p2, p3) in combinations(sorted(set(pts)), 3):
                d = (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
                    (p2[1] - p1[1]) * (p3[0] - p1[0])
                if d != 0:
                    trip = (p1, p2, p3)
                    break
            if trip:
                feas = trip
                break
    assert feas is not None, "pattern %d has no witness cell" % pat
    (g, c0) = terms[table[pat]]
    for p in feas:
        lhs = g[0] * p[0] + g[1] * p[1] + c0
        rhs = reps.net_eval(net, p)
        if lhs != rhs:
            bad += 1
            print("  MISMATCH pattern %d at %s: term says %s, f = %s"
                  % (pat, p, lhs, rhs))
print("C1-direct: term verification over %d patterns, %d mismatches"
      % (n_pat, bad))
OUT["C1"]["direct_mismatches"] = bad

# ---- C5: the frozen exp-027 DAG measurement ----
r = fd27.analyze("COUNTER", net, False, None)
m = r["modes"]["piece"]
print("C5: W=%d P=%d T=%d dead=%d | piece mode N=%s L=%s "
      "(|S|-1 = %d) canon=%s r2v=%d" %
      (r["W"], r["P"], r["T"], r["dead"], m["N"], m["L"],
       len(pats) - 1, m["canon"], len(m["r2v_strict_firings"])))
OUT["C5"] = {"W": r["W"], "P": r["P"], "T": r["T"],
             "N": m["N"], "L": m["L"], "canon": m["canon"],
             "r2v": len(m["r2v_strict_firings"]),
             "Sn": len(pats) - 1}

# ---- C2 generalization: the codim-1 stratum family ----
fam_ok = 0
for b22 in (F(-2), F(-1), F(-1, 2), F(-3), F(-1, 4), F(-5)):
    n2 = build_star(b22)
    reg2 = reps.build(n2)["region"]
    t2 = reg2["table"]
    n_p = len(t2)
    n_t = len(set(t2.values()))
    same = n_p != n_t
    fam_ok += same
    print("C2 family b2_2=%s: %d patterns -> %d terms (non-injective: %s)"
          % (b22, n_p, n_t, same))
OUT["C2"] = {"family_noninjective": fam_ok}

json.dump(OUT, open(os.path.join(HERE, "e-fd027c-output.json"), "w"),
          indent=1)
print("saved -> e-fd027c-output.json")
