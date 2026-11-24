#!/usr/bin/env python3
"""lambda76 chunk A audit, items (i) and (ii).

(i)   Mechanism A as an IDENTITY (algebraic, exact): the affine
      restriction of outer unit j's pre-activation to a parent p is
      v_j|p(x) = w_j D_p W1 x + (w_j D_p b1 + b2_j); parent-invariance
      across p,p' iff w_j kills the columns where D_p, D_p' differ
      (this includes the CONSTANT part u_j = w_j D_p b1 + b2_j).
      Plus the 2-hinge subset-term analysis: within one parent, two
      distinct live outer combos with equal terms force parallel
      forms.  Tested abstractly (random exact cases) and concretely
      on N* (hand-enumerated parents x combos, exact Fractions).
(ii)  N* re-verified with the FROZEN machinery (reps.build via
      run_fd27): 9 realizable patterns -> 4 distinct terms; plus an
      INDEPENDENT direct verification (own grid, own convention,
      3+ non-collinear witnesses per pattern, all-points check).
"""
import importlib.util
import os
from fractions import Fraction as F
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/Users/yannikheizmann/github/research"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except SystemExit:
        pass
    return mod


fd27 = _load("fd27", REPO + "/experiments/exp-027-reduced-wall-dags/run_fd27.py")
rp = fd27.rp
reps = fd27.reps


def build_star(b22):
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(1), F(-1)]], [F(0), F(b22)]),
        ([[F(1), F(1)]], [F(0)]),
    ])


print("== (i-a) Mechanism A identity: abstract exact test ==")
# random-ish but deterministic small integer cases; n1 = 2 inner units.
cases = 0
bad = 0
bad2 = [0]
degen = [0]
vals = [F(v) for v in (-2, -1, -1, 0, 1, 2, 3)]
idx = 0
for W1_00 in vals[:5]:
    for W1_01 in vals[:5]:
        for b1_0 in vals[3:]:
            for w in product(vals[:6], repeat=2):
                for b2j in (F(0), F(-1), F(2)):
                    idx += 1
                    if idx % 7 != 0:
                        continue
                    W1 = [[W1_00, W1_01], [F(1), F(-2)]]
                    b1 = [b1_0, F(1)]
                    for pa in product((0, 1), repeat=2):
                        for pb in product((0, 1), repeat=2):
                            if pa == pb:
                                continue
                            def restr(mask):
                                D = [[F(mask[0]), F(0)],
                                     [F(0), F(mask[1])]]
                                # slope vector: w D W1 ; const: w D b1 + b2j
                                sl = [sum(w[t] * D[t][t] * W1[t][r]
                                           for t in range(2))
                                      for r in range(2)]
                                co = sum(w[t] * D[t][t] * b1[t]
                                         for t in range(2)) + b2j
                                return (sl[0], sl[1], co)
                            ra, rb = restr(pa), restr(pb)
                            equal = (ra == rb)
                            diffcols = [k for k in range(2)
                                        if pa[k] != pb[k]]
                            kills = all(w[k] == 0 for k in diffcols)
                            # classify degeneracies: dead inner units
                            # (W1 row and b1 entry both 0) and duplicate
                            # inner rows (identical affine forms)
                            dead = [k for k in range(2)
                                    if W1[k] == [F(0), F(0)]
                                    and b1[k] == 0]
                            dup = (W1[0] == W1[1] and b1[0] == b1[1])
                            generic = (not dead and not dup)
                            cases += 1
                            if kills and not equal:
                                bad += 1  # direction used by Mechanism A
                                print("  DIR-A FAILURE", W1, b1, w, b2j,
                                      pa, pb, ra, rb)
                            if generic and equal and not kills:
                                bad2[0] += 1
                                print("  GENERIC CONVERSE FAILURE",
                                      W1, b1, w, b2j, pa, pb)
                            if (not generic) and equal and not kills:
                                degen[0] += 1
print("abstract identity test: %d parent-pairs; Mechanism-A direction"
      " (kills => invariance) failures: %d; converse failures on"
      " GENERIC nets (live, distinct inner rows): %d; converse"
      " failures explained by dead/duplicate inner units: %d"
      % (cases, bad, bad2[0], degen[0]))

