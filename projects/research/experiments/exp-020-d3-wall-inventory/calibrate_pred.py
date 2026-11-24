#!/usr/bin/env python3
"""Exp-020 PRE-RUN CALIBRATION against committed artifacts (the
E-020-pre-1 discipline: calibrate every hand-derived expected-value
source against registered/frozen data BEFORE the registered run;
all results disclosed in analysis.md). No d=3 readout is run here.

Calibrations performed (all exact, Fractions):
  C1. exp-017 class field == exp-013 cell_of on all 408 grid nets.
  C2. Registered d=2 signature (per, glued, P_R^2) constant within
      every (census class, nu-piece) key over the 408 grid.
  C3. Full frozen signature (per, glued, P_R^2 + FRESH frozen-
      tropics addendum global tuple) constant within every key.
      (The addendum is frozen-machinery mechanical data, exp-019
      §3 precedent; M is NOT part of the frozen signature per
      README §0 — it legitimately varies within a class.)
  C4. w-mirror: registered per+glued equal for (1,d,nu) vs
      (-1,d,nu) on all 136 pairs.
  C5. The registered CIII (silent) rows show the global P_R^2
      split at nu=1 (3 vs 4) with glued UNCHANGED — the d=2
      analog of the Part C global-layer prediction P_R^3 = 5 at
      nu=1 for ALL delta (README §4.1), and the reason the P-C2
      regime key carries the nu=1 flag in every regime including
      neg (E-020-3(a) is a B-layer statement)."""

import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
E19 = os.path.normpath(os.path.join(HERE, "..", "exp-019-d3-extension"))
E17 = os.path.normpath(os.path.join(HERE, "..", "exp-017-tropical-sizes-probe"))
sys.path.insert(0, E19)
sys.path.insert(0, E17)
sys.path.insert(0, HERE)
import probe_smoke as P          # exp-020 frozen probe (306/306)
import tropics as T              # FROZEN d=2 machinery (read-only)

# grid constants + cell_of copied verbatim from run_exp013.py (frozen)
WS = [F(1), F(-1), F(2)]
DS = [F(-7), F(-5), F(-4), F(-3), F(-2), F(-3, 2), F(-1), F(-1, 2), F(0),
      F(1, 2), F(1), F(3, 2), F(2), F(3), F(4), F(5), F(7)]
NUS = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2), F(2)]


def cell_of(w, d, nu):
    W = abs(w)
    if d > 2 * W:
        return "CIIa" if nu > (d - 2 * W) / 2 else "CIIb"
    if d == 2 * W:
        return "CIIa" if nu > 0 else "CIIb"
    if d <= -2 * W:
        if nu > 0:
            return "CIII"
        if nu == 0:
            return "CIIIo"
        return "CIIIp"
    if nu > 0:
        return "CI"
    if nu == 0:
        return "CIo"
    return "CIm"


def piece(nu):
    if nu < 0:
        return "neg"
    if nu == 0:
        return "zero"
    if nu < 1:
        return "mid"
    if nu == 1:
        return "one"
    return "high"


def main():
    t0 = time.time()
    fails = []

    # ---- C1: class field == cell_of ---------------------------------
    n_bad = 0
    for w in WS:
        for d in DS:
            for nu in NUS:
                if P.reg_row(w, d, nu)["class"] != cell_of(w, d, nu):
                    n_bad += 1
    print(f"C1 class-field == cell_of: {408 - n_bad}/408 "
          f"(bad: {n_bad})")
    if n_bad:
        fails.append("C1")

    # ---- C2/C3: constancy within (class, piece) keys ----------------
    bykey_reg, bykey_full = {}, {}
    for w in WS:
        for d in DS:
            for nu in NUS:
                row = P.reg_row(w, d, nu)
                key = (row["class"], piece(nu))
                n2 = P.net_wnu(w, d, nu)
                bigc2, M2d = T.certified_box(n2)
                big2 = T.tropical_box(n2, bigc2, with_paths=False)
                sig_reg = json.dumps(
                    {"per": row["per"], "gl": list(row["glob"][:4]),
                     "PR": row["glob"][5]}, sort_keys=True)
                sig_full = json.dumps(
                    {"per": row["per"], "gl": list(row["glob"][:4]),
                     "PR": row["glob"][5],
                     "big": [str(x) for x in P.glued4(big2)]},
                    sort_keys=True)
                bykey_reg.setdefault(key, set()).add(sig_reg)
                bykey_full.setdefault(key, set()).add(sig_full)
    nc2 = sum(1 for v in bykey_reg.values() if len(v) > 1)
    nc3 = sum(1 for v in bykey_full.values() if len(v) > 1)
    print(f"C2 registered-sig constancy: {len(bykey_reg) - nc2}/"
          f"{len(bykey_reg)} keys constant (violations: {nc2})")
    print(f"C3 full-sig (+fresh addendum) constancy: "
          f"{len(bykey_full) - nc3}/{len(bykey_full)} keys constant "
          f"(violations: {nc3})")
    if nc2:
        fails.append("C2")
    if nc3:
        fails.append("C3")

    # ---- C4: w-mirror on registered artifacts ------------------------
    n_bad = 0
    for d in DS:
        for nu in NUS:
            a = P.reg_row(1, d, nu)
            b = P.reg_row(-1, d, nu)
            if a["per"] != b["per"] or a["glob"] != b["glob"]:
                n_bad += 1
    print(f"C4 registered w-mirror: {136 - n_bad}/136 (bad: {n_bad})")
    if n_bad:
        fails.append("C4")

    # ---- C5: silent-regime global split at nu=1 -----------------------
    ok = True
    for d in [F(-3), F(-5), F(-7)]:
        g1 = P.reg_row(1, d, F(1))["glob"]
        g0 = P.reg_row(1, d, F(1, 2))["glob"]
        g2 = P.reg_row(1, d, F(2))["glob"]
        # glued identical on both sides; P_R^2 (glob[5]) drops at nu=1
        if not (g1[:4] == g0[:4] == g2[:4]
                and F(g1[5]) < F(g0[5]) and F(g0[5]) == F(g2[5])):
            ok = False
            print(f"   C5 anomaly at d={d}: {g1} {g0} {g2}")
    print(f"C5 silent glued stable + global P_R^2 drop at nu=1: "
          f"{'CONFIRMED' if ok else 'VIOLATION'}")
    if not ok:
        fails.append("C5")

    print(f"\ncalibration elapsed: {time.time() - t0:.1f}s")
    print("CALIBRATION: ALL_PASS" if not fails
          else f"CALIBRATION: FAIL {fails}")


if __name__ == "__main__":
    main()
