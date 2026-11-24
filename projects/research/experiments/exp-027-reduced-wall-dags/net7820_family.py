"""Falsification family for #7820: is the disconnected sharing caused
by the same-row structure W2[0] = W1[1]?  Perturb each parameter
group; record pieces/terms and which terms (if any) are shared.
Controls: perturb params UNRELATED to the same-row equality."""
import importlib.util, os
from fractions import Fraction as F
HERE = "/Users/yannikheizmann/github/research/experiments/exp-027-reduced-wall-dags"
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    try: spec.loader.exec_module(mod)
    except SystemExit: pass
    return mod
fd27 = _load("fd27", os.path.join(HERE, "run_fd27.py"))
rp = fd27.rp; reps = fd27.reps

W1 = [[F(2), F(2)], [F(-1), F(-2)]]; b1 = [F(1), F(-1)]
W2 = [[F(-1), F(-2)], [F(1), F(-1)]]; b2 = [F(1), F(2)]
outw = [F(-2), F(1)]

def probe(W1, b1, W2, b2, outw, tag):
    net = rp.Net([2,2,2,1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    try:
        region = reps.build(net)["region"]
    except Exception as e:
        print("%-28s EXCEPTION %s" % (tag, type(e).__name__)); return
    terms = region["terms"]
    from collections import defaultdict
    bt = defaultdict(list)
    for i, t in enumerate(terms): bt[t].append(i)
    sh = {str(t)[:34]: c for t, c in bt.items() if len(c) > 1}
    print("%-28s pieces %2d terms %2d shared %s" % (tag, region["pieces"], len(set(terms)), sh))

probe(W1, b1, W2, b2, outw, "BASE")
# break the same-row equality (two coordinates, two deltas each)
for d in (F(1), F(-1), F(1,2)):
    probe(W1, b1, [[W2[0][0]+d, W2[0][1]], W2[1]], b2, outw, "W2[0][0] + %s" % d)
    probe(W1, b1, [[W2[0][0], W2[0][1]+d], W2[1]], b2, outw, "W2[0][1] + %s" % d)
# controls: perturb unrelated params
for d in (F(1), F(-1)):
    probe(W1, b1, W2, [b2[0]+d, b2[1]], outw, "b2[0] + %s" % d)
    probe(W1, b1, [W2[0], [W2[1][0]+d, W2[1][1]]], b2, outw, "W2[1][0] + %s" % d)
    probe(W1, b1, W2, b2, [outw[0]+d, outw[1]], "outw[0] + %s" % d)
    probe([[W1[0][0], W1[0][1]], [W1[1][0], W1[1][1]+d]], b1, W2, b2, outw, "W1[1][1] + %s" % d)
