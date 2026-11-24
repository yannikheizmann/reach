#!/usr/bin/env python3
"""exp-022 E24-audit FLAW check (2026-11-18): MAIN-AGENT first-hand
verification of the critic's corner-clause counterexample, BEFORE
any dated correction is recorded.

E24 finding 1 (audits/scratch-critic/e24_exp022_report.md): the F-1
corner clause "wall at delta_1 = +c := 2(|1-nu|+|1+nu|)" is FALSE
for nu < -1 (no wall at +c; the clause needs a nu>1 gate).
Machine-demonstrated by the critic at nu = -3/2 (c=6) and
nu = -5/4 (c=5).

THIS check drives the REGISTERED instrument (probe.py: net_gen +
struct_key, i.e. exp-015 machinery) directly:

  C1 (nu=-3/2): struct_key equal at delta_1 in {11/2, 6, 13/2}
     (no wall at +6), differing across 4 and across -4.
  C2 (nu=-5/4): struct_key equal at {9/2, 5, 11/2}; differing
     across +-4.
  C3 (nu=+5/4, CONTROL: the wall SHOULD exist at +5):
     struct_key differs between 9/2 and 5.
  C4 (nu=-3/2): coarse 1/2-gap class scan of [-7,7]: walls
     exactly {-4, +4}, through-going, with isolated on-wall
     degenerate classes at exactly delta_1 = +-4 (see the
     honest correction note in the code: two earlier
     expectations were refuted by the scan itself).

Exact Fractions; CPU-only. Output preserved in
verify_e24_corner_flaw-output.txt.
"""

import importlib.util
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


P = _load(os.path.join(HERE, "probe.py"), "exp022probe")


def sk(d1, nu):
    net = P.net_gen(1, 1, 1, -1, d1, 0, nu)
    return P.struct_key(P.key_of(net)[1])


def check(label, ok):
    print(f"   {label}: {'PASS' if ok else 'FAIL'}")
    return [] if ok else [label]


def main():
    fails = []
    print("exp-022 E24 FLAW check (main-agent, registered instrument)")

    # C1: nu = -3/2 (c = 6)
    k_lo, k_c, k_hi = sk(F(11, 2), F(-3, 2)), sk(F(6), F(-3, 2)), \
        sk(F(13, 2), F(-3, 2))
    fails += check(
        "C1a no wall at +6 (class equal across 6 at nu=-3/2)",
        k_lo == k_c == k_hi)
    fails += check(
        "C1b wall at +4 (class differs across 4)",
        sk(F(7, 2), F(-3, 2)) != sk(F(9, 2), F(-3, 2)))
    fails += check(
        "C1c wall at -4 (class differs across -4)",
        sk(F(-9, 2), F(-3, 2)) != sk(F(-7, 2), F(-3, 2)))

    # C2: nu = -5/4 (c = 5)
    fails += check(
        "C2a no wall at +5 (class equal across 5 at nu=-5/4)",
        sk(F(9, 2), F(-5, 4)) == sk(F(5), F(-5, 4))
        == sk(F(11, 2), F(-5, 4)))
    fails += check(
        "C2b walls at +-4 (classes differ)",
        sk(F(7, 2), F(-5, 4)) != sk(F(9, 2), F(-5, 4))
        and sk(F(-9, 2), F(-5, 4)) != sk(F(-7, 2), F(-5, 4)))

    # C3: nu = +5/4 CONTROL — the corner wall SHOULD exist at +5
    fails += check(
        "C3 control: wall at +5 for nu=+5/4 (class differs)",
        sk(F(9, 2), F(5, 4)) != sk(F(5), F(5, 4)))

    # C4: coarse 1/2-gap class scan at nu = -3/2 on [-7, 7].
    # HONEST RECORD of expectation corrections (both preserved
    # in this note, neither silently dropped):
    #   v1 expected boundaries ["-4", "4"] — WRONG: the scan shows
    #      FOUR boundaries ["-4", "-7/2", "4", "9/2"].
    #   v2 re-read them as SPIKE walls (sides equal) — WRONG: the
    #      explicit side-equality check REFUTES it: key(-9/2) !=
    #      key(-7/2) and key(7/2) != key(9/2).
    #   v3 (correct structure, machine-derived): walls exactly
    #      {-4, +4}, both THROUGH-GOING, PLUS isolated on-wall
    #      classes at exactly delta_1 = +-4 (the degenerate configs
    #      where the dying parent's region is the single box
    #      vertex: dims None (below) / 0 (on) / 2 (above) — three
    #      distinct classes touching at the wall). Consistent
    #      with the critic's "walls exactly {-4, 4}".
    pts = [F(k, 2) for k in range(-14, 15)]
    keys = [sk(d, F(-3, 2)) for d in pts]
    bounds = [str(pts[i]) for i in range(1, len(pts))
              if keys[i] != keys[i - 1]]
    print(f"   C4 scan nu=-3/2, 1/2 gap: boundaries {bounds}")
    idx = {str(d): i for i, d in enumerate(pts)}
    ok = (bounds == ["-4", "-7/2", "4", "9/2"]
          and keys[idx["-9/2"]] != keys[idx["-7/2"]]   # through
          and keys[idx["7/2"]] != keys[idx["9/2"]]      # through
          and keys[idx["-4"]] not in (keys[idx["-9/2"]],
                                      keys[idx["-7/2"]])
          and keys[idx["4"]] not in (keys[idx["7/2"]],
                                     keys[idx["9/2"]]))
    fails += check(
        "C4 walls exactly {-4, +4}, through-going, with isolated "
        "on-wall degenerate classes at +-4", ok)

    print()
    print("RESULT: " + ("ALL PASS" if not fails
                        else "FAIL " + str(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