print()
print("== (i-b) 2-hinge subset-term analysis: abstract exact test ==")
# within one parent: two distinct live combos with equal affine terms
# must force parallel forms among the symmetric-difference units.
import random
rng = random.Random(76)
cases = 0
nonparallel_collisions = 0
parallel_collisions = 0
for _ in range(3000):
    v1 = (F(rng.randint(-3, 3)), F(rng.randint(-3, 3)),
          F(rng.randint(-3, 3)))
    v2 = (F(rng.randint(-3, 3)), F(rng.randint(-3, 3)),
          F(rng.randint(-3, 3)))
    o1, o2 = F(rng.choice([-2, -1, 1, 2])), F(rng.choice([-2, -1, 1, 2]))
    # live = nonzero form
    if v1 == (0, 0, 0) or v2 == (0, 0, 0):
        continue
    def term(combo):
        s = (F(0), F(0), F(0))
        if 1 in combo:
            s = (s[0] + o1 * v1[0], s[1] + o1 * v1[1], s[2] + o1 * v1[2])
        if 2 in combo:
            s = (s[0] + o2 * v2[0], s[1] + o2 * v2[1], s[2] + o2 * v2[2])
        return s
    for ca, cb in combinations([(), (1,), (2,), (1, 2)], 2):
        cases += 1
        if term(ca) == term(cb):
            # are v1, v2 parallel (proportional affine functions)?
            par = (v1[0] * v2[1] == v1[1] * v2[0] and
                   v1[0] * v2[2] == v1[2] * v2[0] and
                   v1[1] * v2[2] == v1[2] * v2[1])
            if par:
                parallel_collisions += 1
            else:
                nonparallel_collisions += 1
print("subset-term test: %d combo pairs; equal-term collisions: "
      "%d ALL with parallel forms, %d with non-parallel forms"
      % (cases, parallel_collisions, nonparallel_collisions))

print()
print("== (i-c) N* hand enumeration: within-parent injectivity ==")
# N*: W1 = I, b1 = 0  => parents = quadrants.  v1 = z1 (w=(1,0),
# b2_1=0); v2 = z1 - z2 - 1 (w=(1,-1), b2_2=-1); outw=(1,1).
net = build_star(F(-1))
within_collisions = []
cross_equal = []
for s1, s2 in product((0, 1), repeat=2):
    z = {1: (lambda x: x[0]) if s1 else (lambda x: F(0)),
         2: (lambda x: x[1]) if s2 else (lambda x: F(0))}
    def v1(x): return z[1](x)
    def v2(x): return z[1](x) - z[2](x) - 1
    forms = {1: v1, 2: v2}
    probe = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
    fvals = {j: [forms[j](p) for p in probe] for j in (1, 2)}
    live_units = {j for j in (1, 2)
                  if fvals[j] != [F(0), F(0), F(0)]}

    # feasibility: the combo's activation region within the parent
    # must be 2D (vertex enumeration on parent cone + box + signs)
    def cell_is_2d(combo):
        cons = [((F(1), F(0)), F(10)), ((F(-1), F(0)), F(10)),
                ((F(0), F(1)), F(10)), ((F(0), F(-1)), F(10))]
        # parent cone: sigma_k = 1 means u_k > 0  (a.x <= b form)
        cons.append(((F(-1), F(0)) if s1 else (F(1), F(0)), F(0)))
        cons.append(((F(0), F(-1)) if s2 else (F(0), F(1)), F(0)))
        for j in live_units:
            # affine form (a1, a2, c) of v_j in this parent
            vv = fvals[j]
            ja1, ja2, jc = vv[1] - vv[0], vv[2] - vv[0], vv[0]
            if j in combo:      # v_j >= 0  <=>  -(a.x + c) <= -c
                cons.append(((-ja1, -ja2), -jc))
            else:               # v_j <= 0
                cons.append(((ja1, ja2), -jc))
        pts = []
        for (c1, c2) in combinations(cons, 2):
            (a1, b1_), (a2, b2_) = c1, c2
            det = a1[0] * a2[1] - a1[1] * a2[0]
            if det == 0:
                continue
            px = (b1_ * a2[1] - a1[1] * b2_) / det
            py = (a1[0] * b2_ - b1_ * a2[0]) / det
            if all(q[0][0] * px + q[0][1] * py <= q[1] for q in cons):
                pts.append((px, py))
        for (p1, p2, p3) in combinations(set(pts), 3):
            d = ((p2[0] - p1[0]) * (p3[1] - p1[1]) -
                 (p2[1] - p1[1]) * (p3[0] - p1[0]))
            if d != 0:
                return True
        return False

    live_combos = [c for c in ((), (1,), (2,), (1, 2))
                   if all(j in live_units for j in c) and cell_is_2d(c)]
    terms = {}
    for combo in live_combos:
        vals_ = [sum(forms[j](p) for j in combo) for p in probe]
        a1 = vals_[1] - vals_[0]
        a2 = vals_[2] - vals_[0]
        c = vals_[0]
        terms[combo] = (a1, a2, c)
    for ca, cb in combinations(live_combos, 2):
        if terms[ca] == terms[cb]:
            within_collisions.append((s1, s2, ca, cb, terms[ca]))
    for combo in live_combos:
        cross_equal.append(((s1, s2), combo, terms[combo]))
