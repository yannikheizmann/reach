"""F8: expected-miss census for the FG-P2 top-rung bar (exp-041).

The registered bar is STRICT: recall = 1 for every functional wall
with full on-box ell >= 1/2 on ALL 28 nets at eps = 1/16, N = 6400.
Under the coupon model with FUNCTIONAL extents (C6/F7), each wall
has miss probability p_w = exp(-N*eps*ell_func/64).  This census
computes p_w exactly (float) per wall, the expected number of
missed walls cohort-wide, and P(no miss anywhere) — the sharp
pre-run baseline for adjudication: a single missed wall with p_w
of the computed size is a MODEL-CONSISTENT fluctuation, whereas a
systematic undetected CLASS fires the prereg's REFUTED branch.

Probe-grade, first-hand; deterministic ground truth only.
"""
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(
    ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton"))
import run_fg2 as rg   # noqa: E402


def func_len(w):
    stretch = math.sqrt(1 + float(F(w["alpha"])) ** 2)
    return sum(float(F(s["v"]) - F(s["u"])) * stretch
               for s in w["subsegments"]
               if "jumps" in s and s["any_nonzero"])


tot_exp_miss = 0.0
p_nomiss = 1.0
worst = []
for pos, netk in enumerate(rg.NETS, start=1):
    net, _ = rg.fc1.random_net(netk)
    ground, num = rg.ground_truth(net)
    for w in ground["walls"]:
        if not (w["on_box"] and w["functional"]):
            continue
        full = math.sqrt(float(F(w["len2"])))
        if full < 0.5:
            continue
        fl = func_len(w)
        pw = math.exp(-6400 * (1 / 16) * fl / 64)
        tot_exp_miss += pw
        p_nomiss *= (1 - pw)
        if pw > 0.01:
            worst.append((netk, w["line"], full, fl, pw))

worst.sort(key=lambda r: -r[4])
print("walls with p_miss > 1% (net, line, full, func, p):")
for (netk, line, full, fl, pw) in worst:
    print(f"  net {netk}: {line} full={full:.2f} func={fl:.2f} "
          f"p_miss={pw:.3f}")
print(f"expected missed walls cohort-wide: {tot_exp_miss:.3f}")
print(f"P(no wall missed anywhere, under the coupon model): "
      f"{p_nomiss:.3f}")
print(f"P(at least one miss): {1 - p_nomiss:.3f}")
