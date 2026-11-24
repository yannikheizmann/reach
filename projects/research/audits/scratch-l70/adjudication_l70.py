"""lambda70 remit (iii) + residual adversarial checks.

A. CORRECTED-CRITERION RE-ADJUDICATION, independent: for every jump
   interval of every net (interval list re-derived from my own fresh
   scan-compatible recomputation via results cross-checked in
   rerun-l70.json), verify with FRESHLY computed keys:
     - canon(a) == canon(w1 - eps)  (or a==w1: canon(a) in sides)
     - interior segment equalities (strict)
     - canon(b) == canon(wm + eps)  (or b==wm: canon(b) in sides)
   plus the at-wall key classification of EVERY confirmed wall
   (left / right / wall-only).

B. CANCELING-PAIR HUNT: every grid cell (step 1/16) that contains >= 2
   in-range predicted events but is NOT a jump interval: flip-test each
   event individually.  A confirmed wall there would be a silently
   swallowed wall (a real potential miss of the scan design).

C. NET k=8 failing interval: independent fine scan at step 1/1024 over
   [47/16, 3]; verify exactly the two predicted walls are the only
   key-change points; verify at-wall key at 3 equals the left side.

D. WALL-TYPE taxonomy of all confirmed walls: tag class (E1/E2) and
   at-wall side; check the corrected criterion's structural fact
   (at-wall key == one of the two sides) holds at ALL of them, and
   that no wall-only key occurs (contrast: exp-035 E4 datum).
"""
import importlib.util
import json
import sys
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
HERE = "/Users/yannikheizmann/github/research/audits/scratch-l70"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


r34 = _load("r34", "/Users/yannikheizmann/github/research/experiments/exp-034-generic-wall-carrier/run_exp034.py")
fb = r34.fb
fc1 = r34.fc1
EPS = F(1, 2 ** 20)
res = json.load(open("/Users/yannikheizmann/github/research/experiments/exp-034-generic-wall-carrier/results-e034.json"))
rerun = json.load(open(HERE + "/rerun-l70.json"))


def canon(net, b):
    return r34.canon_at(net, b)


def fparse(s):
    if "/" in s:
        n, d = s.split("/")
        return F(int(n), int(d))
    return F(int(s))


