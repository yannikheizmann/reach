"""λ69 re-run of the exp-033 out-of-sample audit (400 points) in an
independent process. Replicates run_exp033.py's pinned-LCG universe
and comparison VERBATIM; additionally asserts freshness of the 400
triples against the 552 census points. Writes only into scratch.
Guardrail: only fb.key_at used.
"""
import importlib.util
import json
import sys
import time
from fractions import Fraction as F

E026 = "/Users/yannikheizmann/github/research/experiments/exp-026-wall-corner-locus-equality"
E032 = "/Users/yannikheizmann/github/research/experiments/exp-032-wall-law-closed-form"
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

# ---- calibrations (as in the registered run) ----
assert fb.canonical(fb.key_at(F(1), F(4), F(1))) == \
    cf.canon_of(cf.predicted_key(F(1), F(4), F(1))), "calibration 1 failed"
assert fb.canonical(fb.key_at(F(-2), F(3, 2), F(-1, 2))) == \
    cf.canon_of(cf.predicted_key(F(-2), F(3, 2), F(-1, 2))), "calibration 2 failed"
print("calibrations passed")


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
print(f"universe: {len(points)} pinned triples (seeds 1000k+70007, k=1..40)")
print("first 6:", [(str(a), str(b), str(c)) for a, b, c in points[:6]])

# ---- freshness vs the 552 census points ----
pts552 = {tuple(p) for p in json.load(
    open("/Users/yannikheizmann/github/research/audits/scratch-l69/pts552.json"))}
stray = [p for p in points if tuple(str(x) for x in p) in pts552]
print(f"freshness: {len(stray)} of the 400 triples also appear in the 552 census"
      + ("  <-- NOT FRESH" if stray else "  (all fresh)"))

# ---- the run ----
t0 = time.time()
bad = []
for n, (w, d, nu) in enumerate(points):
    km = fb.canonical(fb.key_at(w, d, nu))
    kp = cf.canon_of(cf.predicted_key(w, d, nu))
    if km != kp:
        bad.append(((str(w), str(d), str(nu)), km, kp))
    if (n + 1) % 100 == 0:
        print(f"  ... {n + 1}/400 ({time.time() - t0:.0f}s, {len(bad)} bad)",
              flush=True)

print(f"\nexact: {400 - len(bad)}/400")
for b in bad[:10]:
    print("  MISMATCH:", b[0])
verdict = ("ALL 400 PREDICTIONS HOLD — closed form CONFIRMED out-of-sample"
           if not bad else f"REFUTED/SCOPED: {len(bad)} mismatches")
print(f"\nVERDICT: {verdict} ({time.time() - t0:.1f}s total)")

# ---- consistency with the frozen exp-033 record ----
frozen = json.load(open("/Users/yannikheizmann/github/research/experiments/exp-033-wall-law-outofsample/results-e033.json"))
print("frozen record verdict:", frozen["verdict"])
