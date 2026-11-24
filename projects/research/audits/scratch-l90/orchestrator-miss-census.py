"""Landing adjudication census: exact per-wall functional extents +
corrected coupon miss model (E|perp| over the 77-point direction
lattice at eps=1/16; miss = P(Poisson(lambda) <= 1) due to the
>=2-vote cluster minimum)."""
import math, sys
from fractions import Fraction as F
sys.path.insert(0, ".")
import run_fg2 as rg

EPS = F(1, 16); N = 6400; A = 64.0
MISSED = {(2, 4), (24, 3), (27, 2)}

# exact direction lattice at eps=1/16: (m,n) in {-4..4}^2, m^2+n^2<=16
dirs = [(F(m, 64), F(n, 64)) for m in range(-4, 5) for n in range(-4, 5)
        if (m, n) != (0, 0) and m*m + n*n <= 16]
assert len(dirs) == 48, len(dirs)

def eperp(n1, n2):
    s = sum(abs(p*n1 + q*n2) for (p, q) in dirs)
    return float(s) / len(dirs) / math.sqrt(n1*n1 + n2*n2)

NETS = rg.NETS
rows = []
mu = 0.0
for netk in NETS:
    net, _ = rg.fc1.random_net(netk)
    ground, num = rg.ground_truth(net)
    for i, w in enumerate(ground["walls"]):
        if not (w.get("on_box") and w.get("functional")):
            continue
        stretch = math.sqrt(float(F(w["len2"]))) / float(F(w["thi"]) - F(w["tlo"]))
        fun = sum(float(F(s["v"]) - F(s["u"])) * stretch
                  for s in w["subsegments"] if s.get("any_nonzero"))
        a1, a2 = [F(x) for x in w["line"][:2]]
        lam = N * fun * eperp(a1, a2) / A
        pmiss = math.exp(-lam) * (1 + lam)
        mu += pmiss
        rows.append((netk, i, fun, lam, pmiss,
                     (netk, i) in MISSED))

rows.sort(key=lambda r: -r[4])
print(f"{'net':>4} {'wall':>4} {'l_func':>8} {'lambda':>7} {'p_miss':>8}  missed")
for (netk, i, fun, lam, pm, m) in rows[:15]:
    print(f"{netk:>4} {i:>4} {fun:8.3f} {lam:7.3f} {100*pm:7.2f}%  {'*** YES' if m else ''}")
print(f"\ncohort walls: {len(rows)}")
print(f"expected misses (sum p_miss): {mu:.3f}")
for k in (1, 2, 3):
    # Poisson upper tail
    from math import exp, factorial
    pk = sum(exp(-mu) * mu**j / factorial(j) for j in range(k))
    print(f"P(fewer than {k} misses | Poisson({mu:.2f})) = {pk:.3f}  -> P(>={k}) = {1-pk:.3f}")
obs = sum(1 for r in rows if r[5])
print(f"observed misses: {obs}")
