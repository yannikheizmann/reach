# λ90 duty 2e: spurious-attribution spot-check by MY OWN
# reimplementation of the registered probe stream (the algorithm is
# fully specified in the frozen prereg: pinned LCG, x on the 2^12
# grid, direction resampling on the denominator-64 lattice,
# straddle->vote).  For each of the 4 spurious exhibits under test I
# regenerate the (net, eps) stream, verify my vote list against the
# stored one (count + per-vote index/projection), then run MY OWN
# attribution test on the spurious lines' votes.
import json
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from l90_common import NETS, fc1, reps, prim_norm  # noqa

ROOT = os.path.dirname(os.path.dirname(HERE))
RUN = os.path.join(ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton")
SEEDBASE = 20261120 * 1000


def lcg(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


def my_probe(netk, net_index, eps_index, eps):
    net, _ = fc1.random_net(netk)
    region = reps.build(net)["region"]
    walls = list(region["walls"])
    table = region["table"]
    terms = region["terms"]
    W = len(walls)

    def grad(x):
        pi = 0
        for (a1, a2, c) in walls:
            v = a1 * x[0] + a2 * x[1] + c
            pi = (pi << 1) | (1 if v >= 0 else 0)
            if v == 0:
                return "onwall"
        if pi not in table:
            return None
        return terms[table[pi]][0]

    g = lcg(SEEDBASE + net_index + 7919 * eps_index)
    k2 = eps * eps
    accepted = 0
    votes = {}
    discards = ofails = 0
    while accepted < 6400:
        x0 = F(next(g) % (8 * 4096), 4096) - 4
        x1 = F(next(g) % (8 * 4096), 4096) - 4
        while True:
            p = F(next(g) % 129, 64) - 1
            q = F(next(g) % 129, 64) - 1
            if (p, q) == (0, 0) or p * p + q * q > k2:
                continue
            break
        ga = grad((x0, x1))
        if ga == "onwall":
            discards += 1
            continue
        gb = grad((x0 + p, x1 + q))
        if gb == "onwall":
            discards += 1
            continue
        if ga is None or gb is None:
            ofails += 1
            continue
        accepted += 1
        if ga != gb:
            j = (gb[0] - ga[0], gb[1] - ga[1])
            n = prim_norm(j[0], j[1])
            mid = (x0 + p / 2, x1 + q / 2)
            d = n[0] * mid[0] + n[1] * mid[1]
            votes[accepted] = (n, d, mid, j, (p, q))
    return {"n_votes": len(votes), "votes": votes,
            "discards": discards, "oracle_fails": ofails,
            "walls": walls, "terms": terms}


def my_attribution(netk, n, dproj, j, eps, walls, all_onbox):
    """My own attribution test for one spurious vote."""
    s2 = (n[0] ** 2 + n[1] ** 2) * eps * eps
    cands = [w for w in all_onbox
             if w["pdir"] == n and (w["t"] - dproj) ** 2 <= s2]
    if not cands:
        return "no-candidate-wall"
    for w in cands:
        for jw in w["jumps"]:
            if j == jw or j == (-jw[0], -jw[1]):
                return f"single:{w['idx']}"
    for i, u in enumerate(cands):
        for v in cands[i + 1:]:
            for ju in u["jumps"]:
                for jv in v["jumps"]:
                    s_ = (ju[0] + jv[0], ju[1] + jv[1])
                    if j == s_ or j == (-s_[0], -s_[1]):
                        return f"double:{u['idx']}+{v['idx']}"
    return "unexplained"


CASES = [(3, "1/8", 1, 2), (19, "1/8", 1, 20), (27, "1/8", 1, 8),
         (2, "1/4", 0, 1)]   # (net, eps, eps_index, net_index)

for (netk, ek, ei, ni) in CASES:
    eps = F(ek)
    stored = json.load(open(os.path.join(
        RUN, f"results-net{netk}.json")))["probes"][ek]
    mine = my_probe(netk, ni, ei, eps)
    ok = (mine["n_votes"] == stored["n_votes"]
          and mine["discards"] == stored["discards"]
          and mine["oracle_fails"] == stored["oracle_fails"])
    print(f"net {netk} {ek}: my votes {mine['n_votes']} vs stored "
          f"{stored['n_votes']}; discards {mine['discards']}/"
          f"{stored['discards']}; ofails {mine['oracle_fails']}/"
          f"{stored['oracle_fails']} -> "
          f"{'MATCH' if ok else 'MISMATCH'}")
    # my own on-box wall data (jumps per wall, pdir, offset):
    cen = json.load(open(os.path.join(
        HERE, "l90-gt-census.json")))["census"][str(netk)]
    all_onbox = []
    for d, w in enumerate(cen["walls"]):
        if not w["on_box"]:
            continue
        a, b, c = (F(x) for x in w["line"])
        pd = prim_norm(a, b)
        t = pd[0] * (-c / a) if a != 0 else pd[1] * (-c / b)
        jumps = sorted({(F(j[0]), F(j[1]))
                        for s in w["subsegments"] for j in
                        [[F(x) for x in jj] for jj in s["jumps"]]})
        all_onbox.append({"idx": d, "pdir": pd, "t": t,
                          "jumps": jumps})
    # off-box lines with same pdir:
    offbox = [(d, prim_norm(F(w["line"][0]), F(w["line"][1])))
              for d, w in enumerate(cen["walls"]) if not w["on_box"]]
    for sp in stored["spurious"]:
        n = tuple(sp["dir"])
        print(f"  spurious dir {sp['dir']}: "
              f"stored label={sp['attribution']['label']} "
              f"single={sp['attribution']['single_votes']} "
              f"dc={sp['attribution']['double_crossing_votes']} "
              f"unexp={sp['attribution']['unexplained_votes']}")
        mylabels = []
        dmin = F(sp["dmin"])
        dmax = F(sp["dmax"])
        for (vidx, dst) in sp["votes"]:
            (mn, md, mid, j, pq) = mine["votes"][vidx]
            assert (mn, F(dst)) == (n, md), (vidx, mn, md, dst)
            lab = my_attribution(netk, n, F(dst), j, eps,
                                 walls=None, all_onbox=all_onbox)
            mylabels.append((vidx, lab, j))
        print("    MY per-vote attribution:", mylabels)
        # off-box window check (3s of the window):
        s = eps * math.sqrt(n[0] ** 2 + n[1] ** 2)
        hits = []
        for (d, pd) in offbox:
            if pd != n:
                continue
            a, b, c = (F(x) for x in cen["walls"][d]["line"])
            t = pd[0] * (-c / a) if a != 0 else pd[1] * (-c / b)
            near = (abs(float(t - dmax)) <= 3 * s
                    or abs(float(t - dmin)) <= 3 * s
                    or (dmin <= t <= dmax))
            if near:
                hits.append((d, cen["walls"][d]["line"], str(t)))
        print("    my off-box-in-window lines:", hits,
              "(stored flag:",
              sp["attribution"]["off_box_line_in_window"], ")")
