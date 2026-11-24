"""exp-031 — F-B-2: the Union Law of wall-jump components, OUT-OF-SAMPLE (fresh w).

Registered against knowledge/frontiers/FB/PREREGISTRATION-FB-P2.md
(commit 50e5a4f, BEFORE this run).  Executor: first-hand; imports the
FROZEN exp-026 machinery (run_fb1b.py) unmodified.  Exact Fractions,
no randomness, CPU-only.
"""
import importlib.util
import json
import re
import sys
import time
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
HERE = "/Users/yannikheizmann/github/research/experiments/exp-031-type-side-correspondence-outofsample"
sys.path.insert(0, E026)

spec = importlib.util.spec_from_file_location("fb1b", E026 + "/run_fb1b.py")
fb = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(fb)
except SystemExit:
    pass
EPS = fb.EPS

# ---- calibrations (each ASSERTS its expected value; error class 9) ----
assert EPS == F(1, 256), f"EPS drifted: {EPS}"
cal = json.load(open(HERE + "/fb2-calibration.json"))
kchk = "['1', '4', '1']"
k0chk = fb.key_at(F(1), F(4), F(1))
per = {}
for idx, sgn in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
    q = [F(1), F(4), F(1)]
    q[idx] += sgn * EPS
    kq = fb.key_at(*q)
    if fb.canonical(kq) != fb.canonical(k0chk):
        parts, _ = fb.diff_parts(k0chk, kq)
        per["wdn"[idx] + ("+" if sgn > 0 else "-")] = parts
rec = cal[kchk]
# exact assertion: the recomputed union for (1,4,1) equals the frozen calibration's
recomputed_union = sorted(set(sum(per.values(), [])))
assert recomputed_union == sorted(set(rec["union"])), (
    "calibration mismatch at (1,4,1): "
    f"recomputed {recomputed_union} vs frozen {sorted(set(rec['union']))}")
print("calibrations passed (EPS, in-grid union reproduction at (1,4,1))")

# ---- the registered universe ----
WS = [F(3), F(1, 2), F(-1, 2), F(-3)]
points = []
for w in WS:
    W = abs(w)
    for nu in [F(1, 3), F(3), F(4)]:
        for d in [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W), F(0), 2 * nu + 2 * W + 3]:
            points.append((w, d, nu))
    nu = F(-1, 3)
    for d in [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W), F(0), 2 * W + 3]:
        points.append((w, d, nu))
    nu = F(0)
    for d in [-2 * W, 2 * W, F(0), 3 * W, 4 * W + 1]:
        points.append((w, d, nu))
    nu = F(1)
    for d in [-2 * W, 2 * W, 2 + 2 * W, -(2 + 2 * W), F(0), -3 * W, 4 * W + 2]:
        points.append((w, d, nu))
assert len(points) == 144, f"point count {len(points)} != 144"
assert len(set((str(a), str(b), str(c)) for a, b, c in points)) == 144, "duplicate points"

SMALL = "small_globP_B/Q_B/ref_B/f_B"
BIG = "big_globP_R2/Q_R2/ref_R2/f_R2"
VOCAB = {SMALL, BIG,
         "parent(0, 0).cells", "parent(0, 1).cells",
         "parent(1, 0).cells", "parent(1, 1).cells",
         "parent(0, 1).survP", "parent(0, 1).survQ",
         "parent(1, 1).survP", "parent(1, 1).survQ"}


def predicted(w, d, nu):
    """The Union Law, exactly as preregistered."""
    W = abs(w)
    st = set()
    if d == 2 * W:
        st |= {"parent(0, 0).cells", "parent(0, 1).cells", SMALL}
    if d == -2 * W:
        st |= {"parent(1, 0).cells", "parent(1, 1).cells", SMALL}
    if d == 2 * nu + 2 * W and nu > 0:
        st |= {"parent(1, 1).cells", SMALL}
    if nu == 0:
        st |= {BIG, "parent(0, 1).survP", "parent(0, 1).survQ",
               "parent(1, 1).survP", "parent(1, 1).survQ", SMALL}
        if abs(d) <= 2 * W:
            st |= {"parent(1, 1).cells"}
    if nu == 1:
        st |= {BIG}
        if d > -2 * W:
            st |= {SMALL}
    return st


# ---- the run ----
t0 = time.time()
print("exp-031: F-B-2 Union Law, out-of-sample (fresh w); exact Fractions, CPU-only")
print(f"eps = 1/256; 144 registered points; adjudication vs PREREGISTRATION-FB-P2 (50e5a4f)\n")

results = {"points": {}, "verdict": None}
exact = k1 = k2 = k3 = k4 = 0
deviations = []
for n, p in enumerate(points):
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
            per_dir["wdn"[idx] + ("+" if sgn > 0 else "-")] = parts
            union.extend(parts)
    union = sorted(set(union))
    pred = sorted(predicted(w, d, nu))
    st_tags = fb.wall_strata(w, d, nu)
    dev = None
    if union != pred:
        dev = {"missing": sorted(set(pred) - set(union)),
               "extra": sorted(set(union) - set(pred))}
        k1 += 1
        deviations.append({"point": [str(x) for x in p], "strata_tags": st_tags,
                           "predicted": pred, "observed": union, "dev": dev})
    if union and not pred:
        k2 += 1
    if pred and not union:
        k3 += 1
    outside = sorted(set(union) - VOCAB)
    if outside:
        k4 += 1
        deviations.append({"point": [str(x) for x in p], "strata_tags": st_tags,
                           "outside_vocab": outside})
    if not dev and not outside:
        exact += 1
    results["points"][str([str(x) for x in p])] = {
        "strata_tags": st_tags, "predicted": pred, "observed": union,
        "per_dir": per_dir, "exact": (union == pred),
    }
    if (n + 1) % 36 == 0:
        print(f"  ... {n + 1}/144 ({time.time() - t0:.0f}s)", flush=True)

verdict = "ALL PREDICTIONS HOLD — Union Law CONFIRMED out-of-sample" if (
    exact == 144 and not (k1 or k2 or k3 or k4)) else f"DEVIATIONS: K1={k1} K2={k2} K3={k3} K4={k4}"
results["verdict"] = {"exact": exact, "total": 144, "k1": k1, "k2": k2,
                      "k3": k3, "k4": k4, "text": verdict}
print(f"\nexact: {exact}/144   K1 (set mismatch): {k1}   K2 (calm jumped): {k2}   "
      f"K3 (predicted jump, none seen): {k3}   K4 (outside vocab): {k4}")
for dv in deviations[:20]:
    print("  DEVIATION:", json.dumps(dv))
print(f"\nVERDICT: {verdict}")
print(f"results -> results-e031.json ({time.time() - t0:.1f}s total)")
json.dump(results, open(HERE + "/results-e031.json", "w"), indent=1)