def main():
    # ---------- A: corrected-criterion re-adjudication + D ----------
    n_total = n_resolved = 0
    wall_only = []
    side_counts = {"left": 0, "right": 0, "both": 0}
    tag_side = {}
    fails = []
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        rec = res["nets"][str(netk)]
        # cross-check my rerun's per-net wall list vs frozen results
        mywalls = sorted(fparse(w["w"]) for w in rerun["nets"][str(netk)]["walls"])
        frwalls = sorted(fparse(w) for jr in rec["jumps"] for w in jr["walls"])
        assert mywalls == frwalls, (netk, mywalls, frwalls)
        for jr in rec["jumps"]:
            a = fparse(jr["interval"][0])
            b = fparse(jr["interval"][1])
            walls = sorted(fparse(w) for w in jr["walls"])
            n_total += 1
            if not walls:
                fails.append((netk, str(a), str(b), "no confirmed walls"))
                continue
            ka, kb = canon(net, a), canon(net, b)
            kl = canon(net, walls[0] - EPS)
            kr = canon(net, walls[-1] + EPS)
            ok = True
            if a == walls[0]:
                ok = ok and ka in (canon(net, walls[0] - EPS),
                                   canon(net, walls[0] + EPS))
            else:
                ok = ok and ka == canon(net, walls[0] - EPS)
            for i in range(len(walls) - 1):
                ok = ok and (canon(net, walls[i] + EPS) ==
                             canon(net, walls[i + 1] - EPS))
            if b == walls[-1]:
                ok = ok and kb in (canon(net, walls[-1] - EPS),
                                   canon(net, walls[-1] + EPS))
            else:
                ok = ok and kb == canon(net, walls[-1] + EPS)
            if ok:
                n_resolved += 1
            else:
                fails.append((netk, str(a), str(b), "corrected check failed"))
        # D: at-wall classification for every confirmed wall
        for wd in rerun["nets"][str(netk)]["walls"]:
            w = fparse(wd["w"])
            L, R = wd["atwall_left"], wd["atwall_right"]
            if not L and not R:
                wall_only.append((netk, str(w), wd["tags"]))
            elif L and R:
                side_counts["both"] += 1
            else:
                side_counts["left" if L else "right"] += 1
            for t in wd["tags"]:
                tag_side.setdefault(t, {"left": 0, "right": 0, "both": 0, "only": 0})
                tag_side[t]["left" if L else "right" if R else "only"] += 1 if not (L and R) else 0
                if L and R:
                    tag_side[t]["both"] += 1
    print("A. corrected criterion, fresh keys:", n_resolved, "/", n_total,
          "resolved; fails:", fails)
    print("D. at-wall key classification over all confirmed walls:",
          side_counts, "; WALL-ONLY:", wall_only)
    print("   per-tag side stats:", tag_side)

    # ---------- B: canceling-pair hunt ----------
    print("\nB. canceling-pair hunt (non-jump cells with >=2 events):")
    found = 0
    checked = 0
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        evmap = r34.predicted_events(net)
        in_range = sorted(v for v in evmap if abs(v) <= 12)
        # jump intervals from frozen results (verified == my rerun above)
        jumps = set()
        for jr in res["nets"][str(netk)]["jumps"]:
            jumps.add((jr["interval"][0], jr["interval"][1]))
        for i in range(-192, 192):
            a, b = F(i, 16), F(i + 1, 16)
            evs = [v for v in in_range if a < v < b or v == a]
            # events strictly inside the open cell (endpoint events
            # belong to both cells; handle interior only here --
            # endpoint walls are covered by the adjacent intervals)
            evs = [v for v in in_range if a < v < b]
            if len(evs) < 2:
                continue
            if (str(a), str(b)) in jumps:
                continue
            checked += 1
            for v in evs:
                if canon(net, v - EPS) != canon(net, v + EPS):
                    found += 1
                    print(f"   !! k={netk} hidden wall {v} in non-jump cell "
                          f"({a}, {b})")
    print(f"   non-jump cells with >=2 interior events checked: {checked}; "
          f"hidden confirmed walls found: {found}")

    # ---------- C: net 8 fine scan ----------
    print("\nC. net k=8 fine scan (step 1/1024) over [47/16, 3]:")
    net8, _ = fc1.random_net(8)
    prev, prev_b = None, None
    brackets = []
    for i in range(47 * 64, 3 * 1024 + 1):
        bb = F(i, 1024)
        kk = canon(net8, bb)
        if prev is not None and kk != prev:
            brackets.append((str(prev_b), str(bb)))
        prev, prev_b = kk, bb
    print("   jump brackets:", brackets)
    print("   predicted walls in interval: 71/24 =", F(71, 24),
          "=", F(71 * 128, 24 * 128), "->", 71 * 1024 / 24, "/1024;")
    print("   3 =", 3 * 1024, "/1024 (endpoint)")
    for br in brackets:
        lo, hi = fparse(br[0]), fparse(br[1])
        print(f"   bracket ({lo}, {hi}): contains 71/24?",
              lo < F(71, 24) < hi)
    at3 = canon(net8, F(3))
    print("   canon(3) == canon(3-eps):", at3 == canon(net8, F(3) - EPS),
          "; canon(3) == canon(3+eps):", at3 == canon(net8, F(3) + EPS))

    # ---------- M behavior ----------
    print("\nM (certified box) samples per net (b1 = -12, 0, 12):")
    varying = []
    for netk in range(1, 31):
        Ms = rerun["nets"][str(netk)]["M_samples"]
        if len(set(Ms.values())) > 1:
            varying.append((netk, Ms))
    print("   nets with varying M across the range:", varying if varying
          else "NONE (M is constant per net across [-12,12])")


if __name__ == "__main__":
    main()
