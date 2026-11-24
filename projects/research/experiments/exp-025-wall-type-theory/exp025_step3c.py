#!/usr/bin/env python3
"""exp-025 Step-3c — the (ν₁,ν₂)-plane coincidence sub-census
(F-5's generalization under the T3 tilt). PRE-REGISTERED in the
exp-025 README (the DATED PRE-REGISTRATION section) BEFORE this
run; this script implements exactly that registration.

Net: T3 level-1 (r₁=(1,1) with bias δ₁=0 FIXED; r₂=(2,−1)),
reader rows (1,−ν₁), (1,−ν₂), (0,1) (biases 0), output (1,−1,1).
Sweeps: the 15 pre-registered lines, grid [−2,2] step 1/8,
bisection depth 20, closed-bracket matching.

Machinery: VERBATIM imports (exp-022 probe.py: L, rp, struct_key
via importlib — the probe.py pattern); walls_on_line / fine /
bracket_matches copied VERBATIM from exp-025 probe.py (which
copied them VERBATIM from exp-022 run_exp022.py — provenance
chain intact). Exact Fractions; CPU-only.
"""

import importlib.util
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E22 = os.path.join(ROOT, "experiments", "exp-022-general-unit-walls")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("e22probe", os.path.join(E22, "probe.py"))
L, rp = P.L, P.rp
struct_key = P.struct_key

VERDICTS = []


def check(name, ok, detail=""):
    VERDICTS.append((name, bool(ok)))
    print("[%s] %s%s" % ("PASS" if ok else "FAIL", name,
                         (" — " + detail) if detail else ""),
          flush=True)


def net_T3c(nu1, nu2):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(2), F(-1)]], [F(0), F(0)]),
        ([[F(1), F(-nu1)], [F(1), F(-nu2)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def key_at_nu2(nu1):
    return lambda x: struct_key(L.structure(net_T3c(nu1, x)))


def key_at_nu1(nu2):
    return lambda x: struct_key(L.structure(net_T3c(x, nu2)))


# VERBATIM from exp-025 probe.py (provenance: exp-022 run_exp022.py)
def walls_on_line(samples, key_at_nu, depth=20):
    keys = [key_at_nu(x) for x in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        klo, khi = keys[i - 1], keys[i]
        if klo == khi:
            continue
        for _ in range(depth):
            mid = (lo + hi) / 2
            km = key_at_nu(mid)
            if km == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    return brackets


def bracket_matches(br, p):
    lo, hi = br
    return lo <= p <= hi


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


SAMPLES = fine(F(-2), F(2), 32)   # step 1/8, 33 points

NU2_SWEEPS = {   # fixed ν₁, sweep ν₂  → expected set
    F(-2): [F(0)],
    F(-3, 2): [F(0)],
    F(-1): [F(-2), F(0)],
    F(-1, 2): [F(-3, 2), F(0)],
    F(1, 2): [F(-1), F(-1, 2), F(0), F(1, 2)],
    F(1): [F(-1), F(0), F(1)],
    F(3, 2): [F(-1), F(0), F(1, 2), F(3, 2)],
    F(2): [F(-1), F(0), F(1), F(2)],
}
NU1_SWEEPS = {   # fixed ν₂, sweep ν₁  → expected set
    F(-2): [F(-1), F(0)],
    F(-3, 2): [F(-1, 2), F(0)],
    F(-1, 2): [F(0), F(1, 2)],
    F(1, 2): [F(0), F(1, 2), F(3, 2)],
    F(1): [F(0), F(1), F(2)],
    F(3, 2): [F(0), F(3, 2)],
    F(2): [F(0), F(2)],
}


def run_sweep(tag, fixed, expected, key_factory):
    """RUN-2 verdict rule (the registered exp-022 instrument
    semantics): on-wall grid points produce PAIRED events (the
    on-wall class differs from BOTH neighbors), so a locus may
    carry TWO brackets. PASS iff every expected locus has >=1
    matching bracket AND every bracket matches some expected
    locus. Run 1's strict bracket-count rule (0/15, preserved
    verbatim in exp025_step3c-run1-output.txt) misread the
    pairs as extra walls."""
    brackets = walls_on_line(SAMPLES, key_factory(fixed))
    exp = sorted(expected)
    per = {i: 0 for i in range(len(exp))}
    bad = []
    for br in brackets:
        hits = [i for i, p in enumerate(exp)
                if bracket_matches(br, p)]
        if not hits:
            bad.append(br)
        else:
            per[hits[0]] += 1
    ok = (not bad) and all(c >= 1 for c in per.values())
    detail = "measured %d brackets vs %d loci; per-locus %s" % (
        len(brackets), len(exp),
        [(str(exp[i]), per[i]) for i in range(len(exp))])
    if bad:
        detail += "; UNMATCHED brackets: %s" % [
            (str(a), str(b)) for a, b in bad]
    check("P-T3c %s=%s: walls == %s" % (tag, fixed, exp), ok, detail)


print("== ν₂-sweeps (fixed ν₁) ==", flush=True)
for nu1, exp in NU2_SWEEPS.items():
    run_sweep("nu1", nu1, exp, key_at_nu2)

print("== ν₁-sweeps (fixed ν₂) ==", flush=True)
for nu2, exp in NU1_SWEEPS.items():
    run_sweep("nu2", nu2, exp, key_at_nu1)

npass = sum(1 for _, ok2 in VERDICTS if ok2)
print("\nSUMMARY: %d/%d checks PASS" % (npass, len(VERDICTS)),
      flush=True)
for name, ok2 in VERDICTS:
    if not ok2:
        print("  FAILED:", name, flush=True)
