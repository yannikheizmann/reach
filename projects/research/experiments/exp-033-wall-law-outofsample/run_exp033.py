"""exp-033 — FB-P3: the Wall Law closed form, OUT-OF-SAMPLE at 400 fresh
pinned-LCG parameter triples.

Registered against knowledge/frontiers/FB/PREREGISTRATION-FB-P3.md
(commit 4686f7b, BEFORE this run).  Executor: first-hand; imports the
FROZEN exp-032 closed form and the FROZEN exp-026 machinery,
both unmodified.  Exact Fractions, CPU-only.
"""
import importlib.util
import json
import sys
import time
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E032 = "/Users/yannikheizmann/github/research/experiments/exp-032-wall-law-closed-form"
HERE = "/Users/yannikheizmann/github/research/experiments/exp-033-wall-law-outofsample"
sys.path.insert(0, E026)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except SystemExit:
        pass
    return m


fb = _load("fb1b", E026 + "/run_fb1b.py")
cf = _load("cf", E032 + "/fb2_closed_form.py")

# ---- calibrations (asserted; error class 9) ----
k_mach = fb.canonical(fb.key_at(F(1), F(4), F(1)))
k_pred = cf.canon_of(cf.predicted_key(F(1), F(4), F(1)))
assert k_mach == k_pred, "calibration failed at (1,4,1)"
k_mach2 = fb.canonical(fb.key_at(F(-2), F(3, 2), F(-1, 2)))
k_pred2 = cf.canon_of(cf.predicted_key(F(-2), F(3, 2), F(-1, 2)))
assert k_mach2 == k_pred2, "calibration failed at (-2, 3/2, -1/2)"
print("calibrations passed (closed form reproduces machinery at 2 adjudicated points)")


# ---- the pinned universe (PREREG §Universe) ----
def lcg_stream(seed):
    x = seed
    while True:
        x = (1664525 * x + 1013904223) % (2 ** 32)
        yield x


points = []
for k in range(1, 41):
    g = lcg_stream(1000 * k + 70007)

    def v():
        return F(next(g) % 25 - 12, 6)

    def nonzero():
        r = v()
        while r == 0:
            r = v()
        return r

    w = nonzero()
    nu = v()
    W = abs(w)
    for d in [2 * W, -2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W), v(), v()]:
        points.append((w, d, nu))
    w2 = nonzero()
    d2 = v()
    for nu2 in [F(0), F(1), v(), v()]:
        points.append((w2, d2, nu2))
assert len(points) == 400
# freshness vs the 552 audited points is asserted post-hoc from the record
print(f"universe: {len(points)} pinned triples (seeds 1000k+70007, k=1..40)")
print("first 6:", [(str(a), str(b), str(c)) for a, b, c in points[:6]])

# ---- the run ----
t0 = time.time()
results = {"points": {}, "verdict": None}
bad = []
for n, (w, d, nu) in enumerate(points):
    km = fb.canonical(fb.key_at(w, d, nu))
    kp = cf.canon_of(cf.predicted_key(w, d, nu))
    ok = (km == kp)
    if not ok:
        diff = []
        per_m, sm_m, bm_m = km
        per_p, sm_p, bm_p = kp
        if per_m != per_p:
            for (s, a, b) in zip([x[0] for x in per_m], per_p):
                pass
            diff.append(("per", [x for x in per_m if x not in per_p],
                         [x for x in per_p if x not in per_m]))
        if sm_m != sm_p:
            diff.append(("small", sm_m, sm_p))
        if bm_m != bm_p:
            diff.append(("big", bm_m, bm_p))
        bad.append(((str(w), str(d), str(nu)), diff))
    results["points"][str([str(x) for x in (w, d, nu)])] = {
        "exact": ok}
    if (n + 1) % 100 == 0:
        print(f"  ... {n + 1}/400 ({time.time() - t0:.0f}s, {len(bad)} bad)",
              flush=True)

verdict = ("ALL 400 PREDICTIONS HOLD — closed form CONFIRMED out-of-sample"
           if not bad else f"REFUTED/SCOPED: {len(bad)} mismatches")
results["verdict"] = {"exact": 400 - len(bad), "total": 400, "text": verdict}
print(f"\nexact: {400 - len(bad)}/400")
for b in bad[:10]:
    print("  MISMATCH:", b[0])
    for dd in b[1]:
        print("    ", dd)
print(f"\nVERDICT: {verdict}")
print(f"results -> results-e033.json ({time.time() - t0:.1f}s total)")
json.dump(results, open(HERE + "/results-e033.json", "w"), indent=1)
