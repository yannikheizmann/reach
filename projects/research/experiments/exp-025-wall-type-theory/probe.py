#!/usr/bin/env python3
"""exp-025 probe — the T3-family wall census (third family; the
four-type taxonomy completeness test). PRE-REGISTERED in
experiments/exp-025-wall-type-theory/README.md BEFORE this run:
P-T3-1 (strength walls ±4 at every probed ν), P-T3-2 (ν=1/2 wall
set exactly {−4,−3,3,4}), P-T3-3 (every measured wall within
candidates(ν) — else the census refutation), P-T3-4 (classification
recorded per wall).

Machinery VERBATIM: exp-022's probe.py (the registered drift-free
struct_key + the exp-015 structure machinery + rp). The scan/
bisection/bracket helpers copied VERBATIM from exp-022's
run_exp022.py (walls_on_line, fine, bracket_matches) with
provenance noted. Exact Fractions; CPU-only; no randomness.
"""

import importlib.util
import os
import time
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
    VERDICTS.append((name, bool(ok), detail))
    print("[%s] %s%s" % ("PASS" if ok else "FAIL", name,
                         (" — " + detail) if detail else ""),
          flush=True)


def record(name, detail):
    print("[RECORDED] %s — %s" % (name, detail), flush=True)


# ---- the T3 family net ------------------------------------------------------

def net_T3(d1, nu):
    return rp.Net([2, 2, 3, 1], [
        ([[F(1), F(1)], [F(2), F(-1)]], [F(d1), F(0)]),
        ([[F(1), F(-nu)], [F(1), F(-nu)], [F(0), F(1)]],
         [F(0), F(0), F(0)]),
        ([[F(1), F(-1), F(1)]], [F(0)]),
    ])


def key_at(d1, nu):
    st = L.structure(net_T3(d1, nu))
    return struct_key(st)


# ---- scan helpers (VERBATIM from run_exp022.py, provenance: the
# ---- registered exp-022 instrument; walls_on_line + fine +
# ---- bracket_matches copied unchanged) -------------------------------------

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


# ---- the candidate law (hand-derived, the README's formulas) ---------------

FIXED_VERTICES = [(F(2), F(2)), (F(2), F(-2)), (F(-2), F(2)),
                  (F(-2), F(-2)), (F(1), F(2)), (F(-1), F(-2))]


def candidates(nu):
    """candidates(ν) = {−u₁(c)} ∪ {−m₁^ν(v)} per the README."""
    cands = set()
    for (x1, x2) in FIXED_VERTICES[:4]:
        cands.add(F(-(x1 + x2)))            # u₁ corner crossings
    for (x1, x2) in FIXED_VERTICES:
        cands.add(-((F(1) - 2 * nu) * x1 + (F(1) + nu) * x2))  # m₁
    cands.discard(F(0)) if False else None  # keep 0 (u₁ corners)
    return cands


# ---- the census -------------------------------------------------------------

NUS = [F(-3, 2), F(-1), F(0), F(1, 2), F(1), F(3, 2), F(2)]
SAMPLES = fine(F(-6), F(7), 26)
PRED_12 = {F(-4), F(-3), F(3), F(4)}

t0 = time.time()
print("exp-025 T3 wall census: nu in", [str(n) for n in NUS],
      "; d1 grid [-6,7] x27; bisection depth 20", flush=True)

all_ok_containment = True
for nu in NUS:
    cands = candidates(nu)
    brackets = walls_on_line(SAMPLES, lambda d, nu=nu: key_at(d, nu))
    print("\n== nu = %s ==" % nu, flush=True)
    print("   candidates(nu): %s" % sorted(set(str(c) for c in cands)),
          flush=True)
    if not brackets:
        print("   measured walls: NONE", flush=True)
    for br in brackets:
        print("   measured wall bracket: (%s, %s)" % (str(br[0]),
                                                      str(br[1])),
              flush=True)
    # P-T3-1: strength walls present
    for p in (F(-4), F(4)):
        check("P-T3-1 nu=%s: strength wall at %s present" % (nu, p),
              any(bracket_matches(br, p) for br in brackets))
    # P-T3-2: the sharp case nu = 1/2
    if nu == F(1, 2):
        matched_pred = {p for p in PRED_12
                        if any(bracket_matches(br, p) for br in brackets)}
        unmatched_br = [br for br in brackets
                        if not any(bracket_matches(br, p) for p in PRED_12)]
        check("P-T3-2 nu=1/2: wall set EXACTLY {-4,-3,3,4}",
              matched_pred == PRED_12 and not unmatched_br,
              "matched %s; unmatched brackets %s"
              % (sorted(set(str(p) for p in matched_pred)),
                 [(str(a), str(b)) for (a, b) in unmatched_br]))
    # P-T3-3: containment
    unmatched = [br for br in brackets
                 if not any(bracket_matches(br, p) for p in cands)]
    check("P-T3-3 nu=%s: every wall within candidates(nu)" % nu,
          not unmatched,
          "unmatched: %s" % [(str(a), str(b)) for (a, b) in unmatched])
    if unmatched:
        all_ok_containment = False
    # P-T3-4 classification record
    for br in brackets:
        for p in cands:
            if bracket_matches(br, p):
                gov = []
                if p in (F(-4), F(0), F(4)) and -p in {F(4), F(0), F(-4)}:
                    gov.append("u1-corner")
                for (x1, x2) in FIXED_VERTICES:
                    mp = -((F(1) - 2 * nu) * x1 + (F(1) + nu) * x2)
                    if mp == p:
                        gov.append("m1@(%s,%s)" % (x1, x2))
                record("wall nu=%s at ~%s" % (nu, p),
                       "governing: %s" % (", ".join(gov) if gov
                                          else "UNCLASSIFIED"))
                break

print("\n== census verdict ==", flush=True)
check("P-T3-3 OVERALL: no wall outside the candidate law "
      "(the four-type taxonomy survives the T3 census)",
      all_ok_containment)
npass = sum(1 for _, ok, _ in VERDICTS if ok)
print("\nSUMMARY: %d/%d checks PASS; wall-clock %.1f s"
      % (npass, len(VERDICTS), time.time() - t0), flush=True)
for name, ok, detail in VERDICTS:
    if not ok:
        print("  FAILED: %s — %s" % (name, detail), flush=True)
