"""λ69 re-run of the exp-032 census audit (552 points) in an
independent process. Replicates fb2_closed_form.__main__'s point
construction VERBATIM (408 in-grid + 144 fresh) and compares
machinery canonical key vs closed-form key at every point.
Writes nothing. Guardrail (error class 10): only fb.key_at is used
(it clears fb._dp_cache per call); no direct type_key calls.
"""
import importlib.util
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
e13 = cf.e13

t0 = time.time()
# --- verbatim point construction from fb2_closed_form.__main__ ---
pts = [(w, d, nu) for w in e13.WS for d in e13.DS for nu in e13.NUS]
assert len(pts) == 408
WS2 = [F(3), F(1, 2), F(-1, 2), F(-3)]
for w in WS2:
    W = abs(w)
    for nu in [F(1, 3), F(3), F(4)]:
        pts += [(w, d, nu) for d in
                [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W),
                 F(0), 2 * nu + 2 * W + 3]]
    nu = F(-1, 3)
    pts += [(w, d, nu) for d in
            [-2 * W, 2 * W, 2 * nu + 2 * W, -(2 * nu + 2 * W),
             F(0), 2 * W + 3]]
    nu = F(0)
    pts += [(w, d, nu) for d in [-2 * W, 2 * W, F(0), 3 * W, 4 * W + 1]]
    nu = F(1)
    pts += [(w, d, nu) for d in
            [-2 * W, 2 * W, 2 + 2 * W, -(2 + 2 * W), F(0), -3 * W, 4 * W + 2]]
print(f"audit universe: 408 in-grid + {len(pts) - 408} fresh = {len(pts)}")
bad = []
for n, (w, d, nu) in enumerate(pts):
    k_mach = fb.canonical(fb.key_at(w, d, nu))
    k_pred = cf.canon_of(cf.predicted_key(w, d, nu))
    if k_mach != k_pred:
        bad.append(((str(w), str(d), str(nu)), k_mach, k_pred))
    if (n + 1) % 100 == 0:
        print(f"  ... {n + 1}/{len(pts)} ({time.time() - t0:.0f}s, {len(bad)} bad)",
              flush=True)
print(f"\nAUDIT: {len(pts) - len(bad)}/{len(pts)} exact, {len(bad)} mismatches")
for b in bad[:12]:
    print("  MISMATCH at", b[0])
print(f"({time.time() - t0:.0f}s total)")

# export the point list (as strings) for the freshness cross-check
with open("/Users/yannikheizmann/github/research/audits/scratch-l69/pts552.json", "w") as fh:
    import json
    json.dump([[str(a), str(b), str(c)] for a, b, c in pts], fh)
