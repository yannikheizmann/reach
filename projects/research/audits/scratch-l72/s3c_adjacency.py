"""S3c: the glue adjacency refinement at two contrasting walls.

k=2 @ -11/4 (big-only flip) vs k=1 @ 11/12 (both-globs flip).
Enumerate small-box realized cells per class with correct pools,
compute terms at o*, find equal-term pairs, and check the exp-014
glue adjacency condition dim2d(cons_a + cons_b) in {1,2}.
Prediction: k=1's pair is adjacent (glues -> small flips); k=2's
equal-term pairs are non-adjacent (no glue -> small calm).
"""
import importlib.util
from fractions import Fraction as F
from itertools import combinations, product

E028 = "/Users/yannikheizmann/github/research/experiments/exp-028-hinge-expansions"
E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
fc1 = _load("fc1", E028 + "/run_fc1.py")
T = fb.T
e2b = T.e2b
e4 = T.e4
BOX = [((1, 0), F(2)), ((-1, 0), F(2)), ((0, 1), F(2)), ((0, -1), F(2))]
PARENTS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def cells_with_terms(net, cls, o):
    u = F(net.layers[2][0][0][1])
    if cls == "P":
        rows = [0] + ([1] if u > 0 else [])
        wts = {0: o}
        if len(rows) > 1:
            wts[1] = u
    elif cls == "Q":
        rows = [0] + ([1] if u < 0 else [])
        wts = {0: -o}
        if len(rows) > 1:
            wts[1] = -u
    else:
        rows = [0, 1]
        wts = {0: o, 1: u}
    sigma1 = T.net_sigma1(net)
    forms = T.masked_forms_direct(net)
    out = []
    for s in PARENTS:
        cons1 = e2b.unit_cons_from_state(sigma1, s) + BOX
        if e4.dim2d(cons1) != 2:
            continue
        cs, _ = T.subset_cells(forms[s], rows, wts, cons1)
        for c in cs:
            out.append((s, c["combo"], c["term"], c["cons"]))
    return out


def report(k, v, classes):
    net, _ = fc1.random_net(k)
    print(f"--- k={k} @ o={v} (u={net.layers[2][0][0][1]}) ---")
    for cls in classes:
        cells = cells_with_terms(net, cls, v)
        for (sa, ca, ta, consa), (sb, cb, tb, consb) in \
                combinations(cells, 2):
            if ta != tb:
                continue
            if sa == sb and ca == cb:
                continue
            dd = e4.dim2d(consa + consb)
            print(f"  {cls}: equal terms {ta} @ ({sa},{ca}) vs "
                  f"({sb},{cb}); dim2d(combined)={dd} -> "
                  f"{'GLUE' if dd in (1, 2) else 'NO GLUE (non-adjacent)'}")


report(1, F(11, 12), ("P", "Q", "f"))
report(2, F(-11, 4), ("P", "Q", "f"))
