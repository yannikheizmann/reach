# λ90 duty 3 — MY OWN corrected miss-model census, written WITHOUT
# reading or importing audits/scratch-l90/orchestrator-miss-census.py
# (that file is only read afterwards, for a numeric diff).
# Model under test (the landing's claim):
#   direction (p,q) uniform on the accepted lattice (p=m/64, q=n/64,
#   m^2+n^2 <= 16, (m,n) != (0,0) at eps=1/16);
#   e_bar_wall = E|(p,q).n_hat| over the 48 points (orientation
#   dependent);
#   lambda_wall = N * ell_func * e_bar / A, A=64, N=6400;
#   miss event = Poisson(lambda) <= 1  (from cluster_and_match's
#   `len(cl) < 2 -> skip`), i.e. p_miss = e^-lambda (1+lambda).
import json
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from l90_common import NETS  # noqa

# ---- the 48-point direction lattice at eps=1/16 ------------------------
LAT16 = [(m, n) for m in range(-4, 5) for n in range(-4, 5)
         if m * m + n * n <= 16 and (m, n) != (0, 0)]
assert len(LAT16) == 48, len(LAT16)

# self-similarity check of the coarser rungs (lambda ∝ eps needs it)
LAT8 = [(m, n) for m in range(-8, 9) for n in range(-8, 9)
        if m * m + n * n <= 64 and (m, n) != (0, 0)]
LAT4 = [(m, n) for m in range(-16, 17) for n in range(-16, 17)
        if m * m + n * n <= 256 and (m, n) != (0, 0)]
print("lattice counts: eps=1/16:", len(LAT16), " 1/8:", len(LAT8),
      " 1/4:", len(LAT4))
print("1/8 lattice == 2x dilation of 1/16:",
      sorted(LAT8) == sorted((2 * m, 2 * n) for (m, n) in LAT16))
print("1/4 lattice == 4x dilation of 1/16:",
      sorted(LAT4) == sorted((4 * m, 4 * n) for (m, n) in LAT16))


def ebar(n0, n1, lat=LAT16):
    """E|(p,q).n_hat| for (p,q) uniform on lat, unit normal
    (n0,n1)/|(n0,n1)|.  Exact Fractions summed, float at the end."""
    s = sum(abs(m * n0 + n * n1) for (m, n) in lat)  # exact int
    return s / (len(lat) * 64 * math.sqrt(n0 * n0 + n1 * n1))


def prim_int(a, b):
    from math import gcd
    den = a.denominator * b.denominator // gcd(a.denominator,
                                                b.denominator)
    n0, n1 = int(a * den), int(b * den)
    g = gcd(abs(n0), abs(n1))
    n0 //= g
    n1 //= g
    if n0 < 0 or (n0 == 0 and n1 < 0):
        n0, n1 = -n0, -n1
    return n0, n1


# ---- my ground-truth census (from l90_gt.py output) ---------------------
cen = json.load(open(os.path.join(HERE, "l90-gt-census.json")))["census"]

A = 64
N = 6400
EPS = F(1, 16)

rows = []
for netk in NETS:
    c = cen[str(netk)]
    for d, w in enumerate(c["walls"]):
        if not (w["on_box"] and w["functional"]):
            continue
        full = math.sqrt(float(F(w["len2"])))
        fl = 0.0
        for s in w["subsegments"]:
            if s["nz"]:
                fl += math.sqrt(float(F(s["len2"])))
        a, b, cline = F(w["line"][0]), F(w["line"][1]), F(w["line"][2])
        n0, n1 = prim_int(a, b)
        eb = ebar(n0, n1)
        lam = N * fl * eb / A
        p = math.exp(-lam) * (1 + lam)
        # F8's registered (erroneous) model, for the erratum check:
        p8 = math.exp(-N * float(EPS) * fl / A)     # P(0), c=1
        rows.append({"net": netk, "wall": d, "line": w["line"],
                     "full": full, "func": fl, "nrm": (n0, n1),
                     "ebar_over_eps": eb / float(EPS), "lambda": lam,
                     "p_miss": p, "p8_miss": p8})

bar = [r for r in rows if r["full"] >= 0.5]
short = [r for r in rows if r["full"] < 0.5]
print(f"\nfunctional on-box walls: {len(rows)}; with full>=1/2: "
      f"{len(bar)}; short (<1/2): {len(short)}")

