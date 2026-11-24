"""E-FD-027-e follow-up: classify the SHARED TERMS of all 86 finds —
is the sharing the CONSTANT-ZERO function (both outer units dead on
disconnected regions; 'Mechanism B') vs a nonzero affine term
(Mechanism A style)?  This is the sharper version of addendum item
(x): the dead-0 fraction of the finds.
"""
import importlib.util, os, json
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

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x
g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)

n = finds = 0
zero_shared = nonzero_shared = both = 0
rows = []
while n < 10000:
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    n += 1
    net = rp.Net([2,2,2,1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
    try:
        region = reps.build(net)["region"]
    except Exception:
        continue
    terms = region["terms"]
    if len(set(terms)) < region["pieces"]:
        finds += 1
        from collections import defaultdict
        bt = defaultdict(list)
        for i, t in enumerate(terms): bt[t].append(i)
        zs = nz = 0
        for t, c in bt.items():
            if len(c) > 1:
                a = (t[0][0] == 0 and t[0][1] == 0 and t[1] == 0)
                if a: zs += 1
                else: nz += 1
        zero_shared += (zs > 0); nonzero_shared += (nz > 0); both += (zs > 0 and nz > 0)
        rows.append({"idx": n, "zero_shared": zs, "nonzero_shared": nz})
json.dump(rows, open("dead0_rows.json", "w"))
print("finds %d | with zero-term sharing %d | with NONZERO-term sharing %d | both %d"
      % (finds, zero_shared, nonzero_shared, both))
