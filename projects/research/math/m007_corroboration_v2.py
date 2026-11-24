#!/usr/bin/env python3
"""M007 corroboration v2 — CORRECTED prediction (v2), after run-1 MISMATCH.

ERRATUM (append-only; run-1 preserved verbatim in
m007_corroboration-run1.txt and the v1 prediction in
m007_corroboration.py, both untouched):
  v1 predicted the wall set {−4, 0, 4} (box exits + the designed
  concurrency) and MISSED the walls at c = ±2. Re-derivation shows
  the machinery is right and the v1 analysis was incomplete: at
  c = +2 the parent pattern (1,−1,1) = {x1 ≥ 0} ∩ {x2 ≤ 0} ∩
  {x1+x2 ≥ c} has its wedge APEX at (c, 0), which exits the box
  through the facet interior point (2, 0) — a three-line
  concurrency {x2=0}, {x1+x2=c}, {x1=2} AWAY from any box corner.
  Symmetrically (−1,1,1) at (0, 2); and at c = −2 the patterns
  (1,−1,0), (−1,1,0) die by apex exit at (0,−2), (−2,0).
  Process lesson (4th hand-derivation error caught by the
  machinery): the wall locus at d=2 includes arrangement-VERTEX
  exits through box FACETS, not only line tangencies at corners.

CORRECTED PREDICTION (v2, recorded before this run):
  Wall set on the c-line = exactly {−4, −2, 0, 2, 4}, and each of
  the 8 parent patterns has EXACTLY ONE wall, as follows
  (dims1 across (w−1/4, w, w+1/4); "dies_above" = (2, 0, None),
  "dies_below" = (None, 0, 2)):
    (1, 1, 1): wall +4, dies_above  (corner tangency at (2,2))
    (1,-1, 1): wall +2, dies_above  (apex exit at (2,0))
    (-1, 1, 1): wall +2, dies_above  (apex exit at (0,2))
    (1, 1, 0): wall  0, dies_below  (triple concurrency at origin)
    (-1,-1, 1): wall  0, dies_above  (triple concurrency at origin)
    (1,-1, 0): wall −2, dies_below  (apex exit at (0,−2))
    (-1, 1, 0): wall −2, dies_below  (apex exit at (−2,0))
    (-1,-1, 0): wall −4, dies_below  (corner tangency at (−2,−2))
  At each wall, every OTHER pattern's dims1 is CONSTANT across
  (w−1/4, w, w+1/4).

Exact Fractions; CPU-only; drift-free structural key (exp-022's
registered instrument); bisection depth 20.
"""
import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
EXP22 = os.path.normpath(os.path.join(HERE, "..", "experiments",
                                      "exp-022-general-unit-walls"))
sys.path.insert(0, EXP22)

spec = importlib.util.spec_from_file_location("probe",
                                              os.path.join(EXP22, "probe.py"))
P = importlib.util.module_from_spec(spec)
sys.modules["probe"] = P
spec.loader.exec_module(P)
L, rp = P.L, P.rp


def net_conc(c):
    return rp.Net([2, 3, 1, 1], [
        ([[F(1), F(0)], [F(0), F(1)], [F(1), F(1)]],
         [F(0), F(0), F(-c)]),
        ([[F(1), F(0), F(0)]], [F(0)]),
        ([[F(1)]], [F(0)]),
    ])


def sk(c):
    return P.struct_key(L.structure(net_conc(c)))


def fine(a, b, n):
    return [a + (b - a) * F(i, n) for i in range(n + 1)]


# (pattern, wall, mode): mode 'above' = 2 -> 0 -> None when c rises through w
# Patterns in SIGN notation (+1/-1); converted to the machinery's 0/1
# bits below (instrument fix before the first successful run: the
# machinery keys patterns by bits, -1 -> 0, +1 -> 1; the first launch
# crashed on a KeyError, no prediction data was produced).
TABLE = [
    ((1, 1, 1), F(4), "above"),
    ((1, -1, 1), F(2), "above"),
    ((-1, 1, 1), F(2), "above"),
    ((1, 1, 0), F(0), "below"),
    ((-1, -1, 1), F(0), "above"),
    ((1, -1, 0), F(-2), "below"),
    ((-1, 1, 0), F(-2), "below"),
    ((-1, -1, 0), F(-4), "below"),
]


def bits(sign_pattern):
    return tuple(1 if s > 0 else 0 for s in sign_pattern)
WALLS = sorted({w for _, w, _ in TABLE})
EPS = F(1, 4)


def main():
    fails = []

    # Check 1: bracket sweep brackets exactly the predicted walls.
    samples = fine(F(-6), F(6), 48)
    keys = [sk(c) for c in samples]
    brackets = []
    for i in range(1, len(samples)):
        lo, hi = samples[i - 1], samples[i]
        if keys[i - 1] == keys[i]:
            continue
        klo = keys[i - 1]
        for _ in range(20):
            mid = (lo + hi) / 2
            if sk(mid) == klo:
                lo = mid
            else:
                hi = mid
        brackets.append((lo, hi))
    unmatched = [b for b in brackets
                 if not any(b[0] <= w <= b[1] for w in WALLS)]
    missing = [w for w in WALLS
               if not any(b[0] <= w <= b[1] for b in brackets)]
    if unmatched or missing or len(brackets) != 2 * len(WALLS):
        fails.append(f"brackets: {brackets}, unmatched={unmatched}, "
                     f"missing={missing}")
    else:
        print(f"check 1 PASS: brackets pair up exactly at {WALLS}")

    # Check 2: per-pattern mechanism table.
    for pat, w, mode in TABLE:
        key = bits(pat)
        st = {c: L.structure(net_conc(c))["dims1"][key]
              for c in (w - EPS, w, w + EPS)}
        want = (2, 0, None) if mode == "above" else (None, 0, 2)
        got = (st[w - EPS], st[w], st[w + EPS])
        ok = got == want
        print(f"  pattern {pat} at w={w} ({mode}): "
              f"{got} vs predicted {want} -> {'PASS' if ok else 'FAIL'}")
        if not ok:
            fails.append(f"pattern {pat} wall {w}: {got} != {want}")

    # Check 3: other patterns constant across each wall.
    for w in WALLS:
        for pat, w2, _ in TABLE:
            if w2 == w:
                continue
            key = bits(pat)
            vals = [L.structure(net_conc(c))["dims1"][key]
                    for c in (w - EPS, w, w + EPS)]
            if len(set(map(str, vals))) != 1:
                fails.append(f"pattern {pat} not constant at w={w}: {vals}")
            else:
                print(f"  pattern {pat} constant at w={w}: {vals[0]}")

    print(f"RESULT: {'ALL PASS' if not fails else 'FAIL: ' + str(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
