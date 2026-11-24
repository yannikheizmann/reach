"""Calibration probe (pre-preregistration, 2026-11-19 window 4, F-B-2 prep).

For every one of the 144 fb1b wall jump points, compute the PER-DIRECTION
component diffs (all six axis perturbations, eps = 1/256, exact
Fractions) and the UNION of jumped components — the quantity that
run_fb1b's main loop did NOT record (its 'mech' field is the diff along
the FIRST jumping direction only).

Output: fb2-calibration.json (scratch only; informs the F-B-2 prereg).
"""
import importlib.util
import json
import sys
import time
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
sys.path.insert(0, E026)

spec = importlib.util.spec_from_file_location("fb1b", E026 + "/run_fb1b.py")
fb = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(fb)
except SystemExit:
    pass
e13 = fb.e13
EPS = fb.EPS

res = json.load(open(E026 + "/fb1b-results.json"))
pts = res["points"]


def parse(k):
    import re
    nums = re.findall(r"Fraction\((-?\d+), (\d+)\)", k)
    return tuple(F(int(a), int(b)) for a, b in nums)


jump_points = [(parse(k), v) for k, v in pts.items() if v["jump"]]
print(f"{len(jump_points)} jump points; computing per-direction diffs")

out = {}
t0 = time.time()
for n, (p, v) in enumerate(jump_points):
    w, d, nu = p
    k0 = fb.key_at(w, d, nu)
    per_dir = {}
    union = []
    for idx, sgn in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
        q = list(p)
        q[idx] += sgn * EPS
        kq = fb.key_at(*q)
        if fb.canonical(kq) != fb.canonical(k0):
            parts, _ = fb.diff_parts(k0, kq)
            label = "wdn"[idx] + ("+" if sgn > 0 else "-")
            per_dir[label] = parts
            union.extend(parts)
    out[str([str(x) for x in p])] = {
        "strata": v["strata"],
        "mech_firstdir": v["mech"],
        "per_dir": per_dir,
        "union": sorted(set(union)),
    }
    if (n + 1) % 36 == 0:
        print(f"  ... {n + 1}/{len(jump_points)} ({time.time() - t0:.0f}s)", flush=True)

json.dump(out, open("fb2-calibration.json", "w"), indent=1)
print(f"done in {time.time() - t0:.0f}s -> fb2-calibration.json")
