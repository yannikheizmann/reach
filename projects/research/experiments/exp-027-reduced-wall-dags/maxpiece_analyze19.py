"""E-FD-027-d closure of the deferred classification (CRITIC UNIT
94 addendum item x): for each of the 86 maximal-piece-sharing
finds (deterministically regenerated), classify the degeneracy
structure of the parameters:
  - zero entries anywhere (W1/W2/outw/b1/b2)
  - W1 rows PROPORTIONAL (duplicate inner units — the
    duplicate-mask stratum, no zeros needed)
  - W2 rows reading one inner unit up to zero pattern
  - W2 rows proportional
  - b1 proportional to W1 row direction (inner hinge through
    origin — a non-zero stratum)
A find with NONE of these is a genuine codim-3 coincidence
candidate; printed in full for hand analysis.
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
rp = fd27.rp
reps = fd27.reps

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x
g = lcg(20261120)
def small_net():
    def v(): return F(next(g) % 5 - 2)
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
    return rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])

def prop(r1, r2):
    return r1[0]*r2[1] - r1[1]*r2[0] == 0

n = finds = 0
results = []
while n < 10000:
    net = small_net(); n += 1
    try:
        region = reps.build(net)["region"]
    except Exception:
        continue
    if len(set(region["terms"])) < region["pieces"]:
        finds += 1
        (W1, b1), (W2, b2), (_, _) = net.layers[0], net.layers[1], net.layers[2]
        outw = net.layers[2][0][0]
        z = any(x == 0 for r in W1 for x in r) or any(x == 0 for r in W2 for x in r) or any(x == 0 for x in outw) or any(x == 0 for x in b1) or any(x == 0 for x in b2)
        w1prop = prop(W1[0], W1[1])
        w2prop = prop(W2[0], W2[1])
        b1prop = (b1[0]*W1[0][1] - b1[1]*W1[0][0] == 0) or (b1[0]*W1[1][1] - b1[1]*W1[1][0] == 0)
        results.append({"idx": n, "zero": z, "w1prop": w1prop, "w2prop": w2prop, "b1origin": b1prop,
                        "W1": [[str(x) for x in r] for r in W1], "b1": [str(x) for x in b1],
                        "W2": [[str(x) for x in r] for r in W2], "b2": [str(x) for x in b2],
                        "outw": [str(x) for x in outw],
                        "pieces": region["pieces"], "terms": len(set(region["terms"]))})

json.dump(results, open("finds86.json", "w"), indent=0)
nz = [r for r in results if not r["zero"]]
print("finds: %d | no-zero: %d" % (finds, len(nz)))
for r in nz:
    clean = not (r["w1prop"] or r["w2prop"] or r["b1origin"])
    print("#%d pieces %d terms %d | w1prop %s w2prop %s b1origin %s -> %s"
          % (r["idx"], r["pieces"], r["terms"], r["w1prop"], r["w2prop"], r["b1origin"],
             "GENUINE COINCIDENCE CANDIDATE" if clean else "degenerate stratum"))
    if clean:
        print("   W1=%s b1=%s W2=%s b2=%s outw=%s" % (r["W1"], r["b1"], r["W2"], r["b2"], r["outw"]))
