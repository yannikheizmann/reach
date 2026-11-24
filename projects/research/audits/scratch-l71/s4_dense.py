"""λ71 S4 — adversarial dense hunt for a MISSING event class.

The registered 1/16 scan can only see walls that separate 1/16-grid
keys; K1 covers jump intervals, but a wall pair hidden inside a CALM
grid interval is invisible to the registered run.  Hunt: dense 1/64
scan of the full registered range w in [-6,6] for all 30 nets; every
detected canonical change is bisected to its exact rational wall
(EPS-free exact bisection on Fraction grid, tolerance 2^-30) and
checked for membership in the registered predicted-event set.  A wall
at an unpredicted w* is a missing-class counterexample.

Cost note: ~23k canonical-key evals; run in background.
"""
import time
from fractions import Fraction as F
import sys
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/scratch-l71")
from common import fc1, r35, canon_at_w

TOL = F(1, 2 ** 30)


def main():
    t0 = time.time()
    n_changes = 0
    unexplained = []
    per_net = {}
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        ev = {v for v in r35.predicted_events(net) if abs(v) <= 6}
        keys = {}
        def key(w):
            if w not in keys:
                keys[w] = canon_at_w(net, w)
            return keys[w]
        pts = [F(i, 64) for i in range(-384, 385)]
        base = key(pts[0])
        walls_found = []
        for i in range(1, len(pts)):
            kw = key(pts[i])
            if kw != base:
                # bisect the change point inside (pts[i-1], pts[i]]
                a, b = pts[i - 1], pts[i]
                ka = base
                while b - a > TOL:
                    mid = (a + b) / 2
                    if key(mid) == ka:
                        a = mid
                    else:
                        b = mid
                n_changes += 1
                # exact candidates in [a, b] (closed: a wall-only point
                # approached from the right sits exactly at a)
                cands = sorted(v for v in ev if a <= v <= b)
                walls_found.append((str(b), [str(v) for v in cands]))
                if not cands:
                    unexplained.append((netk, str(a), str(b)))
                base = kw
        per_net[netk] = walls_found
        print(f"k={netk}: {len(walls_found)} dense walls "
              f"({time.time()-t0:.0f}s)", flush=True)
    print(f"\nTOTAL canonical change points at 1/64 resolution: {n_changes}")
    print(f"WALLS AT UNPREDICTED w (missing class): {unexplained}")
    # consistency vs the registered 1/16 run: same wall values?
    import json
    res = json.load(open(
        "/Users/yannikheizmann/github/research/experiments/"
        "exp-035-w11-wall-carrier/results-e035.json"))
    reg_walls = {}
    for netk in range(1, 31):
        s = set()
        for jr in res["nets"][str(netk)]["jumps"]:
            for wrec in jr["walls"]:
                s.add(wrec[0])
        reg_walls[netk] = s
    # consistency vs the registered 1/16 run: every dense change point
    # must sit inside (a,b] of exactly one REGISTERED wall value, and
    # every registered wall value must be covered (wall-only values
    # covered TWICE: canon changes at 0 coming from both sides).
    reg_walls = {}
    for netk in range(1, 31):
        s = {}
        for jr in res["nets"][str(netk)]["jumps"]:
            for wrec in jr["walls"]:
                s[F(wrec[0])] = 1 + s.get(F(wrec[0]), 0)
        reg_walls[netk] = s
    dense_ok = True
    for netk in range(1, 31):
        cover = {v: 0 for v in reg_walls[netk]}
        for (bstr, cands) in per_net[netk]:
            b = F(bstr)
            # dense wall exact position is in (a, b]; recover a from cands
            # check: exactly one registered wall in (b - 2^-28, b]
            near = [v for v in reg_walls[netk]
                    if F(b) - F(1, 2 ** 28) < v <= b]
            if len(near) != 1:
                dense_ok = False
                print(f"k={netk}: dense wall {bstr}: {len(near)} "
                      f"registered walls near: {near}")
            else:
                cover[near[0]] += 1
        bad = {str(v): (c, reg_walls[netk][v])
               for v, c in cover.items()
               if c != reg_walls[netk][v]}
        if bad:
            dense_ok = False
            print(f"k={netk}: coverage mismatch (value: "
                  f"(dense_hits, registered_records)): {bad}")
    print(f"dense 1/64 walls match registered walls exactly (all 30 "
          f"nets, wall-only counted twice): {dense_ok}")


if __name__ == "__main__":
    main()