S = sum(r["p_miss"] for r in bar)
S_all = sum(r["p_miss"] for r in rows)
S8 = sum(r["p8_miss"] for r in bar)
print(f"expected misses, corrected model, bar set: {S:.4f}")
print(f"expected misses, corrected model, ALL functional: {S_all:.4f}")
print(f"expected misses, F8 model (P(0), c=1), bar set: {S8:.5f}")

ranked = sorted(bar, key=lambda r: -r["p_miss"])
print("\ntop-10 miss risk (corrected model):")
for r in ranked[:10]:
    print(f"  net {r['net']} wall {r['wall']}: {r['line']} "
          f"full={r['full']:.3f} func={r['func']:.3f} "
          f"eb/eps={r['ebar_over_eps']:.4f} lam={r['lambda']:.4f} "
          f"p={r['p_miss']:.4f}")
for (n, w) in ((2, 4), (24, 3), (27, 2)):
    r = [x for x in ranked if x["net"] == n and x["wall"] == w][0]
    rk = ranked.index(r) + 1
    print(f"missed wall net {n} wall {w}: rank {rk}/{len(ranked)}, "
          f"p={r['p_miss']:.4f} lambda={r['lambda']:.4f} "
          f"eb/eps={r['ebar_over_eps']:.4f}")

# e_bar range claim 0.41–0.53 eps
vals = sorted(set(round(r["ebar_over_eps"], 6) for r in rows))
print(f"\ne_bar/eps range over cohort orientations: "
      f"{vals[0]:.4f} .. {vals[-1]:.4f}")

# Poisson consistency vs exact Bernoulli
lam_tot = S
pois = 1 - math.exp(-lam_tot) * (1 + lam_tot + lam_tot ** 2 / 2)
print(f"\nP(>=3 | Poisson({lam_tot:.4f})) = {pois:.4f}")
# exact Bernoulli complement (independence):
ps = [r["p_miss"] for r in bar]
e0 = 1.0
for p in ps:
    e0 *= (1 - p)
e1 = e0 * sum(p / (1 - p) for p in ps)
acc = 0.0
for i in range(len(ps)):
    for j in range(i + 1, len(ps)):
        acc += (ps[i] * ps[j]) / ((1 - ps[i]) * (1 - ps[j]))
e2 = e0 * acc
pge3 = 1 - e0 - e1 - e2
print(f"exact Bernoulli: P(0)={e0:.4f} P(1)={e1:.4f} P(2)={e2:.4f} "
      f"P(>=3)={pge3:.4f}")

# the 1% sizing threshold: (1+L)e^-L = 0.01
Lo, Hi = 1.0, 20.0
for _ in range(200):
    Mid = (Lo + Hi) / 2
    if (1 + Mid) * math.exp(-Mid) > 0.01:
        Lo = Mid
    else:
        Hi = Mid
Lstar = (Lo + Hi) / 2
print(f"\nlambda solving P(<=1)=1%: {Lstar:.4f}  "
      f"(landing claims 'lambda ~ 6.4 for P(<=1)<1%')")
print(f"P(<=1) at lambda=6.4: {math.exp(-6.4) * 7.4:.4f}")
# sizing: N >= Lstar*A/(ell_func*ebar); range of A/ebar over cohort:
n_per_ell = [Lstar * A / (r["ebar_over_eps"] * float(EPS))
             for r in rows]
print(f"N/ell_func at threshold: min {min(n_per_ell):.0f}, "
      f"max {max(n_per_ell):.0f} (landing: ~15,500)")
# certified ell_func at N=6400:
cert = [Lstar * A / (N * r["ebar_over_eps"] * float(EPS))
        for r in rows]
print(f"ell_func certified by 6400 rung: min {min(cert):.3f} "
      f"max {max(cert):.3f} (landing: ~2.4)")

json.dump({"rows": rows, "S_bar": S, "S_all": S_all, "S8": S8,
           "P_ge3_poisson": pois, "P_ge3_bernoulli": pge3,
           "Lstar": Lstar},
          open(os.path.join(HERE, "l90-miss-census.json"), "w"),
          indent=1)
print("\nl90-miss-census.json written")
