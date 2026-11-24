#!/usr/bin/env python3
"""λ87 battery 3: fixed C3 check, D11 non-vacuity, INDEPENDENT §14(ii)
exhaustive content check (my own glue over frozen tropics calls + my own
polygon centroid enumeration) for all 28 nets."""
import json, os
from fractions import Fraction as F
from itertools import combinations
import importlib.util

R = "/Users/yannikheizmann/github/research"
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m
fc1 = load("run_fc1", os.path.join(R, "experiments",
                                   "exp-028-hinge-expansions", "run_fc1.py"))
reps, net_eval = fc1.reps, fc1.reps.net_eval
tropics, e2b, e4 = reps.tropics, reps.e2b, reps.e4
rp = fc1.rp

print("== C3 multiplicities (fixed assertion) ==")
def control_net(o1, o2):
    return rp.Net([2, 2, 2, 1], [
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(1), F(0)], [F(0), F(1)]], [F(0), F(0)]),
        ([[F(o1), F(o2)]], [F(0)])])
A = [(F(a), F(b)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
C3 = control_net(1, -1)
v3 = [net_eval(C3, a) for a in A]
mults = [v3.count(x) for x in sorted(set(v3))]
print("C3 distinct values %s, multiplicities %s (registered 2,5,2): %s"
      % ([str(x) for x in sorted(set(v3))], mults, mults == [2, 5, 2]))

print()
print("== D11 non-vacuity: a region whose table has STRING keys fires ==")
region_bad = {"table": {"10": "a", "2": "b"}, "terms": [], "walls": []}
s1 = json.dumps(region_bad, sort_keys=True, default=str)
r2 = json.loads(s1)
for k in ("table", "piece_patterns"):
    if k in r2:
        r2[k] = {int(kk): vv for kk, vv in r2[k].items()}
print("string-keyed table: canonical dump %r; int-restored re-dump %r; "
      "differ (the check FIRES, not vacuous): %s"
      % (s1, json.dumps(r2, sort_keys=True, default=str),
         s1 != json.dumps(r2, sort_keys=True, default=str)))

print()
print("== INDEPENDENT §14(ii): built affine term vs net_eval at MY "
      "centroid, every full-dim cell, all 28 nets ==")
NETS = [2, 3, 5, 6, 15, 22, 23, 27, 30, 7, 8, 9, 10, 11, 12, 14, 16,
        17, 18, 19, 20, 21, 24, 26, 29, 1, 4, 25]

def my_cells(net):
    """My own glue over FROZEN tropics calls (same public functions the
    exp-050/051 executors call; written independently here)."""
    sigma1 = tropics.net_sigma1(net)
    forms_all = tropics.masked_forms_direct(net)
    big, M = tropics.certified_box(net)
    outw = tropics.net_outw(net)
    n2 = net.sizes[2]
    live = [j for j in range(n2) if outw[j] != 0]
    wF = {j: outw[j] for j in live}
    cells = []
    for s in sorted(forms_all.keys()):
        cons1 = e2b.unit_cons_from_state(sigma1, s) + big
        if e4.dim2d(cons1) != 2:
            continue
        cL, _ = tropics.subset_cells(forms_all[s], live, wF, cons1)
        cells.extend((c["cons"], c["term"]) for c in cL)
    return cells, M

def my_polygon(cons):
    pts = []
    for u, v in combinations(cons, 2):
        (a1, b1), (a2, b2) = u, v
        det = a1[0] * a2[1] - a1[1] * a2[0]
        if det == 0:
            continue
        x = (b1 * a2[1] - a1[1] * b2) / det
        y = (a1[0] * b2 - b1 * a2[0]) / det
        if all(a[0] * x + a[1] * y <= b for a, b in cons):
            pts.append((x, y))
    out = []
    for p in pts:
        if p not in out:
            out.append(p)
    return out

res = json.load(open(os.path.join(
    R, "experiments", "exp-051-h015-comparison-key-census",
    "results-e051.json")))
tot_cells = 0
fails = 0
for k in NETS:
    net, _ = fc1.random_net(k)
    name = "rand%02d" % k
    cells, M = my_cells(net)
    assert len(cells) == res["cohort"][name]["n_cells"], name
    assert str(M) == res["cohort"][name]["M"], name
    for cons, term in cells:
        poly = my_polygon(cons)
        assert len(poly) >= 3, (name, "degenerate polygon")
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        (t0, t1), tb = term
        if tb + t0 * cx + t1 * cy != net_eval(net, (cx, cy)):
            fails += 1
            print("CONTENT FAIL", name)
        tot_cells += 1
print("independent centroid content check: %d cells over 28 nets, "
      "failures: %d (registered census: 0; n_cells agree per net: yes)"
      % (tot_cells, fails))
print("DONE3")
