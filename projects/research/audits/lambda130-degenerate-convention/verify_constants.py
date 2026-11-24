"""λ130 (unit 146) — first-hand per-pair verification for the 7
degenerate residue pairs (17, 20, 21, 32, 48, 63, 70).

Stream construction COPIED VERBATIM from the λ109 convention
(audits/lambda109-gauge-orbit-atlas/atlas_census.py l.72–92, itself
copied verbatim from audits/l78-fg-p1-verify2.py l.26–45; frozen-sub
seed 20261120, fresh seed 20261122; raw 1-based index; the original
stateful modules are NEVER imported). f_eval / kink_lines /
arrangement_vertices copied verbatim from atlas_census.py l.168–232
(E1/E3 engines). This lane only needs the PARAMETER tuples (no rp.Net),
so the stream consumption order is reproduced directly.

Seconds-scale: 7 pairs x 2 endpoints, exact Fractions, no floats.

Checks per pair:
  (1) f constant on the arrangement-vertex set of EACH side (rep, vs);
  (2) the constant VALUE on each side — same or different;
  (3) cross-check: E3 equality rep-vs on the box (vertex values);
  (4) 17x17 grid corroboration of constancy per side;
  (5) the full 91-pair f_box_constant count (rep side), cross-checked
      against the frozen λ109 flags (the flag's e3_constant(pa) is
      computed on the REP side only — this is the datum the memo
      hinges on).
"""

import json
from fractions import Fraction as F
from itertools import combinations

# ---- verbatim stream (λ78/λ99/λ109 convention) ----

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x

def params_n(seed, n):
    """The make_net construction order (W1 2x2, b1, W2 2x2, b2, outw),
    parameter tuples only (rp.Net not needed for f_eval)."""
    g = lcg(seed)
    p = None
    for _ in range(1, n + 1):
        def v():
            return F(next(g) % 5 - 2)
        W1 = [[v(), v()], [v(), v()]]
        b1 = [v(), v()]
        W2 = [[v(), v()], [v(), v()]]
        b2 = [v(), v()]
        outw = [v(), v()]
        p = (W1, b1, W2, b2, outw)
    return p

SEEDS = {"frozen-sub": 20261120, "fresh": 20261122}

# ---- verbatim engines (λ109 atlas_census.py) ----

def sigma(z):
    return z if z > 0 else F(0)

def f_eval(p, x):
    W1, b1, W2, b2, outw = p
    h = [sigma(W1[i][0] * x[0] + W1[i][1] * x[1] + b1[i]) for i in range(2)]
    g = [sigma(W2[j][0] * h[0] + W2[j][1] * h[1] + b2[j]) for j in range(2)]
    return outw[0] * g[0] + outw[1] * g[1]

def line_point(p1, p2):
    (a1, b1_, c1), (a2, b2_, c2) = p1, p2
    det = a1 * b2_ - a2 * b1_
    if det == 0:
        return None
    return ((c1 * b2_ - c2 * b1_) / det, (a1 * c2 - a2 * c1) / det)

def kink_lines(p):
    W1, b1, W2, b2, outw = p
    lines = []
    for i in range(2):
        a1, a2 = W1[i]
        if (a1, a2) != (0, 0):
            lines.append((a1, a2, b1[i]))
    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
        for j in range(2):
            ae0 = ae1 = F(0)
            c = b2[j]
            for i in range(2):
                if s[i]:
                    ae0 += W2[j][i] * W1[i][0]
                    ae1 += W2[j][i] * W1[i][1]
                    c += W2[j][i] * b1[i]
            if (ae0, ae1) != (0, 0):
                lines.append((ae0, ae1, c))
    return lines

def box_lines(L):
    return [(F(1), F(0), L), (F(-1), F(0), L),
            (F(0), F(1), L), (F(0), F(-1), L)]

def arrangement_vertices(lines, L):
    pts = []
    seen = set()
    all_lines = list(lines) + box_lines(L)
    for a, b in combinations(all_lines, 2):
        pt = line_point(a, b)
        if pt is None:
            continue
        if abs(pt[0]) > L or abs(pt[1]) > L:
            continue
        if pt in seen:
            continue
        seen.add(pt)
        pts.append(pt)
    return pts