# cross-parent equal-term live combos:
eq = 0
for (sa, ca, ta) in cross_equal:
    for (sb, cb, tb) in cross_equal:
        if (sa, ca) >= (sb, cb):
            continue
        if ta == tb:
            eq += 1
            print("  cross-parent shared term %s: parent%s combo%s "
                  "== parent%s combo%s" % (ta, sa, ca, sb, cb))
print("within-parent equal-term collisions (distinct live combos): %d"
      % len(within_collisions))
print("cross-parent equal-term live-combo pairs: %d" % eq)

print()
print("== (ii) N* with the FROZEN machinery ==")
rep = reps.build(net)
region = rep["region"]
walls = region["walls"]
table = region["table"]
terms = region["terms"]
P = region["pieces"]
pats = sorted(table)
n_term_ids = len(set(table.values()))
n_terms = len(set(terms))
print("W=%d  P(pieces)=%d  |table|=%d  distinct piece-ids in table=%d  "
      "distinct terms=%d" % (len(walls), P, len(pats), n_term_ids, n_terms))
print("walls: %s" % [tuple(map(str, w)) for w in walls])
groups = {}
for q in pats:
    groups.setdefault(table[q], []).append(q)
for pid in sorted(groups):
    g, c0 = terms[pid]
    print("  piece %d <- patterns %s : term (%s)x1 + (%s)x2 + (%s)"
          % (pid, groups[pid], g[0], g[1], c0))
cnt = {}
for pid in groups:
    g, c0 = terms[pid]
    cnt[(str(g[0]), str(g[1]), str(c0))] = len(groups[pid])
print("sharing structure (term -> #patterns): %s" % cnt)
print("frozen-output match: 9->4: %s" % (len(pats) == 9 and n_term_ids == 4))

print()
print("== (ii-b) INDEPENDENT direct verification (own grid/convention) ==")
# grid step 1/4 on [-4,4]^2, exact Fractions; pattern bits computed
# with the route_eval convention (a.x + c >= 0 -> 1, MSB = wall 0);
# points exactly ON a wall are treated separately (still checked
# against both adjacent pieces' terms via f, but not as witnesses).
LO, HI, ST = F(-4), F(4), F(1, 4)
n = int((HI - LO) / ST)
by_pat = {}
onwall = 0
for i in range(n + 1):
    x = LO + i * ST
    for j in range(n + 1):
        y = LO + j * ST
        pi = 0
        on = False
        for (a1, a2, c) in walls:
            v = a1 * x + a2 * y + c
            if v == 0:
                on = True
            pi = (pi << 1) | (1 if v >= 0 else 0)
        if on:
            onwall += 1
            continue
        by_pat.setdefault(pi, []).append((x, y))
bad = 0
witnessed = 0
for q in pats:
    pts = by_pat.get(q, [])
    assert len(pts) >= 3, "pattern %d: only %d interior grid pts" % (q, len(pts))
    # 3 non-collinear witnesses
    trip = None
    for (p1, p2, p3) in combinations(pts, 3):
        d = ((p2[0] - p1[0]) * (p3[1] - p1[1]) -
             (p2[1] - p1[1]) * (p3[0] - p1[0]))
        if d != 0:
            trip = (p1, p2, p3)
            break
    assert trip is not None, "pattern %d: no non-collinear witness" % q
    witnessed += 1
    g, c0 = terms[table[q]]
    for p in pts:  # ALL interior grid points of the pattern, not just 3
        if g[0] * p[0] + g[1] * p[1] + c0 != rp.forward(net, p)[0][0]:
            bad += 1
            if bad < 5:
                print("  MISMATCH pat %d at %s" % (q, p))
extra = [q for q in by_pat if q not in table]
print("independent verification: %d/%d patterns witnessed (3 non-collinear"
      " + full-cell check), %d term mismatches; grid pts on walls: %d; "
      "grid-only patterns not in table: %s"
      % (witnessed, len(pats), bad, onwall, extra))
# also: every interior grid point's pattern must be realizable
missing = [q for q in by_pat if q not in table]
print("all interior-grid patterns realizable: %s" % (not missing))
# frozen route_eval cross-check
rt_bad = 0
for q, pts in by_pat.items():
    for p in pts[:5]:
        if reps.route_eval(net, rep, p) != rp.forward(net, p)[0][0]:
            rt_bad += 1
print("frozen route_eval vs net on sample: %d mismatches" % rt_bad)
