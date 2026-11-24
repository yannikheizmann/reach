"""Pipeline-mechanics validation for exp-041 (NOT a registered run).

The smoke (N=200) produced only 1 vote, so the clustering /
matching / spurious-attribution / coupon-fit paths never executed
on real data.  Because the probe stream is PINNED (LCG seed per
(net, ε)), a validation at N=1600 on (net 2, eps=1/16) computes
EXACTLY the prefix of what the registered run will recompute
deterministically — no new information enters the world; this is
machinery validation, probe-grade, seconds-scale, nice 19.

Checks:
  C1  detections with >=2 votes form; per-rung recall grows.
  C2  matched walls are genuine functional walls of net 2 (6 walls,
      verified first-hand in probe.py F2/F5).
  C3  spurious census + attribution path executes and reports.
  C4  coupon-fit path executes (SMOKE flag disabled via module
      global) and records per-wall rows.
  C5  discard/oracle-fail accounting sane (0 expected on net 2).
"""
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(
    ROOT, "experiments", "exp-041-fg2-jumpvector-skeleton"))
import run_fg2 as rg   # noqa: E402

rg.SMOKE = False        # enable coupon_fit for the validation pass

LADDER_V = [50, 100, 200, 400, 800, 1600]

net, _ = rg.fc1.random_net(2)
ground, num = rg.ground_truth(net)
chk, mch = rg.oracle_crosscheck(net, num, 1)
print(f"C0 oracle crosscheck: {mch}/{chk}")
assert chk == mch

res = rg.probe_pass(num, F(1, 16), 2, 1, 1600, LADDER_V)

print(f"accepted={res['n_accepted']} votes={res['n_votes']} "
      f"discards={res['discards']} oracle_fails={res['oracle_fails']} "
      f"dir_resamples={res['direction_resamples']}")
print(f"wallclock={res['wallclock_s']}s")

print("C1/C2 per-rung recall:")
for N in LADDER_V:
    r = res["rungs"][str(N)]
    print(f"  N={N}: votes={r['n_votes']} detected={r['n_detected']} "
          f"matched_lines={r['n_matched_lines']} "
          f"recall_all={r['recall_all']} "
          f"recall_ge_half={r['recall_ge_half']} "
          f"precision={r['precision']}")

fin = res["final"]
print(f"final: detected={fin['n_detected']} "
      f"matched_lines={fin['n_matched_lines']} "
      f"precision={fin['precision']} recall_all={fin['recall_all']}")
matched0 = sorted({w for d in fin["detected_lines"]
                   for w in d["matched_walls"]})
print(f"matched walls: {matched0}")
print(f"per_wall_first_rung: {res['per_wall_first_rung']}")
print(f"per_wall_first_vote: {res['per_wall_first_vote']}")

print("C3 spurious census:")
for sp in res["spurious"]:
    print(f"  dir={sp['dir']} dmin={sp['dmin']} dmax={sp['dmax']} "
          f"attr={sp['attribution']}")

print("C4 coupon fit:")
cf = res["coupon_fit"]
print(f"  rows={len(cf['walls'])} fast={len(cf['fast_bucket'])} "
      f"censored={len(cf['censored'])}")
for r in cf["walls"]:
    print(f"    wall={r['wall']} first_rung={r['first_rung']} "
          f"ell={r['ell']:.3f} c={r['c']:.2f}")
print(f"  c_median={cf['c_median']} c_iqr={cf['c_iqr']}")

func = [w["idx"] for w in num["numeric"] if w["functional"]]
print(f"C2 functional wall ids of net 2: {func}")
matched = sorted({w for d in fin["detected_lines"]
                  for w in d["matched_walls"]})
print(f"C2 matched: {matched}")
unseen = [w for w in func if w not in matched]
print(f"C2 unseen functional walls: {unseen} (all len2: "
      f"{ {w['idx']: str(w['len2']) for w in num['numeric'] if w['idx'] in unseen} })")