def e3_constant_value(p):
    """(constant?, value or None, n_vertices) — exact on [-2,2]^2."""
    pts = arrangement_vertices(kink_lines(p), F(2))
    vals = [f_eval(p, x) for x in pts]
    const = all(v == vals[0] for v in vals)
    return const, (vals[0] if const else None), len(pts)

def grid17(p):
    """17x17 grid over [-2,2]^2 step 1/4 — set of values (corroboration)."""
    step = F(1, 4)
    vals = set()
    k = -8
    while k <= 8:
        l = -8
        while l <= 8:
            vals.add(f_eval(p, (k * step, l * step)))
            l += 1
        k += 1
    return vals

# ---- the run ----

if __name__ != "__main__":
    # module-level run guard (added after the first execution, which ran
    # at import time — recorded honestly; this file is a λ130 artifact,
    # not frozen)
    raise SystemExit("imported; run as __main__")

L109 = json.load(open(
    "../lambda109-gauge-orbit-atlas/results.json"))["pairs"]
BYI = {r["i"]: r for r in L109}
DEG = [17, 20, 21, 32, 48, 63, 70]

print("=== Per-pair first-hand verification of the 7 degenerates ===")
for i in DEG:
    r = BYI[i]
    (src_r, n_r), (src_v, n_v) = r["rep"], r["vs"]
    pr, pv = params_n(SEEDS[src_r], n_r), params_n(SEEDS[src_v], n_v)
    c_r, v_r, nv_r = e3_constant_value(pr)
    c_v, v_v, nv_v = e3_constant_value(pv)
    grid_r, grid_v = grid17(pr), grid17(pv)
    pts = arrangement_vertices(kink_lines(pr) + kink_lines(pv), F(2))
    e3_eq = all(f_eval(pr, x) == f_eval(pv, x) for x in pts)
    print(f"pair {i}: rep={src_r}#{n_r} vs={src_v}#{n_v}")
    print(f"  rep: constant={c_r} value={v_r} (E3 vertices {nv_r}); "
          f"grid17 values={sorted(str(x) for x in grid_r)}")
    print(f"  vs : constant={c_v} value={v_v} (E3 vertices {nv_v}); "
          f"grid17 values={sorted(str(x) for x in grid_v)}")
    print(f"  SAME constant: {c_r and c_v and (v_r == v_v)}; "
          f"E3 rep=vs on box (own recompute): {e3_eq}; "
          f"frozen flags: E3_equal={r['E3_equal']} "
          f"l78={r['l78_exactly_equal']} f_box_constant="
          f"{r['f_box_constant']} fk_differs={r['fk_differs']}")

print()
print("=== Full-91 recount of the rep-side constant flag (first-hand) ===")
n_const = 0
mismatch = 0
for r in L109:
    (src_r, n_r), _ = r["rep"], r["vs"]
    pr = params_n(SEEDS[src_r], n_r)
    c, _, _ = e3_constant_value(pr)
    if c:
        n_const += 1
    if c != r["f_box_constant"]:
        mismatch += 1
        print(f"  FLAG MISMATCH at pair {r['i']}: mine {c} vs frozen "
              f"{r['f_box_constant']}")
print(f"rep-side f_box_constant: {n_const}/91 (frozen flag count: "
      f"{sum(1 for r in L109 if r['f_box_constant'])}/91); "
      f"flag mismatches vs frozen: {mismatch}")

print()
print("=== How many UNCONNECTED pairs are constant-flagged (the 7) ===")
unc = [r for r in L109 if "UNCONNECTED" in r["verdict"]
       or r["verdict"] == "WITNESS-CANDIDATE-(a)"]
deg_unc = [r["i"] for r in unc if r["f_box_constant"]]
wit_unc = [r["i"] for r in unc if not r["f_box_constant"]]
print(f"unconnected (UNCONNECTED-* or WITNESS-CANDIDATE-(a)): "
      f"{[r['i'] for r in unc]}")
from collections import Counter
print("verdict x constancy:",
      Counter((r['verdict'], r['f_box_constant']) for r in L109))
print(f"  degenerate (constant-flagged): {deg_unc}")
print(f"  witnesses (non-constant): {wit_unc}")
