"""F6: exact parallel-distance census for FG-P2 (exp-041).

The frozen prereg's stress-rung predictions rest on the sampler's
claim: min perpendicular distance between PARALLEL on-box wall pairs
= 1/6 (nets 1 and 4), next smallest 3/5 (net 22), and "any other net
whose true parallel distance the exact pass reveals below the
sampler's estimate" joins the predicted precision-loss set at
ε = 1/8 and 1/4.  This probe re-derives the census EXACTLY on all
28 nets (light work, seconds/net, nice 19), using exp-041's
ground_truth machinery: for each net, over all parallel on-box
FUNCTIONAL wall pairs (same canonical primitive direction), the
perpendicular distance² = (t_u − t_v)²/(n0²+n1²) — exact Fraction;
report the minimum per net (and the pair), flagging every net whose
exact d_min < the sampler's 1/6 (i.e. joins nets 1/4 in the
predicted ε=1/8 stress set) and comparing against the sampler's
three named numbers.

Probe-grade, first-hand; NOT a registered finding (the full run
re-derives this per its own procedure).
"""
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(
    ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton"))
import run_fg2 as rg   # noqa: E402

SIXTH2 = F(1, 36)          # (1/6)^2 — the sampler's claimed d_min^2


def main():
    print("net | d_min^2 (exact) | d_min (float) | pair(lines) | "
          "below 1/6?")
    global_min2 = None
    for pos, netk in enumerate(rg.NETS, start=1):
        net, _ = rg.fc1.random_net(netk)
        ground, num = rg.ground_truth(net)
        walls = num["numeric"]
        best = None
        best_pair = None
        for i in range(len(walls)):
            for j in range(i + 1, len(walls)):
                u, v = walls[i], walls[j]
                if not (u["functional"] and v["functional"]):
                    continue
                if u["pdir"] != v["pdir"]:
                    continue
                n = u["pdir"]
                d2 = (u["t"] - v["t"]) * (u["t"] - v["t"]) / \
                    (n[0] * n[0] + n[1] * n[1])
                if best is None or d2 < best:
                    best = d2
                    best_pair = (u["line"], v["line"])
        if best is None:
            print(f"{netk}: no parallel on-box functional pair")
            continue
        if global_min2 is None or best < global_min2:
            global_min2 = best
        flag = "BELOW 1/6 -> joins stress set" if best < SIXTH2 else \
            ("= 1/6 (sampler claim)" if best == SIXTH2 else "")
        print(f"{netk}: d2={best} d={float(best) ** 0.5:.4f} "
              f"pair={[str(x) for x in best_pair[0]]} / "
              f"{[str(x) for x in best_pair[1]]} {flag}")
    print(f"global min d2 = {global_min2} "
          f"(d = {float(global_min2) ** 0.5:.4f})")


if __name__ == "__main__":
    main()
