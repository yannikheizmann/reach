"""E-FD-027-e hand analysis of find #7820 (first-hand; the same-row
caveat).  Questions:
  Q1  Which comps share which term (the disconnected sharing instance)?
  Q2  Is the sharing CAUSED by the same-row structure W2[0] = W1[1]?
      Mechanism candidate: W2[0].W1 = (0, 2) — the x1-coefficient
      cancels EXACTLY in the both-inner-active region, so u1 there is
      a function of x2 alone (u1 = 2*x2 + 2 affine, in fact).
  Q3  Is the same-row structure the ONLY degeneracy needed (i.e. can
      we perturb W2[0] off the W1[1] row and watch the sharing die,
      while perturbing OTHER entries preserves it)?  Cheap
      falsification: a 1-parameter family through #7820.
"""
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
rp = fd27.rp
reps = fd27.reps

def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x
g = lcg(20261120)
def v(): return F(next(g) % 5 - 2)

# regenerate up to net index 7820
for i in range(7820):
    W1 = [[v(), v()], [v(), v()]]; b1 = [v(), v()]
    W2 = [[v(), v()], [v(), v()]]; b2 = [v(), v()]
    outw = [v(), v()]
net = rp.Net([2, 2, 2, 1], [(W1, b1), (W2, b2), ([outw], [F(0)])])
print("W1", W1, "b1", b1)
print("W2", W2, "b2", b2)
print("outw", outw)
print("W2[0].W1 =", [sum(W2[0][k]*W1[k][j] for k in range(2)) for j in range(2)])

region = reps.build(net)["region"]
terms = region["terms"]
print("pieces", region["pieces"], "terms", len(set(terms)))
# which terms repeat
from collections import defaultdict
by_term = defaultdict(list)
for idx, t in enumerate(terms):
    by_term[t].append(idx)
shared = {t: c for t, c in by_term.items() if len(c) > 1}
print("shared term -> pieces:", {str(t)[:60]: c for t, c in shared.items()})
