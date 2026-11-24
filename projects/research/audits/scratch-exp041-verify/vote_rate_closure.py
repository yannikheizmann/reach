"""C6: quantitative closure of the vote-rate observation from the
exp-041 pipeline validation.

Observed: net 2, eps=1/16, N=1600 -> 7 votes (0.44%).  Naive coupon
estimate with FULL on-box wall lengths predicts ~2%.  Hypothesis:
votes only fire on the FUNCTIONAL (nonzero-jump) extent of each
wall, which is shorter than the full on-box length (14 zero-jump
subsegments on net 2's functional walls, verified exactly in
probe.py F3).

This probe computes, exactly per wall: the functional-extent
length (sum of nonzero-jump subsegment lengths, float from exact
len2 pieces), and the EXACT expected vote count over the frozen
48-point direction set, then compares with the observed 7.

Probe-grade, first-hand, seconds, nice 19.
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


def direction_set(eps):
    """The frozen accepted direction grid for this eps."""
    out = []
    for i in range(-64, 65):
        for j in range(-64, 65):
            p, q = F(i, 64), F(j, 64)
            if (p, q) == (0, 0) or p * p + q * q > eps * eps:
                continue
            out.append((p, q))
    return out


def sub_lengths(w):
    """(total_len, functional_len) of an on-box serialized wall."""
    s = {"axis": w["axis"], "alpha": F(w["alpha"]),
         "beta": F(w["beta"])}
    a1, a2, c = (F(w["line"][0]), F(w["line"][1]), F(w["line"][2]))
    if s["axis"] == 0:
        stretch = math.sqrt(1 + float(s["alpha"]) ** 2)
    else:
        stretch = math.sqrt(1 + float(s["alpha"]) ** 2)
    tot = 0.0
    fun = 0.0
    for sub in w["subsegments"]:
        if "jumps" not in sub:
            continue
        L = float(F(sub["v"]) - F(sub["u"])) * stretch
        tot += L
        if sub["any_nonzero"]:
            fun += L
    return tot, fun


net, _ = rg.fc1.random_net(2)
ground, num = rg.ground_truth(net)
eps = F(1, 16)
dirs = direction_set(eps)
print(f"accepted direction grid: {len(dirs)} points "
      f"(resample-corrected uniform)")
A = 64.0
N = 1600

print("wall | functional? | full_len | func_len | "
      "expected_votes(N=1600)")
tot_exp = 0.0
tot_full = tot_fun = 0.0
for w in ground["walls"]:
    if not w["on_box"]:
        continue
    tot, fun = sub_lengths(w)
    tot_full += tot
    tot_fun += fun
    if not w["functional"]:
        continue
    a1, a2 = F(w["line"][0]), F(w["line"][1])
    nrm = math.sqrt(float(a1 * a1 + a2 * a2))
    # E[ |v_w(x+d) - v_w(x)| nonzero ] = E|a1 p + a2 q| / nrm
    e_proj = sum(abs(float(a1 * p + a2 * q))
                 for (p, q) in dirs) / (len(dirs) * nrm)
    exp_votes = fun * e_proj * N / A
    tot_exp += exp_votes
    print(f"{w['line']} | func | {tot:.3f} | {fun:.3f} | "
          f"{exp_votes:.2f}")
print(f"TOTAL full on-box length: {tot_full:.3f}; "
      f"functional extent: {tot_fun:.3f} "
      f"({100 * tot_fun / tot_full:.1f}%)")
print(f"expected votes (functional-extent model): {tot_exp:.2f}")
print(f"expected votes (full-length model): "
      f"{tot_full * tot_exp / max(tot_fun, 1e-9) if tot_fun else 0:.2f}")
print("observed: 7 (from pipeline_validation.py)")
