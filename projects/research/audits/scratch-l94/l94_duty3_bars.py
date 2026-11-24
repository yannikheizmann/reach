#!/usr/bin/env python3
"""λ94 DUTY 3 — independent re-adjudication of exp-042's bars.

My own computation from the per-net records in
experiments/exp-042-h008-pocket-tilt/results/exp042-results.json
(results["bars"] is NOT trusted — every count is re-derived from
the per-net strata, then compared against the stored bar block).
Exact Fractions throughout. Bars read EXACTLY as frozen in
PREREGISTRATION-H008-EXP042.md:

  BAR-1: sip fraction among non-collapsed T1uT3 (pwl3+fold)
         >= 2/3 AND > control's sip fraction.
  BAR-2: that fraction strictly > non-collapsed T4 (bump) sip
         fraction (collapsed T4 count as collapsed).
  BAR-3: control CK-WALL fraction < 1/2.
  VERDICT: pocket-pull CONFIRMED at probe grade iff BAR1^BAR2^BAR3.
  Falsifier A: T1uT3 sip <= control's. B: T4 matches T1uT3.
  C: BAR-3 fails.
  Secondaries (reported only): mse-tilt within T1uT3, learned
  subset (final_mse < 0.1) sip, per-arch breakdown, xor4
  descriptive, nonzero-run counts vs control.

Stratum conventions (frozen): collapsed (W=0) never in-pocket;
sip = stratum "structural-in-pocket".
"""
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
RES = os.path.join(ROOT, "experiments", "exp-042-h008-pocket-tilt",
                   "results", "exp042-results.json")

fails = []


def check(cond, msg):
    print(("  [PASS] " if cond else "  [FAIL] ") + msg)
    if not cond:
        fails.append(msg)


d = json.load(open(RES))
tr, ctl = d["trained"], d["random"]
bars = d["bars"]


def nc(records, pred):
    return [t for t, r in records.items()
            if pred(t) and r["W"] > 0]


def sip(tags, records):
    return [t for t in tags
            if records[t]["stratum"] == "structural-in-pocket"]


t13_nc = nc(tr, lambda t: t.split("-")[0] in ("pwl3", "fold"))
t13_sip = sip(t13_nc, tr)
t4_nc = nc(tr, lambda t: t.startswith("bump"))
t4_sip = sip(t4_nc, tr)
ctl_nc = [t for t, r in ctl.items() if r["W"] > 0]
ctl_sip = sip(ctl_nc, ctl)

e13 = F(len(t13_sip), len(t13_nc))
e4 = F(len(t4_sip), len(t4_nc))
ectl = F(len(ctl_sip), len(ctl_nc))
ctl_ck = F(sum(ctl[t]["ck_walls"] for t in ctl_nc),
           sum(ctl[t]["W"] for t in ctl_nc))

print(f"re-derived: T1uT3 nc={len(t13_nc)} sip={len(t13_sip)} "
      f"-> {e13} = {float(e13):.6f}")
print(f"re-derived: T4    nc={len(t4_nc)} sip={len(t4_sip)} "
      f"-> {e4} = {float(e4):.6f}")
print(f"re-derived: ctl   nc={len(ctl_nc)} sip={len(ctl_sip)} "
      f"-> {ectl}; CK-wall {ctl_ck} = {float(ctl_ck):.6f}")

check(bars["n_t13_noncollapsed"] == len(t13_nc),
      f"n_t13_noncollapsed {bars['n_t13_noncollapsed']} == "
      f"{len(t13_nc)}")
check(bars["n_t13_structural_in_pocket"] == len(t13_sip),
      f"n_t13_sip {bars['n_t13_structural_in_pocket']} == "
      f"{len(t13_sip)}")
check(abs(F(bars["frac_t13_sip"]).limit_denominator(10**6) - e13) == 0
      or abs(bars["frac_t13_sip"] - float(e13)) < 1e-12,
      f"frac_t13_sip {bars['frac_t13_sip']} == {e13}")
check(abs(bars["frac_t4_sip"] - float(e4)) < 1e-12,
      f"frac_t4_sip {bars['frac_t4_sip']} == {e4}")
check(bars["frac_control_sip"] == float(ectl),
      f"frac_control_sip {bars['frac_control_sip']} == {ectl}")
check(abs(bars["control_ck_wall_fraction"] - float(ctl_ck)) < 1e-12,
      f"control_ck_wall_fraction {bars['control_ck_wall_fraction']} "
      f"== {ctl_ck}")

BAR1 = bool(e13 >= F(2, 3) and e13 > ectl)
BAR2 = bool(e13 > e4)
BAR3 = bool(ctl_ck < F(1, 2))
VERDICT = BAR1 and BAR2 and BAR3
fA = bool(e13 <= ectl)
fB = bool(e4 == e13)
fC = bool(not BAR3)
print(f"BAR1={BAR1} BAR2={BAR2} BAR3={BAR3} -> "
      f"VERDICT(pocket-pull confirmed)={VERDICT}")
print(f"falsifiers: A={fA} B={fB} C={fC}")
check(bars["BAR1"] == BAR1, f"BAR1 stored {bars['BAR1']} == {BAR1}")
check(bars["BAR2"] == BAR2, f"BAR2 stored {bars['BAR2']} == {BAR2}")
check(bars["BAR3"] == BAR3, f"BAR3 stored {bars['BAR3']} == {BAR3}")
check(bars["VERDICT_pocket_pull_confirmed"] == VERDICT,
      f"VERDICT stored {bars['VERDICT_pocket_pull_confirmed']} "
      f"== {VERDICT}")
check(bars["falsifier_A_no_tilt"] == fA, "falsifier A matches")
check(bars["falsifier_B_training_generic"] == fB, "falsifier B matches")
check(bars["falsifier_C_universe_artifact"] == fC, "falsifier C matches")

# collapsed counts (descriptive, stored)
cc = {}
for t, r in tr.items():
    if r["W"] == 0:
        cc[t.split("-")[0]] = cc.get(t.split("-")[0], 0) + 1
check(bars["collapsed_counts"] == cc,
      f"collapsed_counts {bars['collapsed_counts']} == {cc}")

# secondaries (reported only, no bars)
learned = [t for t in t13_nc if tr[t]["final_mse"] < 0.1]
learned_sip = sip(learned, tr)
print(f"learned subset (mse<0.1) n={len(learned)} "
      f"sip={len(learned_sip)} -> "
      f"{F(len(learned_sip), len(learned))}")
check(bars["learned_subset_t13"]["n"] == len(learned) and
      bars["learned_subset_t13"]["n_sip"] == len(learned_sip),
      "learned subset matches")
per_arch = {a: (len([t for t in t13_nc if f"-a{a}-" in t]),
                len([t for t in t13_sip if f"-a{a}-" in t]))
            for a in range(3)}
print(f"per-arch T1uT3 (nc, sip): {per_arch}")
t2 = nc(tr, lambda t: t.startswith("xor4"))
t2_strata = {t: tr[t]["stratum"] for t in t2}
print(f"xor4 descriptive: {t2_strata}")
runs_t13 = sum(tr[t]["n_nz_runs"] for t in t13_nc) / len(t13_nc)
runs_ctl = sum(ctl[t]["n_nz_runs"] for t in ctl_nc) / len(ctl_nc)
print(f"nonzero-run means: T1uT3 {runs_t13:.3f} vs control "
      f"{runs_ctl:.3f}")

print()
print(f"DUTY3: {len(fails)} FAILURES")
sys.exit(1 if fails else 0)
