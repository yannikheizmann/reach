"""λ71 S2 — independent re-execution of the registered 30-net scan
(w11 grid [-6,6] step 1/16), K1/K2 as registered, compared against
results-e035.json.  Remit item (ii).

K1 (as registered): between confirmed walls inside a jump interval the
canonical key must be constant; endpoint segments too.
K2 (as registered): every mech part must be attached by the REGISTERED
map (pre-adjudication) of some confirmed wall in the interval.
"""
import json
import time
from fractions import Fraction as F
import sys
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/scratch-l71")
from common import fc1, r35, fb, canon_at_w, raw_at_w, EPS

HERE = "/Users/yannikheizmann/github/research/experiments/exp-035-w11-wall-carrier"


def is_wall(net, v):
    km = canon_at_w(net, v)
    kn = canon_at_w(net, v - EPS)
    kp = canon_at_w(net, v + EPS)
    side = kn != kp
    only = (km != kn) and (km != kp)
    return (side, only, side or only)


def main():
    res = json.load(open(HERE + "/results-e035.json"))
    t0 = time.time()
    n_jumps = 0
    k1_fails, k2_fails = [], []
    mismatches = []
    walls_side = walls_only = 0
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        evmap = r35.predicted_events(net)
        in_range = {v: tags for v, tags in evmap.items() if abs(v) <= 6}
        keys = [canon_at_w(net, F(i, 16)) for i in range(-96, 97)]
        intervals = [(i, keys[i], keys[i + 1])
                      for i in range(len(keys) - 1) if keys[i] != keys[i + 1]]
        stored = res["nets"][str(netk)]["jumps"]
        if len(intervals) != len(stored):
            mismatches.append((netk, "jump count",
                               len(intervals), len(stored)))
        for (idx, ka, kb), jr in zip(intervals, stored):
            a, b = F(idx - 96, 16), F(idx - 95, 16)
            n_jumps += 1
            if [str(a), str(b)] != jr["interval"]:
                mismatches.append((netk, "interval", str(a), jr["interval"]))
            cands = sorted(v for v in in_range if a <= v <= b)
            walls = []
            for v in cands:
                side, only, conf = is_wall(net, v)
                if conf:
                    walls.append((v, side, only))
                    walls_side += side
                    walls_only += only
            swalls = sorted([str(v[0]), "side" if v[1] else "",
                             "wall-only" if v[2] else ""] for v in walls)
            if swalls != sorted(jr["walls"]):
                mismatches.append((netk, str(a), "walls", swalls,
                                   jr["walls"]))
            # K1
            resolved = True
            if walls:
                wv = [w[0] for w in walls]
                if a != wv[0]:
                    resolved = (canon_at_w(net, a) ==
                                canon_at_w(net, wv[0] - EPS))
                for i in range(len(wv) - 1):
                    resolved = resolved and (
                        canon_at_w(net, wv[i] + EPS) ==
                        canon_at_w(net, wv[i + 1] - EPS))
                if b != wv[-1]:
                    resolved = resolved and (
                        canon_at_w(net, wv[-1] + EPS) == canon_at_w(net, b))
            if not resolved:
                k1_fails.append((netk, str(a), str(b)))
            if resolved != jr["resolved"]:
                mismatches.append((netk, str(a), "resolved", resolved,
                                  jr["resolved"]))
            # K2 (registered map)
            mech, _ = fb.diff_parts(raw_at_w(net, a), raw_at_w(net, b))
            if mech != jr["mech"]:
                mismatches.append((netk, str(a), "mech", mech, jr["mech"]))
            att = set()
            for (v, side, only) in walls:
                att |= r35.attachments(in_range[v], net)
            unatt = [m for m in mech if r35.normalize_mech(m) not in att]
            if unatt:
                k2_fails.append((netk, str(a), str(b), mech, sorted(att)))
            if unatt != jr["unattached"]:
                mismatches.append((netk, str(a), "unattached", unatt,
                                   jr["unattached"]))
        print(f"k={netk} done ({time.time()-t0:.0f}s)", flush=True)
    print(f"\nTOTAL jumps: {n_jumps}  (stored verdict jumps: "
          f"{res['verdict']['jumps']})")
    print(f"K1 fails: {len(k1_fails)} {k1_fails}")
    print(f"K2 fails: {len(k2_fails)}")
    for f_ in k2_fails:
        print("   ", f_[0], f_[1], f_[2], "unatt:", f_[3])
    print(f"walls: side={walls_side} only={walls_only} (stored: "
          f"{res['verdict']['walls_side']}/{res['verdict']['walls_only']})")
    print(f"MISMATCHES vs results-e035.json: {len(mismatches)}")
    for m in mismatches[:20]:
        print("   ", m)


if __name__ == "__main__":
    main()
